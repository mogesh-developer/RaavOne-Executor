from typing import Any

from raavone_executor.models import StepResult


def success_result(
    step_id: str,
    output: Any = None,
) -> StepResult:
    """Create a successful step result."""
    return StepResult(
        step_id=step_id,
        success=True,
        output=output,
    )


def failure_result(
    step_id: str,
    error: str,
) -> StepResult:
    """Create a failed step result."""
    return StepResult(
        step_id=step_id,
        success=False,
        error=error,
    )