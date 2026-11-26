"""Reactive state & business logic for the `example` feature."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace

from features.example.schemas.example_schema import CreateExampleSchema
from features.example.types.example_types import ExampleItem, ExampleStatus


class ExampleService:
    """Manages reactive example items in memory."""

    def __init__(self) -> None:
        self._next_id = 3
        self._items: list[ExampleItem] = [
            ExampleItem(
                id=1,
                title="Chạy local Brython runtime",
                description="Nạp từ ./public/vendor/brython.js với pythonpath=['src']",
                status=ExampleStatus.DONE,
            ),
            ExampleItem(
                id=2,
                title="Validate dữ liệu thuần Python",
                description="Kiểm tra BaseSchema & mypy --strict trên trình duyệt",
                status=ExampleStatus.PENDING,
            ),
        ]
        self._listeners: list[Callable[[list[ExampleItem]], None]] = []

    def get_items(self) -> list[ExampleItem]:
        """Return a shallow copy of current items."""
        return list(self._items)

    def add_item(self, title: str, description: str) -> ExampleItem:
        """Validate input with `CreateExampleSchema` and append a new item."""
        validated = CreateExampleSchema(title=title, description=description)
        item = ExampleItem(
            id=self._next_id,
            title=validated.title.strip(),
            description=validated.description.strip(),
            status=ExampleStatus.PENDING,
        )
        self._next_id += 1
        self._items.insert(0, item)
        self._notify()
        return item

    def toggle_item(self, item_id: int) -> None:
        """Toggle an item's completion status."""
        updated: list[ExampleItem] = []
        for item in self._items:
            if item.id == item_id:
                next_status = (
                    ExampleStatus.DONE
                    if item.status == ExampleStatus.PENDING
                    else ExampleStatus.PENDING
                )
                updated.append(replace(item, status=next_status))
            else:
                updated.append(item)
        self._items = updated
        self._notify()

    def remove_item(self, item_id: int) -> None:
        """Delete an item by id."""
        self._items = [item for item in self._items if item.id != item_id]
        self._notify()

    def subscribe(self, listener: Callable[[list[ExampleItem]], None]) -> Callable[[], None]:
        """Subscribe to item list changes."""
        self._listeners.append(listener)

        def unsubscribe() -> None:
            if listener in self._listeners:
                self._listeners.remove(listener)

        return unsubscribe

    def _notify(self) -> None:
        snapshot = self.get_items()
        for listener in list(self._listeners):
            listener(snapshot)


example_service = ExampleService()
