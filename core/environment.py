# core/environment.py

import random
import time

from config import (
    PHASE_NS,
    PHASE_EW,
    MAX_CARS_THROUGH,
    SPAWN_PROBABILITY,
    PRINT_EACH_STEP,
)
from core.models import Observation, IntersectionState
from prompts.system_prompts import ORCHESTRATOR_PROMPT


class TrafficEnvironment:
    def __init__(self, intersections: dict, agents: dict, metrics_collector=None):
        self.intersections = intersections
        self.agents = agents
        self.metrics_collector = metrics_collector
        self.current_step = 0
        self.system_prompt = ORCHESTRATOR_PROMPT

    def get_observation(self, intersection_id: str) -> Observation:
        """
        Skapar en observation för en specifik agent.
        """
        state = self.intersections[intersection_id]

        return Observation(
            intersection_id=state.intersection_id,
            queues=state.queues.copy(),
            current_phase=state.current_phase,
            time_in_phase=state.time_in_phase,
            neighbor_data={}  # kan byggas ut senare
        )

    def spawn_traffic(self):
        """
        Genererar inkommande trafik slumpmässigt till varje korsning.
        Enkelt och tillräckligt för första versionen.
        """
        for state in self.intersections.values():
            for direction in ["N", "S", "E", "W"]:
                if random.random() < SPAWN_PROBABILITY:
                    state.queues[direction] += 1

    def apply_action(self, intersection_id: str, chosen_phase: str):
        """
        Uppdaterar fas för en korsning baserat på agentens beslut.
        """
        state = self.intersections[intersection_id]

        if state.current_phase == chosen_phase:
            state.time_in_phase += 1
        else:
            state.current_phase = chosen_phase
            state.time_in_phase = 0

    def move_cars_through_intersection(self, state: IntersectionState):
        """
        Släpper igenom bilar beroende på vilken fas som är grön.
        För enkelhetens skull försvinner bilarna ur systemet direkt.
        """
        if state.current_phase == PHASE_NS:
            directions = ["N", "S"]
        else:
            directions = ["E", "W"]

        for direction in directions:
            moved = min(state.queues[direction], MAX_CARS_THROUGH)
            state.queues[direction] -= moved
            state.total_passed += moved

    def step(self):
        """
        Kör ett diskret tidssteg i simuleringen.
        """

        # Implements orchestration logic defined in ORCHESTRATOR_PROMPT

        self.spawn_traffic()

        actions = {}
        for intersection_id, agent in self.agents.items():
            observation = self.get_observation(intersection_id)
            action = agent.step(observation)

            actions[intersection_id] = action

        for intersection_id, action in actions.items():
            self.apply_action(intersection_id, action.chosen_phase)

        for state in self.intersections.values():
            self.move_cars_through_intersection(state)

        if PRINT_EACH_STEP and self.current_step >= self.total_steps - 5:
            self.print_step_status(actions)
            time.sleep(1)

        if self.metrics_collector is not None:
            self.metrics_collector.record(self.current_step, self.intersections, actions)

        self.current_step += 1

    def run(self, num_steps: int):
        """
        Kör hela simuleringen.
        """
        self.total_steps = num_steps
        for _ in range(num_steps):
            self.step()

    def print_step_status(self, actions: dict):
        """
        Skriver ut läget efter ett steg på ett renare sätt.
        """
        total_queue = 0

        print(f"\n--- Step {self.current_step} ---")
        print("ID   | Phase | Action | NS | EW | Queues")
        print("-" * 65)

        for intersection_id, state in self.intersections.items():
            ns_load = state.queues["N"] + state.queues["S"]
            ew_load = state.queues["E"] + state.queues["W"]
            queue_sum = sum(state.queues.values())
            total_queue += queue_sum

            print(
                f"{intersection_id:<4} | "
                f"{state.current_phase:<5} | "
                f"{actions[intersection_id].chosen_phase:<6} | "
                f"{ns_load:<2} | "
                f"{ew_load:<2} | "
                f"N={state.queues['N']} S={state.queues['S']} E={state.queues['E']} W={state.queues['W']}"
            )

        print("-" * 65)
        print(f"Total queue: {total_queue}")