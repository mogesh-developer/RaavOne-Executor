from raavone_executor.models import ExecutionPlan, ExecutionStep


def validate_step(step: ExecutionStep) -> None:
    """Validate a single execution step."""

    if not step.id.strip():
        raise ValueError("Step id cannot be empty.")

    if not step.name.strip():
        raise ValueError("Step name cannot be empty.")

    if not step.action.strip():
        raise ValueError("Step action cannot be empty.")

    if step.id in step.dependencies:
        raise ValueError(
            f"Step '{step.id}' cannot depend on itself."
        )


def validate_plan(plan: ExecutionPlan) -> None:
    """Validate an execution plan."""

    if not plan.id.strip():
        raise ValueError("Plan id cannot be empty.")

    step_ids: set[str] = set()

    for step in plan.steps:
        validate_step(step)

        if step.id in step_ids:
            raise ValueError(
                f"Duplicate step id: {step.id}"
            )

        step_ids.add(step.id)

    for step in plan.steps:
        missing = [
            dependency
            for dependency in step.dependencies
            if dependency not in step_ids
        ]

        if missing:
            raise ValueError(
                f"Step '{step.id}' has missing dependencies: "
                f"{missing}"
            )