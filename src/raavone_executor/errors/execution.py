from .base import ExecutorError


class ExecutionError(ExecutorError):
    """Raised when execution of a step fails."""


class UnknownActionError(ExecutionError):
    """Raised when no handler is registered for an action."""

    def __init__(self, action: str) -> None:
        self.action = action
        super().__init__(
            f"No handler registered for action: {action}"
        )


class StepDependencyError(ExecutionError):
    """Raised when a step's dependencies are not satisfied."""

    def __init__(self, step_id: str) -> None:
        self.step_id = step_id
        super().__init__(
            f"Dependencies are not satisfied for step: {step_id}"
        )