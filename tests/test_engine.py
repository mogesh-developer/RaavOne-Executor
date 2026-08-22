from raavone_executor.core import ExecutionEngine
from raavone_executor.execution import RetryPolicy
from raavone_executor.models import (
    ExecutionPlan,
    ExecutionStatus,
    ExecutionStep,
)


def test_engine_executes_plan():
    engine = ExecutionEngine()

    engine.dispatcher.register(
        "test",
        lambda context, metadata: "success",
    )

    plan = ExecutionPlan(
        id="plan_1",
        steps=[
            ExecutionStep(
                id="step_1",
                name="First",
                action="test",
            ),
        ],
    )

    result = engine.execute(plan)

    assert result.status == ExecutionStatus.COMPLETED
    assert len(result.step_results) == 1
    assert result.step_results[0].success is True


def test_engine_executes_multiple_steps():
    engine = ExecutionEngine()

    engine.dispatcher.register(
        "test",
        lambda context, metadata: "success",
    )

    plan = ExecutionPlan(
        id="plan_1",
        steps=[
            ExecutionStep("step_1", "First", "test"),
            ExecutionStep(
                "step_2",
                "Second",
                "test",
                dependencies=["step_1"],
            ),
            ExecutionStep(
                "step_3",
                "Third",
                "test",
                dependencies=["step_2"],
            ),
        ],
    )

    result = engine.execute(plan)

    assert result.status == ExecutionStatus.COMPLETED
    assert len(result.step_results) == 3
    assert all(
        step.success
        for step in result.step_results
    )


def test_engine_stops_on_failure():
    engine = ExecutionEngine()

    calls = []

    def handler(context, metadata):
        calls.append("called")
        raise RuntimeError("failure")

    engine.dispatcher.register("fail", handler)

    plan = ExecutionPlan(
        id="plan_1",
        steps=[
            ExecutionStep("step_1", "Fail", "fail"),
            ExecutionStep("step_2", "Never", "fail"),
        ],
    )

    result = engine.execute(plan)

    assert result.status == ExecutionStatus.FAILED
    assert len(result.step_results) == 1
    assert len(calls) == 1


def test_engine_with_retry():
    engine = ExecutionEngine(
        retry_policy=RetryPolicy(max_attempts=2),
    )

    attempts = {"count": 0}

    def handler(context, metadata):
        attempts["count"] += 1

        if attempts["count"] == 1:
            raise RuntimeError("temporary")

        return "success"

    engine.dispatcher.register("test", handler)

    plan = ExecutionPlan(
        id="plan_1",
        steps=[
            ExecutionStep("step_1", "Test", "test"),
        ],
    )

    result = engine.execute(plan)

    assert result.status == ExecutionStatus.COMPLETED
    assert attempts["count"] == 2