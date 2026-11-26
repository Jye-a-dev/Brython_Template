"""Reusable form input component."""

from __future__ import annotations

from typing import Any

from browser import html

from utils.cn import cn


def AppInput(
    name: str,
    label: str,
    placeholder: str = "",
    value: str = "",
    error: str | None = None,
    class_name: str = "",
) -> tuple[Any, Any]:
    """Create a labeled input wrapper returning `(container_el, input_el)`."""
    input_classes = cn(
        "w-full rounded-lg border bg-slate-900/80 px-3.5 py-2 text-sm text-slate-100",
        "placeholder:text-slate-500 focus:outline-none focus:ring-2",
        "border-rose-500/80 focus:ring-rose-400"
        if error
        else "border-slate-700 focus:border-sky-400 focus:ring-sky-400/40",
        class_name,
    )
    input_el = html.INPUT(
        id=f"field-{name}",
        name=name,
        type="text",
        value=value,
        placeholder=placeholder,
        Class=input_classes,
    )
    children: list[Any] = [
        html.LABEL(
            label,
            **{"for": f"field-{name}"},
            Class="mb-1.5 block text-xs font-medium uppercase tracking-wide text-slate-300",
        ),
        input_el,
    ]
    if error:
        children.append(html.P(error, Class="mt-1 text-xs text-rose-400"))

    wrapper = html.DIV(children, Class="w-full")
    return wrapper, input_el
