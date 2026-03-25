from prompts.system_prompts import METRICS_AGENT_PROMPT

class MetricsCollector:
    def __init__(self):
        self.system_prompt = METRICS_AGENT_PROMPT
        self.history = []

    def record(self, step: int, intersections: dict, actions: dict):
        total_queue = sum(sum(state.queues.values()) for state in intersections.values())
        total_passed = sum(state.total_passed for state in intersections.values())
        phase_switches = sum(1 for action in actions.values())

        self.history.append({
            "step": step,
            "total_queue": total_queue,
            "total_passed": total_passed,
            "phase_switches": phase_switches,
        })

    def summary(self):
        if not self.history:
            return {
                "steps": 0,
                "final_total_queue": 0,
                "final_total_passed": 0,
                "average_total_queue": 0,
                "average_phase_switches": 0,
            }

        steps = len(self.history)
        final_total_queue = self.history[-1]["total_queue"]
        final_total_passed = self.history[-1]["total_passed"]
        average_total_queue = sum(item["total_queue"] for item in self.history) / steps
        average_phase_switches = sum(item["phase_switches"] for item in self.history) / steps

        return {
            "steps": steps,
            "final_total_queue": final_total_queue,
            "final_total_passed": final_total_passed,
            "average_total_queue": round(average_total_queue, 2),
            "average_phase_switches": round(average_phase_switches, 2),
        }

    def print_summary(self):
        summary = self.summary()

        print("\n=== Simulation Summary ===")
        print(f"Steps run:            {summary['steps']}")
        print(f"Final total queue:    {summary['final_total_queue']}")
        print(f"Final total passed:   {summary['final_total_passed']}")
        print(f"Average total queue:  {summary['average_total_queue']}")