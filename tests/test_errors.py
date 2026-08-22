from raavone_executor.errors import (
    ExecutionError,
    ExecutionTimeoutError,
    ExecutorError,
    StepDependencyError,
    UnknownActionError,
)


def test_error_hierarchy():
    assert issubclass(ExecutionError, ExecutorError)
    assert issubclass(UnknownActionError, ExecutionError)
    assert issubclass(StepDependencyError, ExecutionError)
    assert issubclass(ExecutionTimeoutError, ExecutorError)


def test_unknown_action_error():
    error = UnknownActionError("shell")

    assert error.action == "shell"
    assert "shell" in str(error)


def test_dependency_error():
    error = StepDependencyError("step_2")

    assert error.step_id == "step_2"
    assert "step_2" in str(error)


def test_timeout_error():
    error = ExecutionTimeoutError(
        step_id="step_1",
        timeout=10.0,
    )

    assert error.step_id == "step_1"
    assert error.timeout == 10.0
    assert "10.0" in str(error)