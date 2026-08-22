from dataclasses import dataclass, field
from typing import Any


@dataclass
class ExecutionContext:
    """Runtime context shared across an execution."""

    plan_id: str
    data: dict[str, Any] = field(default_factory=dict)

    def set(self, key: str, value: Any) -> None:
        """Store a value in the execution context."""
        self.data[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        """Retrieve a value from the execution context."""
        return self.data.get(key, default)

    def has(self, key: str) -> bool:
        """Check whether a key exists."""
        return key in self.data