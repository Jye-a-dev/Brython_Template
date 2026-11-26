"""Reusable button component."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, Literal

from browser import html

from utils.cn import cn

ButtonVariant = Literal["primary", "secondary", "danger", "ghost"]

_VARIANT_CLASSES: dict[ButtonVariant, str] = {
    "primary": "bg-sky-500 text-slate-950 hover:bg-sky-400 focus-visible:ring-sky-400",
    "secondary": "bg-slate-800 text-slate-100 hover:bg-slate-700 focus-visible:ring-slate-500",
    "danger": "bg-rose-500/90 text-white hover:bg-rose-500 focus-visible:ring-rose-400",
    "ghost": "bg-transparent text-slate-300 hover:bg-slate-800/70 focus-visible:ring-slate-500",
}


def AppButton(
    label: str,
    on_click: Callable[[Any], None] | None = None,
    variant: ButtonVariant = "primary",
    button_type: Literal["button", "submit", "reset"] = "button",
    class_name: str = "",
    disabled: bool = False,
) -> Any:
    """Create a styled button element with optional click handler."""
    classes = cn(
        "inline-flex items-center justify-center gap-2 rounded-lg px-4 py-2 text-sm font-medium",
        "transition-colors focus-visible:outline-none focus-visible:ring-2",
        "disabled:cursor-not-allowed disabled:opacity-50 cursor-pointer",
        _VARIANT_CLASSES[variant],
        class_name,
    )
    btn = html.BUTTON(label, type=button_type, Class=classes, disabled=disabled)
    if on_click is not None:
        btn.bind("click", on_click)
    return btn
