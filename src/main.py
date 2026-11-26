"""Brython application entry point."""

from __future__ import annotations

from browser import document

from config.env import EnvConfig, load_env
from layouts.main_layout import MainLayout
from router.app_router import start_router
from stores.app_store import app_store


def _mount_app(env: EnvConfig) -> None:
    """Initialize global store, layout, and client-side router."""
    app_store.set_state(env_name=env.APP_ENV)
    app_root = document["app"]
    app_root.clear()

    layout_el, outlet_el = MainLayout()
    app_root <= layout_el
    start_router(outlet_el)


def bootstrap() -> None:
    """Load runtime config from `./public/env.json` and mount the app."""
    load_env(_mount_app)


bootstrap()
