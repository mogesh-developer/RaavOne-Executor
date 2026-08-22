from raavone_executor.core import (
    ExecutionState,
    ExecutorState,
)


def test_initial_state():
    state = ExecutorState()

    assert state.state == ExecutionState.PENDING
    assert state.completed_steps == set()
    assert state.failed_steps == set()
    assert state.current_step is None


def test_mark_running():
    state = ExecutorState()

    state.mark_running("step_1")

    assert state.state == ExecutionState.RUNNING
    assert state.current_step == "step_1"


def test_mark_completed():
    state = ExecutorState()

    state.mark_running("step_1")
    state.mark_completed("step_1")

    assert "step_1" in state.completed_steps
    assert state.current_step is None


def test_mark_failed():
    state = ExecutorState()

    state.mark_running("step_1")
    state.mark_failed("step_1")

    assert state.state == ExecutionState.FAILED
    assert "step_1" in state.failed_steps
    assert state.current_step is None