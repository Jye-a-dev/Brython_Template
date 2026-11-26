"""Runtime environment configuration loaded from `./public/env.json`."""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from browser import ajax

from lib.validator import BaseSchema, FieldIssue, ValidationError


@dataclass
class EnvConfig(BaseSchema):
    """Typed public environment configuration."""

    APP_ENV: str = "development"
    APP_URL: str = "http://localhost:5000"
    API_BASE_URL: str = "http://localhost:8000/api"

    def custom_validate(self) -> list[FieldIssue]:
        issues: list[FieldIssue] = []
        if not self.APP_ENV.strip():
            issues.append(FieldIssue("APP_ENV", "APP_ENV không được để trống"))
        if not self.APP_URL.startswith(("http://", "https://")):
            issues.append(FieldIssue("APP_URL", "APP_URL phải bắt đầu bằng http:// hoặc https://"))
        if not self.API_BASE_URL.startswith(("http://", "https://")):
            issues.append(
                FieldIssue("API_BASE_URL", "API_BASE_URL phải bắt đầu bằng http:// hoặc https://")
            )
        return issues


_current_env: EnvConfig = EnvConfig()


def get_env() -> EnvConfig:
    """Return the currently loaded `EnvConfig` instance."""
    return _current_env


def load_env(on_ready: Callable[[EnvConfig], None]) -> None:
    """Fetch `./public/env.json` asynchronously via `browser.ajax` with safe fallback."""
    global _current_env

    def handle_complete(req: Any) -> None:
        global _current_env
        if req.status == 200:
            try:
                raw: dict[str, Any] = json.loads(req.text)
                _current_env = EnvConfig.from_dict(raw)
            except (json.JSONDecodeError, ValidationError):
                _current_env = EnvConfig()
        else:
            _current_env = EnvConfig()
        on_ready(_current_env)

    def handle_error(_req: Any) -> None:
        global _current_env
        _current_env = EnvConfig()
        on_ready(_current_env)

    req = ajax.Ajax()
    req.bind("complete", handle_complete)
    req.bind("error", handle_error)
    req.open("GET", "./public/env.json", True)
    req.send()
