"""Domain types for the `example` feature."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class ExampleStatus(StrEnum):
    """Completion state of an example task."""

    PENDING = "pending"
    DONE = "done"


@dataclass(frozen=True)
class ExampleItem:
    """Single task item in the example feature."""

    id: int
    title: str
    description: str
    status: ExampleStatus = ExampleStatus.PENDING
