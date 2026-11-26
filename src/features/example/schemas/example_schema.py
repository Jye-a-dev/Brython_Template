"""Validation schemas for the `example` feature."""

from __future__ import annotations

from dataclasses import dataclass

from lib.validator import BaseSchema, FieldIssue


@dataclass
class CreateExampleSchema(BaseSchema):
    """Schema validating creation of an `ExampleItem`."""

    title: str
    description: str = ""

    def custom_validate(self) -> list[FieldIssue]:
        issues: list[FieldIssue] = []
        clean_title = self.title.strip()
        if len(clean_title) < 3:
            issues.append(FieldIssue("title", "Tiêu đề phải có ít nhất 3 ký tự"))
        elif len(clean_title) > 80:
            issues.append(FieldIssue("title", "Tiêu đề tối đa 80 ký tự"))

        if len(self.description.strip()) > 200:
            issues.append(FieldIssue("description", "Mô tả tối đa 200 ký tự"))
        return issues
