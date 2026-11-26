"""Pure-Python typed schema validation compatible with Brython & mypy --strict."""

from __future__ import annotations

from dataclasses import MISSING, dataclass, fields
from typing import Any, Self, get_args, get_origin, get_type_hints


@dataclass(frozen=True)
class FieldIssue:
    """Single field validation failure."""

    field: str
    message: str


class ValidationError(ValueError):
    """Raised when schema validation fails."""

    def __init__(self, issues: list[FieldIssue]) -> None:
        self.issues = issues
        summary = "; ".join(f"{issue.field}: {issue.message}" for issue in issues)
        super().__init__(summary or "Validation failed")

    def to_dict(self) -> dict[str, str]:
        """Map each invalid field name to its first error message."""
        result: dict[str, str] = {}
        for issue in self.issues:
            if issue.field not in result:
                result[issue.field] = issue.message
        return result


def _is_instance_of_type(value: Any, expected_type: Any) -> bool:
    """Check runtime type compatibility for common Python typing annotations."""
    if expected_type is Any:
        return True

    origin = get_origin(expected_type)
    if origin is None:
        if isinstance(expected_type, type):
            if expected_type is float and isinstance(value, int) and not isinstance(value, bool):
                return True
            if expected_type is int and isinstance(value, bool):
                return False
            return isinstance(value, expected_type)
        return True

    args = get_args(expected_type)
    if str(origin) == "typing.Union" or getattr(origin, "__name__", "") == "UnionType":
        return any(_is_instance_of_type(value, arg) for arg in args)

    if origin is list and isinstance(value, list):
        if not args:
            return True
        return all(_is_instance_of_type(item, args[0]) for item in value)

    if origin is dict and isinstance(value, dict):
        if len(args) != 2:
            return True
        return all(
            _is_instance_of_type(k, args[0]) and _is_instance_of_type(v, args[1])
            for k, v in value.items()
        )

    return isinstance(value, origin) if isinstance(origin, type) else True


@dataclass
class BaseSchema:
    """Base class for pure-Python typed schemas running on Brython."""

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        """Validate field types and custom rules, raising `ValidationError` on failure."""
        issues: list[FieldIssue] = []
        hints = get_type_hints(type(self))

        for f in fields(self):
            expected = hints.get(f.name, Any)
            value = getattr(self, f.name)
            if not _is_instance_of_type(value, expected):
                issues.append(
                    FieldIssue(
                        field=f.name,
                        message=f"Expected {expected}, got {type(value).__name__}",
                    )
                )

        issues.extend(self.custom_validate())
        if issues:
            raise ValidationError(issues)

    def custom_validate(self) -> list[FieldIssue]:
        """Override in subclasses to add domain-specific validation rules."""
        return []

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        """Construct and validate a schema instance from a raw dictionary."""
        field_names = {f.name for f in fields(cls)}
        filtered = {k: v for k, v in data.items() if k in field_names}
        missing = [
            f.name
            for f in fields(cls)
            if f.name not in filtered and f.default is MISSING and f.default_factory is MISSING
        ]
        if missing:
            raise ValidationError(
                [FieldIssue(field=name, message="Trường này là bắt buộc") for name in missing]
            )
        return cls(**filtered)
