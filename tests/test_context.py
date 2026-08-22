from raavone_executor.core import ExecutionContext


def test_context_set_and_get():
    context = ExecutionContext(plan_id="plan_1")

    context.set("name", "RaavOne")

    assert context.get("name") == "RaavOne"


def test_context_default():
    context = ExecutionContext(plan_id="plan_1")

    assert context.get("missing") is None
    assert context.get("missing", "default") == "default"


def test_context_has():
    context = ExecutionContext(plan_id="plan_1")

    assert context.has("name") is False

    context.set("name", "RaavOne")

    assert context.has("name") is True