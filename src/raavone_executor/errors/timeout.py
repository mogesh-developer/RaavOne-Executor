from .base import ExecutorError


class ExecutionTimeoutError(ExecutorError):
    """Raised when an execution exceeds its allowed time."""

    def __init__(
        self,
        step_id: str,
        timeout: float,
    ) -> None:
        self.step_id = step_id
        self.timeout = timeout

        super().__init__(
            f"Step '{step_id}' exceeded timeout of {timeout} seconds"
        )