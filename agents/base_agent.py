# agents/base_agent.py

class BaseAgent:
    def step(self, observation):
        raise NotImplementedError("Subclasses must implement step()")