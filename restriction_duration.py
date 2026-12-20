"""Account for a supplied cumulative time limit on one stable restriction scope.

Half-open exact integer time intervals; scope, underlying records, and cap
must be independently warranted. No determination of legality or necessity.
"""
from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Restriction:
    order_id: str
    subject: str
    scope: str
    start: int
    end: int


@dataclass(frozen=True)
class DurationAccount:
    total_order_ticks: int
    distinct_ticks: int
    longest_continuous_ticks: int
    max_order_ticks: int
    cap_exceeded: bool


def _identity(value: object) -> bool:
    return isinstance(value, str) and bool(value) and value.strip() == value


def _tick(value: object) -> bool:
    return type(value) is int and value >= 0


def account_restrictions(subject: str, scope: str, window_start: int,
                         window_end: int, cap: int,
                         orders: Iterable[Restriction]) -> DurationAccount:
    """Count the union of clipped intervals for the specified subject/scope.

    Reject mismatched rows rather than silently omitting them. The caller
    must establish the common scope, completeness, and applicable window.
    """
    if not _identity(subject) or not _identity(scope):
        raise ValueError("subject and scope must be exact identifiers")
    if (not all(_tick(x) for x in (window_start, window_end, cap))
            or window_start >= window_end):
        raise ValueError("expected nonempty nonnegative integer window and cap")
    seen = set()
    intervals = []
    for order in orders:
        if (not _identity(order.order_id) or order.order_id in seen
                or order.subject != subject or order.scope != scope):
            raise ValueError("duplicate/invalid identifier or mismatched subject/scope")
        if not (_tick(order.start) and _tick(order.end) and order.start < order.end):
            raise ValueError("expected nonempty nonnegative integer interval")
        seen.add(order.order_id)
        lo, hi = max(order.start, window_start), min(order.end, window_end)
        if lo < hi:
            intervals.append((lo, hi))
    total = sum(hi - lo for lo, hi in intervals)
    largest = max((hi - lo for lo, hi in intervals), default=0)
    merged = []
    for lo, hi in sorted(intervals):
        if merged and lo <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    distinct = sum(hi - lo for lo, hi in merged)
    longest = max((hi - lo for lo, hi in merged), default=0)
    return DurationAccount(total, distinct, longest, largest, distinct > cap)
