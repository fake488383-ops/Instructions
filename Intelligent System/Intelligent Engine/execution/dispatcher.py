from typing import Protocol


class AgentGateway(Protocol):
    def evaluate_system(self, workspace, scope="entire Intelligent System, including the Intelligent Engine itself") -> dict:
        """Inspect the workspace and return evidence-backed structured findings."""
        ...

    def assess(self, role, task):
        ...

    def execute(self, item, task) -> dict:
        ...

    def run_qa(self, role, task, execution) -> dict:
        ...


def dispatch(gateway, item, task):
    result = gateway.execute(item, task)
    if not isinstance(result, dict):
        raise TypeError("Agent execution must return a dictionary.")
    return result
