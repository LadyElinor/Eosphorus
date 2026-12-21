"""A later-of-two-events clock, not a legal or compliance determination.

Inputs are checked ticks in a common nonnegative integer time system.
None denotes a missing exact date, not a date of zero.
"""
from __future__ import annotations


def _tick(value: int | None, *, optional: bool = False) -> None:
    if optional and value is None:
        return
    if type(value) is not int or value < 0:
        raise ValueError("expected a nonnegative integer tick")


def maturity(
    first: int | None, second: int | None, duration: int, cutoff: int
) -> bool | None:
    """Whether the stipulated elapsed-time threshold has been reached.

    False: at least one known date or the time origin rules it out.
    True: both dates are known and both thresholds have been reached.
    None: insufficient dates; do not declare expiry or continued authority.
    """
    _tick(first, optional=True)
    _tick(second, optional=True)
    _tick(duration)
    _tick(cutoff)
    if cutoff < duration or any(
        date is not None and cutoff < date + duration
        for date in (first, second)
    ):
        return False
    if first is not None and second is not None:
        return True
    return None
