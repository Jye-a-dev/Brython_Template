"""Async HTTP client wrapper over `browser.ajax`."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from browser import ajax

from app_types.api import ApiError, ApiResponse
from config.env import get_env


def request_json(
    method: str,
    endpoint: str,
    on_result: Callable[[ApiResponse[Any]], None],
    payload: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
) -> None:
    """Send an async JSON HTTP request via `browser.ajax`."""
    base_url = get_env().API_BASE_URL.rstrip("/")
    path = endpoint if endpoint.startswith("/") else f"/{endpoint}"
    url = endpoint if endpoint.startswith(("http://", "https://")) else f"{base_url}{path}"

    def on_complete(req: Any) -> None:
        if 200 <= int(req.status) < 300:
            try:
                parsed = json.loads(req.text) if req.text else None
                on_result(ApiResponse(success=True, data=parsed))
            except json.JSONDecodeError as exc:
                on_result(
                    ApiResponse(
                        success=False,
                        error=ApiError(
                            status=int(req.status),
                            message="Invalid JSON response",
                            detail=str(exc),
                        ),
                    )
                )
        else:
            on_result(
                ApiResponse(
                    success=False,
                    error=ApiError(
                        status=int(req.status),
                        message=f"HTTP {req.status}",
                        detail=str(req.text) if req.text else None,
                    ),
                )
            )

    def on_error(_req: Any) -> None:
        on_result(
            ApiResponse(
                success=False,
                error=ApiError(status=0, message="Network error"),
            )
        )

    req = ajax.Ajax()
    req.bind("complete", on_complete)
    req.bind("error", on_error)
    req.open(method.upper(), url, True)
    req.set_header("Content-Type", "application/json")
    if headers:
        for key, value in headers.items():
            req.set_header(key, value)

    body = json.dumps(payload) if payload is not None else None
    req.send(body)
