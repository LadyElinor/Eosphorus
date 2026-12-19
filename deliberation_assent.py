"""Documented unanimous support, not truth, voluntary consent or authority.

One exact matter/revision and final-response window. The supplied roster
and current response inventory must be checked; prior opinions do not count.
A row claimed as current may not contradict another current row.
"""
from dataclasses import dataclass
from enum import Enum


def _nat(value):
    if type(value) is not int or value < 0:
        raise ValueError("expected nonnegative exact integer")


class Position(Enum):
    SUPPORT = "support"
    OPPOSE = "oppose"
    ABSTAIN = "abstain"


@dataclass(frozen=True)
class Scope:
    matter: int
    revision: int
    opened: int
    closed: int

    def __post_init__(self):
        for v in (self.matter, self.revision, self.opened, self.closed):
            _nat(v)


@dataclass(frozen=True)
class Response:
    reviewer: int
    matter: int
    revision: int
    day: int
    position: Position
    verified: bool

    def __post_init__(self):
        for v in (self.reviewer, self.matter, self.revision, self.day):
            _nat(v)
        if type(self.position) is not Position or type(self.verified) is not bool:
            raise ValueError("invalid position or verification")


def unanimous(checked, scope, roster, responses):
    """Every listed current response must match and every roster member respond."""
    if type(checked) is not bool or type(scope) is not Scope:
        raise ValueError("invalid checked flag or scope")
    roster, responses = tuple(roster), tuple(responses)
    for v in roster:
        _nat(v)
    if any(type(r) is not Response for r in responses):
        raise ValueError("expected Response records")
    return (checked and bool(roster)
            and all(r.reviewer in roster and r.matter == scope.matter
                    and r.revision == scope.revision
                    and scope.opened <= r.day <= scope.closed
                    and r.position is Position.SUPPORT and r.verified
                    for r in responses)
            and set(roster) <= {r.reviewer for r in responses})
