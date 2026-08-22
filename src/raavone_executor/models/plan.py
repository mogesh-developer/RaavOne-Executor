from dataclasses import dataclass, field
from typing import Any

from .step import ExecutionStep


@dataclass
class ExecutionPlan:
    """Represents a complete execution plan."""

    id: str
    steps: list[ExecutionStep] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def step_count(self) -> int:
        """Return the number of steps in the plan."""
        return len(self.steps)

    def get_step(self, step_id: str) -> ExecutionStep | None:
        """Return a step by its ID."""
        for step in self.steps:
            if step.id == step_id:
                return step
        return None