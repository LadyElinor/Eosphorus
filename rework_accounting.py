"""Count distinct supplied rework events by case, including zero-event cases.

This is a bounded accounting exercise, not a measure of merit, harm or fairness.
The roster, case identity, event meaning and observation window are external
commitments; the caller must establish them before comparing results.
"""
from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class ReworkEvent:
    event_id: str
    case_id: str


@dataclass(frozen=True)
class ReworkReport:
    counts: tuple[tuple[str, int], ...]
    total: int
    peak: int
    above_cap: tuple[str, ...]


def _valid_id(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def account_rework(
    roster: Iterable[str], events: Iterable[ReworkEvent], cap: int
) -> ReworkReport:
    """Reject ambiguous or out-of-roster events rather than silently drop them."""
    if type(cap) is not int or cap < 0:
        raise ValueError("nonnegative integer cap required")
    counts: dict[str, int] = {}
    for case in roster:
        if not _valid_id(case) or case in counts:
            raise ValueError("invalid or duplicate case identifier")
        counts[case] = 0
    if not counts:
        raise ValueError("nonempty roster required")
    seen: set[str] = set()
    for event in events:
        if not _valid_id(event.event_id) or event.event_id in seen:
            raise ValueError("invalid or duplicate event identifier")
        if not _valid_id(event.case_id) or event.case_id not in counts:
            raise ValueError("event outside declared roster")
        seen.add(event.event_id)
        counts[event.case_id] += 1
    return ReworkReport(
        tuple(counts.items()),
        sum(counts.values()),
        max(counts.values()),
        tuple(case for case, count in counts.items() if count > cap),
    )
