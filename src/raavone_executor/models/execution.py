from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class ExecutionStatus(str, Enum):
    """Execution lifecycle status."""

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class StepResult:
    """Result of executing a single step."""

    step_id: str
    success: bool
    output: Any = None
    error: str | None = None


@dataclass
class ExecutionResult:
    """Final result of a plan execution."""

    plan_id: str
    status: ExecutionStatus = ExecutionStatus.PENDING
    step_results: list[StepResult] = field(default_factory=list)

    @property
    def success(self) -> bool:
        """Return True when the execution completed successfully."""
        return self.status == ExecutionStatus.COMPLETED