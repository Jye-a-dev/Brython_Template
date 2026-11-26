"""Global reactive store shared across components."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, replace
from typing import Any


@dataclass(frozen=True)
class AppState:
    """Global application state."""

    app_name: str = "Brython Template"
    env_name: str = "development"
    active_route: str = "/"


class AppStore:
    """Simple observable store for global UI state."""

    def __init__(self) -> None:
        self._state = AppState()
        self._listeners: list[Callable[[AppState], None]] = []

    def get_state(self) -> AppState:
        """Return current immutable state."""
        return self._state

    def set_state(self, **changes: Any) -> AppState:
        """Update state fields and notify subscribers."""
        self._state = replace(self._state, **changes)
        for listener in list(self._listeners):
            listener(self._state)
        return self._state

    def subscribe(self, listener: Callable[[AppState], None]) -> Callable[[], None]:
        """Subscribe to state updates and return an unsubscribe callback."""
        self._listeners.append(listener)

        def unsubscribe() -> None:
            if listener in self._listeners:
                self._listeners.remove(listener)

        return unsubscribe


app_store = AppStore()
