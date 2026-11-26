"""Thin 404 Not Found page controller."""

from __future__ import annotations

from typing import Any

from browser import html


def NotFoundPage() -> Any:
    """Render 404 view with link back to home."""
    return html.DIV(
        [
            html.P("404", Class="text-5xl font-bold text-sky-400"),
            html.H1("Không tìm thấy trang", Class="mt-2 text-xl font-semibold text-white"),
            html.P(
                "Đường dẫn bạn truy cập không tồn tại hoặc đã được di chuyển.",
                Class="mt-1 text-sm text-slate-400",
            ),
            html.A(
                "Quay về trang chủ",
                href="#/",
                Class="mt-5 inline-flex rounded-lg bg-sky-500 px-4 py-2 text-sm "
                "font-medium text-slate-950 hover:bg-sky-400",
            ),
        ],
        Class="py-16 text-center",
    )
