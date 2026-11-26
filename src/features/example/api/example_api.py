"""Async API calls for the `example` feature via `browser.ajax`."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from app_types.api import ApiResponse
from lib.http_client import request_json


def fetch_examples(on_result: Callable[[ApiResponse[Any]], None]) -> None:
    """Fetch example items from the configured backend API."""
    request_json("GET", "/examples", on_result=on_result)
