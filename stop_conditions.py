"""Compare two explicitly supplied two-trigger stop clauses, not legal authority.

A missing observation is unknown, not false. Each unknown admits both Boolean
completions in this small model; correlated/impossible completions need external
warrant. NO_TRIGGER is not permission to act.
"""
from dataclasses import dataclass
from enum import Enum
from itertools import product


class Rule(Enum):
    ANY = "either"
    ALL = "both"


class Status(Enum):
    STOP = "stop"
    NO_TRIGGER = "no-trigger"
    UNRESOLVED = "unresolved"


@dataclass(frozen=True)
class Comparison:
    any_status: Status
    all_status: Status
    differences: tuple[tuple[bool, bool], ...]


def _completions(first: bool | None, second: bool | None):
    if any(v is not None and type(v) is not bool for v in (first, second)):
        raise ValueError("expected true, false, or unknown")
    return tuple(product(*((False, True) if v is None else (v,)
                            for v in (first, second))))


def _stops(rule: Rule, a: bool, b: bool) -> bool:
    if rule is Rule.ANY:
        return a or b
    if rule is Rule.ALL:
        return a and b
    raise ValueError("unrecognized stop rule")


def _status(rule: Rule, completions: tuple) -> Status:
    values = {_stops(rule, a, b) for a, b in completions}
    if values == {True}:
        return Status.STOP
    if values == {False}:
        return Status.NO_TRIGGER
    return Status.UNRESOLVED


def assess(rule: Rule, first: bool | None, second: bool | None) -> Status:
    return _status(rule, _completions(first, second))


def compare(first: bool | None, second: bool | None) -> Comparison:
    """Report the statuses and every compatible valuation on which they differ."""
    cases = _completions(first, second)
    return Comparison(_status(Rule.ANY, cases), _status(Rule.ALL, cases),
                      tuple((a, b) for a, b in cases if a != b))
