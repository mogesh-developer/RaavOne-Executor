from raavone_executor.execution import ActionDispatcher, RetryPolicy
from raavone_executor.execution.step_runner import StepRunner
from raavone_executor.models import (
    ExecutionPlan,
    ExecutionResult,
    ExecutionStatus,
)

from .context import ExecutionContext
from .state import ExecutorState


class ExecutionEngine:
    """Coordinates the execution of a complete plan."""

    def __init__(
        self,
        dispatcher: ActionDispatcher | None = None,
        retry_policy: RetryPolicy | None = None,
    ) -> None:
        self.dispatcher = dispatcher or ActionDispatcher()
        self.retry_policy = retry_policy or RetryPolicy()

        self.step_runner = StepRunner(
            dispatcher=self.dispatcher,
            retry_policy=self.retry_policy,
        )

    def execute(self, plan: ExecutionPlan) -> ExecutionResult:
        """Execute all steps in a plan."""

        context = ExecutionContext(plan_id=plan.id)
        state = ExecutorState()

        result = ExecutionResult(
            plan_id=plan.id,
            status=ExecutionStatus.RUNNING,
        )

        for step in plan.steps:
            step_result = self.step_runner.run(
                step=step,
                context=context,
                state=state,
            )

            result.step_results.append(step_result)

            if not step_result.success:
                result.status = ExecutionStatus.FAILED
                return result

        result.status = ExecutionStatus.COMPLETED

        return result