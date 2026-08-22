import pytest

from raavone_executor import (
    ExecutionPlan,
    ExecutionStatus,
    ExecutionStep,
    Executor,
)


def test_executor_public_api():
    executor = Executor()

    executor.dispatcher.register(
        "test",
        lambda context, metadata: "hello",
    )

    plan = ExecutionPlan(
        id="plan_1",
        steps=[
            ExecutionStep(
                id="step_1",
                name="Test",
                action="test",
            ),
        ],
    )

    result = executor.execute(plan)

    assert result.status == ExecutionStatus.COMPLETED
    assert result.success is True
    assert result.step_results[0].output == "hello"


def test_executor_validates_duplicate_step_ids():
    executor = Executor()

    plan = ExecutionPlan(
        id="plan_1",
        steps=[
            ExecutionStep("step_1", "First", "test"),
            ExecutionStep("step_1", "Duplicate", "test"),
        ],
    )

    with pytest.raises(ValueError, match="Duplicate step id"):
        executor.execute(plan)


def test_executor_validates_missing_dependency():
    executor = Executor()

    plan = ExecutionPlan(
        id="plan_1",
        steps=[
            ExecutionStep(
                id="step_1",
                name="Test",
                action="test",
                dependencies=["missing"],
            ),
        ],
    )

    with pytest.raises(
        ValueError,
        match="missing dependencies",
    ):
        executor.execute(plan)


def test_executor_validates_empty_plan_id():
    executor = Executor()

    plan = ExecutionPlan(
        id="",
        steps=[],
    )

    with pytest.raises(
        ValueError,
        match="Plan id cannot be empty",
    ):
        executor.execute(plan)


def test_executor_unknown_action():
    executor = Executor()

    plan = ExecutionPlan(
        id="plan_1",
        steps=[
            ExecutionStep(
                id="step_1",
                name="Unknown",
                action="unknown",
            ),
        ],
    )

    result = executor.execute(plan)

    assert result.status == ExecutionStatus.FAILED
    assert result.success is False
    assert "No handler registered" in result.step_results[0].error