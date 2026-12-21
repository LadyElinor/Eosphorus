"""Separate a report revision from a checked change in the measured state.

All examples are invented. Endpoint accuracy and comparability are premises,
not certifications produced by this module.
"""
from __future__ import annotations


def _count(value: int | None, *, optional: bool = False) -> None:
    if optional and value is None:
        return
    if type(value) is not int or value < 0:
        raise ValueError("expected a nonnegative integer count")


def report_changed(before: int, after: int) -> bool:
    """Literal field difference; neither input needs to be true."""
    _count(before)
    _count(after)
    return before != after


def actual_changed(
    before: int | None, after: int | None, *, comparable: bool
) -> bool | None:
    """Conditional endpoint change; None means unresolved, not unchanged."""
    _count(before, optional=True)
    _count(after, optional=True)
    if type(comparable) is not bool:
        raise ValueError("comparability must be a checked boolean")
    if not comparable or before is None or after is None:
        return None
    return before != after
