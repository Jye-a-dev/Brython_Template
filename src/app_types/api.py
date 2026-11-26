"""Global generic API response models."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ApiError:
    """Structured API error payload."""

    status: int
    message: str
    detail: str | None = None


@dataclass(frozen=True)
class ApiResponse[T]:
    """Standard API response wrapper."""

    success: bool
    data: T | None = None
    error: ApiError | None = None


@dataclass(frozen=True)
class PaginatedResponse[T]:
    """Standard paginated API response."""

    items: list[T]
    total: int
    page: int
    page_size: int
