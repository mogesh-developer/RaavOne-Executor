from raavone_executor.core import ExecutionContext, ExecutorState
from raavone_executor.execution import (
    ActionDispatcher,
    RetryPolicy,
)
from raavone_executor.execution.step_runner import StepRunner
from raavone_executor.models import ExecutionStep


def test_step_runner_success():
    dispatcher = ActionDispatcher()

    dispatcher.register(
        "test",
        lambda context, metadata: "success",
    )

    runner = StepRunner(dispatcher)

    step = ExecutionStep(
        id="step_1",
        name="Test",
        action="test",
    )

    context = ExecutionContext(plan_id="plan_1")
    state = ExecutorState()

    result = runner.run(step, context, state)

    assert result.success is True
    assert result.output == "success"
    assert "step_1" in state.completed_steps


def test_step_runner_failure():
    dispatcher = ActionDispatcher()

    def failing_handler(context, metadata):
        raise RuntimeError("Something failed")

    dispatcher.register("fail", failing_handler)

    runner = StepRunner(
        dispatcher,
        RetryPolicy(max_attempts=1),
    )

    step = ExecutionStep(
        id="step_1",
        name="Fail",
        action="fail",
    )

    context = ExecutionContext(plan_id="plan_1")
    state = ExecutorState()

    result = runner.run(step, context, state)

    assert result.success is False
    assert "Something failed" in result.error
    assert "step_1" in state.failed_steps


def test_step_runner_retry():
    dispatcher = ActionDispatcher()

    attempts = {"count": 0}

    def flaky_handler(context, metadata):
        attempts["count"] += 1

        if attempts["count"] < 3:
            raise RuntimeError("Temporary failure")

        return "success"

    dispatcher.register("flaky", flaky_handler)

    runner = StepRunner(
        dispatcher,
        RetryPolicy(max_attempts=3),
    )

    step = ExecutionStep(
        id="step_1",
        name="Flaky",
        action="flaky",
    )

    context = ExecutionContext(plan_id="plan_1")
    state = ExecutorState()

    result = runner.run(step, context, state)

    assert result.success is True
    assert result.output == "success"
    assert attempts["count"] == 3


def test_step_runner_dependency_failure():
    dispatcher = ActionDispatcher()

    dispatcher.register(
        "test",
        lambda context, metadata: "success",
    )

    runner = StepRunner(dispatcher)

    step = ExecutionStep(
        id="step_2",
        name="Second",
        action="test",
        dependencies=["step_1"],
    )

    context = ExecutionContext(plan_id="plan_1")
    state = ExecutorState()

    result = runner.run(step, context, state)

    assert result.success is False
    assert "Dependencies" in result.error