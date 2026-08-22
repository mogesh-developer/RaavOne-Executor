from raavone_executor.execution import ActionDispatcher, RetryPolicy
from raavone_executor.models import ExecutionPlan, ExecutionResult
from raavone_executor.utils import validate_plan

from .engine import ExecutionEngine


class Executor:
    """Public interface for executing RaavOne plans."""

    def __init__(
        self,
        dispatcher: ActionDispatcher | None = None,
        retry_policy: RetryPolicy | None = None,
    ) -> None:
        self.engine = ExecutionEngine(
            dispatcher=dispatcher,
            retry_policy=retry_policy,
        )

    @property
    def dispatcher(self) -> ActionDispatcher:
        """Return the action dispatcher."""
        return self.engine.dispatcher

    def execute(self, plan: ExecutionPlan) -> ExecutionResult:
        """Validate and execute a complete execution plan."""

        validate_plan(plan)

        return self.engine.execute(plan)