"""Bounded exercise: an assertion of representation is not authorization.

The external check must establish the stated principal's grant or denial
of representation for the exact actor, act and occasion independently of
the bare assertion. This does not authenticate the evidence, decide
agency law, assess culpability, or determine whether the act is lawful.
"""
from collections.abc import Iterable
from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    UNKNOWN = "unknown"
    SUPPORTED = "supported"
    REFUTED = "refuted"
    CONFLICT = "conflict"


@dataclass(frozen=True)
class Claim:
    actor: str
    principal: str
    role: str
    act: str
    occasion: str

    def __post_init__(self) -> None:
        if any(not isinstance(v, str) or not v.strip()
               for v in (self.actor, self.principal, self.role,
                         self.act, self.occasion)):
            raise ValueError("all scope identifiers must be nonblank strings")


@dataclass(frozen=True)
class Receipt:
    claim: Claim
    confirms: bool
    independently_checked: bool

    def __post_init__(self) -> None:
        if not isinstance(self.claim, Claim):
            raise ValueError("receipt must identify a claim")
        if type(self.confirms) is not bool or type(self.independently_checked) is not bool:
            raise ValueError("receipt decisions must be Boolean")


def assess(claim: Claim, receipts: Iterable[Receipt]) -> Status:
    """Only checked, exactly scoped evidence contributes either polarity.

    Independence here is a supplied verification commitment, not a count of
    documents or evidence that the checker is impartial. A denial is not
    supplied by a failed search. Conflict is retained rather than voted away.
    """
    votes = {r.confirms for r in receipts
             if r.independently_checked and r.claim == claim}
    if votes == {True, False}:
        return Status.CONFLICT
    if votes == {True}:
        return Status.SUPPORTED
    if votes == {False}:
        return Status.REFUTED
    return Status.UNKNOWN
