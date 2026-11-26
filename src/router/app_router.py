"""Client-side hash router mapping routes to thin page controllers."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from browser import window

from pages.home_page import HomePage
from pages.not_found_page import NotFoundPage
from stores.app_store import app_store

PageFactory = Callable[[], Any]

ROUTES: dict[str, PageFactory] = {
    "/": HomePage,
}


def _current_path() -> str:
    """Extract normalized route path from `window.location.hash`."""
    raw_hash = str(window.location.hash or "")
    if raw_hash.startswith("#"):
        raw_hash = raw_hash[1:]
    return raw_hash or "/"


def start_router(outlet: Any) -> None:
    """Mount current route and listen to `hashchange` events."""

    def render_route(*_args: Any) -> None:
        path = _current_path()
        app_store.set_state(active_route=path)
        page_factory = ROUTES.get(path, NotFoundPage)
        outlet.clear()
        outlet <= page_factory()

    window.bind("hashchange", render_route)
    render_route()
