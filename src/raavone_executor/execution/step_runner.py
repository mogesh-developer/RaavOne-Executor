from typing import Any

from raavone_executor.core.context import ExecutionContext
from raavone_executor.core.state import ExecutorState
from raavone_executor.errors import StepDependencyError
from raavone_executor.models import ExecutionStep, StepResult

from .result import failure_result, success_result
from .retry import RetryPolicy


class StepRunner:
    """Runs individual execution steps."""

    def __init__(
        self,
        dispatcher: Any,
        retry_policy: RetryPolicy | None = None,
    ) -> None:
        self.dispatcher = dispatcher
        self.retry_policy = retry_policy or RetryPolicy()

    def run(
        self,
        step: ExecutionStep,
        context: ExecutionContext,
        state: ExecutorState,
    ) -> StepResult:
        """Execute a single step with retry support."""

        if not step.is_ready(state.completed_steps):
            error = StepDependencyError(step.id)

            state.mark_failed(step.id)

            return failure_result(
                step.id,
                str(error),
            )

        last_error: str | None = None

        for attempt in range(1, self.retry_policy.max_attempts + 1):
            state.mark_running(step.id)

            try:
                output = self.dispatcher.dispatch(
                    action=step.action,
                    context=context,
                    metadata=step.metadata,
                )

                state.mark_completed(step.id)

                return success_result(
                    step_id=step.id,
                    output=output,
                )

            except Exception as exc:
                last_error = str(exc)

                if not self.retry_policy.should_retry(attempt):
                    state.mark_failed(step.id)

                    return failure_result(
                        step_id=step.id,
                        error=last_error,
                    )

        state.mark_failed(step.id)

        return failure_result(
            step_id=step.id,
            error=last_error or "Step execution failed.",
        )