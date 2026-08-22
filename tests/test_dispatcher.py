import pytest

from raavone_executor.core import ExecutionContext
from raavone_executor.errors import UnknownActionError
from raavone_executor.execution import ActionDispatcher


def test_dispatcher_registers_handler():
    dispatcher = ActionDispatcher()

    def handler(context, metadata):
        return "hello"

    dispatcher.register("test", handler)

    assert dispatcher.has_handler("test") is True


def test_dispatcher_executes_handler():
    dispatcher = ActionDispatcher()

    def handler(context, metadata):
        return "hello"

    dispatcher.register("test", handler)

    context = ExecutionContext(plan_id="plan_1")

    result = dispatcher.dispatch(
        action="test",
        context=context,
    )

    assert result == "hello"


def test_dispatcher_passes_metadata():
    dispatcher = ActionDispatcher()

    def handler(context, metadata):
        return metadata["value"]

    dispatcher.register("test", handler)

    context = ExecutionContext(plan_id="plan_1")

    result = dispatcher.dispatch(
        action="test",
        context=context,
        metadata={"value": 42},
    )

    assert result == 42


def test_dispatcher_unknown_action():
    dispatcher = ActionDispatcher()
    context = ExecutionContext(plan_id="plan_1")

    with pytest.raises(UnknownActionError):
        dispatcher.dispatch(
            action="missing",
            context=context,
        )


def test_dispatcher_unregister():
    dispatcher = ActionDispatcher()

    dispatcher.register(
        "test",
        lambda context, metadata: "hello",
    )

    assert dispatcher.has_handler("test") is True

    dispatcher.unregister("test")

    assert dispatcher.has_handler("test") is False


def test_dispatcher_rejects_empty_action():
    dispatcher = ActionDispatcher()

    with pytest.raises(ValueError):
        dispatcher.register(
            "",
            lambda context, metadata: None,
        )