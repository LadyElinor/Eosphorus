"""Separate a supplied permission judgment from uniqueness within a checked scope.

Each alternative must represent a distinct option assessed under the same
normative criteria and circumstances as the chosen option. The completeness
flag is an explicit external premise, not something this exercise verifies.
No result confers authority, proves feasibility, or ranks permitted choices.
"""
from enum import Enum


class Verdict(Enum):
    PERMITTED = "permitted"
    BARRED = "barred"
    UNRESOLVED = "unresolved"


class Result(Enum):
    NOT_PERMITTED = "not-permitted"
    UNRESOLVED = "unresolved"
    NON_UNIQUE = "non-unique"
    ONLY_IN_SCOPE = "only-in-checked-scope"


def assess(chosen: Verdict, alternatives: tuple[Verdict, ...],
           scope_checked: bool) -> Result:
    """Assess uniqueness only for a supplied permitted choice."""
    if (not isinstance(chosen, Verdict) or type(alternatives) is not tuple
            or any(not isinstance(v, Verdict) for v in alternatives)
            or type(scope_checked) is not bool):
        raise ValueError("expected verdicts, a tuple of alternatives and a Boolean scope flag")
    if chosen is Verdict.BARRED:
        return Result.NOT_PERMITTED
    if chosen is Verdict.UNRESOLVED:
        return Result.UNRESOLVED
    if Verdict.PERMITTED in alternatives:
        return Result.NON_UNIQUE
    if scope_checked and all(v is Verdict.BARRED for v in alternatives):
        return Result.ONLY_IN_SCOPE
    return Result.UNRESOLVED
