"""UI component for the `example` feature."""

from __future__ import annotations

from typing import Any

from browser import html

from components.ui.app_button import AppButton
from components.ui.app_input import AppInput
from features.example.services.example_service import example_service
from features.example.types.example_types import ExampleItem, ExampleStatus
from lib.validator import ValidationError
from utils.cn import cn


def _lucide_check_svg(done: bool) -> Any:
    """Return an inline Lucide check-circle SVG icon."""
    stroke = "#38bdf8" if done else "#64748b"
    svg = html.DIV(Class="flex h-5 w-5 shrink-0 items-center justify-center")
    svg.html = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" '
        f'viewBox="0 0 24 24" fill="none" stroke="{stroke}" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round">'
        f'<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/>'
        f'<polyline points="22 4 12 14.01 9 11.01"/></svg>'
    )
    return svg


def _lucide_trash_svg() -> Any:
    """Return an inline Lucide trash-2 SVG icon."""
    icon = html.SPAN(Class="inline-flex items-center")
    icon.html = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" '
        'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/>'
        '<path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/></svg>'
    )
    return icon


def ExampleBoard() -> Any:
    """Render the interactive example form and reactive item list."""
    root = html.DIV(Class="space-y-6")
    form_slot = html.DIV()
    list_slot = html.DIV(Class="space-y-3")

    errors: dict[str, str] = {}
    draft_title = ""
    draft_desc = ""

    def render_form() -> None:
        form_slot.clear()
        title_wrap, title_input = AppInput(
            name="title",
            label="Tiêu đề công việc",
            placeholder="Ví dụ: Tích hợp API người dùng",
            value=draft_title,
            error=errors.get("title"),
        )
        desc_wrap, desc_input = AppInput(
            name="description",
            label="Mô tả ngắn",
            placeholder="Không bắt buộc (tối đa 200 ký tự)",
            value=draft_desc,
            error=errors.get("description"),
        )

        def on_submit(ev: Any) -> None:
            nonlocal draft_title, draft_desc, errors
            ev.preventDefault()
            draft_title = str(title_input.value)
            draft_desc = str(desc_input.value)
            try:
                example_service.add_item(draft_title, draft_desc)
                draft_title = ""
                draft_desc = ""
                errors = {}
            except ValidationError as exc:
                errors = exc.to_dict()
            render_form()

        form = html.FORM(
            [
                html.DIV([title_wrap, desc_wrap], Class="grid gap-4 sm:grid-cols-2"),
                html.DIV(
                    [AppButton("Thêm công việc", button_type="submit", variant="primary")],
                    Class="mt-4 flex justify-end",
                ),
            ],
            Class="rounded-xl border border-slate-800 bg-slate-900/60 p-5",
        )
        form.bind("submit", on_submit)
        form_slot <= form

    def render_list(items: list[ExampleItem]) -> None:
        list_slot.clear()
        if not items:
            list_slot <= html.P(
                "Chưa có công việc nào. Hãy thêm công việc mới ở trên.",
                Class="rounded-xl border border-dashed border-slate-800 p-6 text-center "
                "text-sm text-slate-400",
            )
            return

        for item in items:
            is_done = item.status == ExampleStatus.DONE
            toggle_btn = html.BUTTON(
                [
                    _lucide_check_svg(is_done),
                    html.DIV(
                        [
                            html.P(
                                item.title,
                                Class=cn(
                                    "text-sm font-medium",
                                    "line-through text-slate-500" if is_done else "text-slate-100",
                                ),
                            ),
                            html.P(
                                item.description or "Không có mô tả",
                                Class="text-xs text-slate-400",
                            ),
                        ],
                        Class="text-left",
                    ),
                ],
                type="button",
                Class="flex flex-1 cursor-pointer items-start gap-3",
            )

            def make_toggle(target_id: int) -> Any:
                def _handler(_ev: Any) -> None:
                    example_service.toggle_item(target_id)

                return _handler

            toggle_btn.bind("click", make_toggle(item.id))

            del_btn = html.BUTTON(
                _lucide_trash_svg(),
                type="button",
                title="Xóa",
                Class="cursor-pointer rounded-lg p-2 text-slate-400 transition-colors "
                "hover:bg-rose-500/10 hover:text-rose-400",
            )

            def make_remove(target_id: int) -> Any:
                def _handler(_ev: Any) -> None:
                    example_service.remove_item(target_id)

                return _handler

            del_btn.bind("click", make_remove(item.id))

            card = html.DIV(
                [toggle_btn, del_btn],
                Class="flex items-center justify-between gap-4 rounded-xl border "
                "border-slate-800 bg-slate-900/50 px-4 py-3.5 transition-colors "
                "hover:border-slate-700",
            )
            list_slot <= card

    example_service.subscribe(render_list)
    render_form()
    render_list(example_service.get_items())

    root <= form_slot
    root <= list_slot
    return root
