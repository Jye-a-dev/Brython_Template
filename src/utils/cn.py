"""Tailwind CSS class merging helper."""

from __future__ import annotations


def cn(*classes: str | None) -> str:
    """Merge class strings and deduplicate tokens while preserving order."""
    seen: set[str] = set()
    ordered: list[str] = []
    for group in classes:
        if not group:
            continue
        for token in group.split():
            if token not in seen:
                seen.add(token)
                ordered.append(token)
    return " ".join(ordered)
