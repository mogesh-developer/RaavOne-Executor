from dataclasses import dataclass, field
from enum import Enum


class ExecutionState(str, Enum):
    """Current state of an execution."""

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class ExecutorState:
    """Tracks the runtime state of the executor."""

    state: ExecutionState = ExecutionState.PENDING
    completed_steps: set[str] = field(default_factory=set)
    failed_steps: set[str] = field(default_factory=set)
    current_step: str | None = None

    def mark_running(self, step_id: str) -> None:
        """Mark a step as currently running."""
        self.state = ExecutionState.RUNNING
        self.current_step = step_id

    def mark_completed(self, step_id: str) -> None:
        """Mark a step as completed."""
        self.completed_steps.add(step_id)
        self.current_step = None

    def mark_failed(self, step_id: str) -> None:
        """Mark a step as failed."""
        self.failed_steps.add(step_id)
        self.current_step = None
        self.state = ExecutionState.FAILED