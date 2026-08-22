import pytest

from raavone_executor.models import ExecutionPlan, ExecutionStep
from raavone_executor.utils import validate_plan, validate_step


def test_validate_valid_step():
    step = ExecutionStep(
        id="step_1",
        name="Test",
        action="test",
    )

    validate_step(step)


def test_validate_empty_step_id():
    step = ExecutionStep(
        id="",
        name="Test",
        action="test",
    )

    with pytest.raises(ValueError):
        validate_step(step)


def test_validate_empty_step_name():
    step = ExecutionStep(
        id="step_1",
        name="",
        action="test",
    )

    with pytest.raises(ValueError):
        validate_step(step)


def test_validate_empty_action():
    step = ExecutionStep(
        id="step_1",
        name="Test",
        action="",
    )

    with pytest.raises(ValueError):
        validate_step(step)


def test_validate_self_dependency():
    step = ExecutionStep(
        id="step_1",
        name="Test",
        action="test",
        dependencies=["step_1"],
    )

    with pytest.raises(ValueError):
        validate_step(step)


def test_validate_duplicate_ids():
    plan = ExecutionPlan(
        id="plan_1",
        steps=[
            ExecutionStep("step_1", "First", "test"),
            ExecutionStep("step_1", "Second", "test"),
        ],
    )

    with pytest.raises(ValueError, match="Duplicate"):
        validate_plan(plan)


def test_validate_missing_dependency():
    plan = ExecutionPlan(
        id="plan_1",
        steps=[
            ExecutionStep(
                "step_1",
                "Test",
                "test",
                dependencies=["missing"],
            ),
        ],
    )

    with pytest.raises(ValueError, match="missing dependencies"):
        validate_plan(plan)