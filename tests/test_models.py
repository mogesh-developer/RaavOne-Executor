from raavone_executor.models import (
    ExecutionPlan,
    ExecutionResult,
    ExecutionStatus,
    ExecutionStep,
    StepResult,
)


def test_execution_step_creation():
    step = ExecutionStep(
        id="step_1",
        name="Create app",
        action="create_app",
    )

    assert step.id == "step_1"
    assert step.name == "Create app"
    assert step.action == "create_app"
    assert step.dependencies == []
    assert step.metadata == {}


def test_execution_step_dependencies():
    step = ExecutionStep(
        id="step_2",
        name="Install packages",
        action="install",
        dependencies=["step_1"],
    )

    assert step.is_ready(set()) is False
    assert step.is_ready({"step_1"}) is True


def test_execution_plan():
    steps = [
        ExecutionStep("step_1", "First", "first"),
        ExecutionStep(
            "step_2",
            "Second",
            "second",
            dependencies=["step_1"],
        ),
    ]

    plan = ExecutionPlan(id="plan_1", steps=steps)

    assert plan.id == "plan_1"
    assert plan.step_count == 2
    assert plan.get_step("step_1") is steps[0]
    assert plan.get_step("missing") is None


def test_step_result():
    result = StepResult(
        step_id="step_1",
        success=True,
        output="hello",
    )

    assert result.success is True
    assert result.output == "hello"
    assert result.error is None


def test_execution_result():
    result = ExecutionResult(
        plan_id="plan_1",
        status=ExecutionStatus.COMPLETED,
    )

    assert result.success is True