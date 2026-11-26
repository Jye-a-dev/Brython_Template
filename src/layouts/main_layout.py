"""Main application layout with navbar, outlet container, and footer."""

from __future__ import annotations

from typing import Any

from browser import html

from stores.app_store import AppState, app_store


def MainLayout() -> tuple[Any, Any]:
    """Build the main layout shell and return `(root_el, outlet_el)`."""
    state = app_store.get_state()

    brand_icon = html.SPAN(
        Class="inline-flex h-8 w-8 items-center justify-center rounded-lg "
        "bg-sky-500/15 text-sky-400"
    )
    brand_icon.html = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" '
        'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round">'
        '<polygon points="12 2 2 7 12 12 22 7 12 2"/>'
        '<polyline points="2 17 12 22 22 17"/>'
        '<polyline points="2 12 12 17 22 12"/></svg>'
    )

    env_badge = html.SPAN(
        state.env_name,
        Class="rounded-full border border-sky-500/30 bg-sky-500/10 px-2.5 py-0.5 "
        "text-xs font-medium text-sky-300",
    )

    def on_state_change(next_state: AppState) -> None:
        env_badge.text = next_state.env_name

    app_store.subscribe(on_state_change)

    navbar = html.HEADER(
        html.DIV(
            [
                html.A(
                    [
                        brand_icon,
                        html.SPAN(state.app_name, Class="font-semibold tracking-tight text-white"),
                    ],
                    href="#/",
                    Class="flex items-center gap-2.5",
                ),
                html.NAV(
                    [
                        html.A(
                            "Trang chủ",
                            href="#/",
                            Class="text-sm text-slate-300 transition-colors hover:text-white",
                        ),
                        env_badge,
                    ],
                    Class="flex items-center gap-4",
                ),
            ],
            Class="mx-auto flex max-w-4xl items-center justify-between px-4 py-3.5",
        ),
        Class="sticky top-0 z-10 border-b border-slate-800/80 bg-slate-950/80 backdrop-blur",
    )

    outlet = html.MAIN(Class="mx-auto w-full max-w-4xl flex-1 px-4 py-8")

    footer = html.FOOTER(
        html.DIV(
            "Brython + Tailwind CSS v4 • Pure-Python Frontend Architecture",
            Class="mx-auto max-w-4xl px-4 py-5 text-center text-xs text-slate-500",
        ),
        Class="border-t border-slate-900",
    )

    root = html.DIV([navbar, outlet, footer], Class="flex min-h-screen flex-col")
    return root, outlet
