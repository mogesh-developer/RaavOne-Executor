from dataclasses import dataclass, field
from typing import Any


@dataclass
class ExecutionStep:
    """Represents a single executable step in a plan."""

    id: str
    name: str
    action: str
    dependencies: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def is_ready(self, completed_steps: set[str]) -> bool:
        """Return True when all dependencies are completed."""
        return all(
            dependency in completed_steps
            for dependency in self.dependencies
        )