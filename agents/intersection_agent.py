# agents/intersection_agent.py

from config import PHASE_NS, PHASE_EW, MIN_PHASE_DURATION
from core.models import Action, Observation
from prompts.system_prompts import INTERSECTION_AGENT_PROMPT


class IntersectionAgent:
    def __init__(self, intersection_id: str):
        self.intersection_id = intersection_id
        self.system_prompt = INTERSECTION_AGENT_PROMPT
        self.last_observation = None

    def observation_model(self, observation: Observation) -> Observation:
        """
        Tar emot observation från miljön.
        Motsvarar 'Observation model' i diagrammet.
        """
        self.last_observation = observation
        return observation

    def state_representation(self, observation: Observation) -> dict:
        """
        Bygger en enkel intern representation av tillståndet.
        Motsvarar 'Statens representation' i diagrammet.
        """
        ns_load = observation.queues["N"] + observation.queues["S"]
        ew_load = observation.queues["E"] + observation.queues["W"]

        return {
            "intersection_id": observation.intersection_id,
            "ns_load": ns_load,
            "ew_load": ew_load,
            "current_phase": observation.current_phase,
            "time_in_phase": observation.time_in_phase,
            "queues": observation.queues,
            "neighbor_data": observation.neighbor_data,
        }

    def decision_logic(self, state: dict) -> str:
        """
        Fattar beslut om nästa fas.
        Motsvarar 'Besluts logik' i diagrammet.
        """

        # Avvaktarlogik: byt inte för tidigt
        if state["time_in_phase"] < MIN_PHASE_DURATION:
            return state["current_phase"]

        # Enkel beslutsregel: välj den riktning som har störst belastning
        if state["ns_load"] >= state["ew_load"]:
            return PHASE_NS
        return PHASE_EW

    def action_model(self, chosen_phase: str) -> Action:
        """
        Returnerar agentens action till miljön.
        Motsvarar 'Action model' i diagrammet.
        """
        return Action(
            intersection_id=self.intersection_id,
            chosen_phase=chosen_phase
        )

    def step(self, observation: Observation) -> Action:
        """
        Kör hela perceive-decide-act-loopen.
        """

        # DEBUG / TRACE
        # print(f"\n[DEBUG] Agent {self.intersection_id} using prompt:")
        # print(self.system_prompt)

        observed_data = self.observation_model(observation)
        state = self.state_representation(observed_data)
        chosen_phase = self.decision_logic(state)
        action = self.action_model(chosen_phase)
        return action