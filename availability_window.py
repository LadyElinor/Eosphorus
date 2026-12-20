"""Finite scheduled availability, not a forecast or authorization check.

Each distinct unit has one supplied activation tick and persists thereafter.
Expiry, revocation, uncertainty and legal validity are outside this exercise.
"""
from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class WindowCounts:
    now: int
    future: int
    later: int

    @property
    def reported(self) -> int:
        return self.now + self.future


def count_window(now: int, horizon: int,
                 units: Iterable[tuple[str, int]]) -> WindowCounts:
    """Partition a fixed roster by inclusive current and horizon cutoffs."""
    def tick(value):
        return type(value) is int and value >= 0

    if not tick(now) or not tick(horizon) or horizon < now:
        raise ValueError("require nonnegative integer ticks with now <= horizon")
    seen = set()
    present = future = later = 0
    for key, activation in units:
        if not isinstance(key, str) or not key or key.strip() != key:
            raise ValueError("unit requires exact nonblank identifier")
        if key in seen or not tick(activation):
            raise ValueError("duplicate unit or invalid activation tick")
        seen.add(key)
        if activation <= now:
            present += 1
        elif activation <= horizon:
            future += 1
        else:
            later += 1
    return WindowCounts(present, future, later)
