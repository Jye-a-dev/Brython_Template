"""Thin home page controller."""

from __future__ import annotations

from typing import Any

from browser import html

from config.env import get_env
from features.example.components.example_card import ExampleBoard


def HomePage() -> Any:
    """Render the home page and mount the `example` feature."""
    env = get_env()

    hero = html.SECTION(
        [
            html.SPAN(
                f"Môi trường: {env.APP_ENV} • API: {env.API_BASE_URL}",
                Class="inline-block rounded-full border border-slate-800 bg-slate-900 "
                "px-3 py-1 text-xs text-slate-400",
            ),
            html.H1(
                "Brython Production Template",
                Class="mt-3 text-3xl font-bold tracking-tight text-white sm:text-4xl",
            ),
            html.P(
                "Kiến trúc Python Frontend hiện đại với Brython local runtime, "
                "Tailwind CSS v4, BaseSchema validation và mypy --strict.",
                Class="mt-2 max-w-2xl text-sm text-slate-400",
            ),
        ],
        Class="mb-8",
    )

    return html.DIV([hero, ExampleBoard()], Class="space-y-6")
