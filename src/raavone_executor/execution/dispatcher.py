from typing import Any, Callable

from raavone_executor.core.context import ExecutionContext
from raavone_executor.errors import UnknownActionError


class ActionDispatcher:
    """Dispatches execution actions to registered handlers."""

    def __init__(self) -> None:
        self._handlers: dict[str, Callable[..., Any]] = {}

    def register(
        self,
        action: str,
        handler: Callable[..., Any],
    ) -> None:
        """Register a handler for an action."""

        if not action.strip():
            raise ValueError("action cannot be empty")

        if not callable(handler):
            raise TypeError("handler must be callable")

        self._handlers[action] = handler

    def unregister(self, action: str) -> None:
        """Remove a registered action handler."""

        self._handlers.pop(action, None)

    def has_handler(self, action: str) -> bool:
        """Check whether an action has a registered handler."""

        return action in self._handlers

    def dispatch(
        self,
        action: str,
        context: ExecutionContext,
        metadata: dict[str, Any] | None = None,
    ) -> Any:
        """Dispatch an action to its registered handler."""

        handler = self._handlers.get(action)

        if handler is None:
            raise UnknownActionError(action)

        return handler(
            context=context,
            metadata=metadata or {},
        )