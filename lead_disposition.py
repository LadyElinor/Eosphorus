"""Exact-lead dispositions, independent of parent-case progress labels."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Iterable


class Verdict(Enum):
    OPEN = "open"
    SUPPORTED = "supported"
    EXCLUDED = "excluded"
    CONTESTED = "contested"


class Status(Enum):
    UNASSESSED = "unassessed"
    OPEN = "open"
    SUPPORTED = "supported"
    EXCLUDED = "excluded"
    CONTESTED = "contested"
    CONFLICT = "conflict"


@dataclass(frozen=True)
class Lead:
    case_id: str
    question_id: str
    revision: str

    def __post_init__(self) -> None:
        for value in (self.case_id, self.question_id, self.revision):
            if not isinstance(value, str) or not value.strip():
                raise ValueError("lead keys require nonblank exact strings")


@dataclass(frozen=True)
class Receipt:
    lead: Lead
    verdict: Verdict
    checked: bool

    def __post_init__(self) -> None:
        if not isinstance(self.lead, Lead) or not isinstance(self.verdict, Verdict):
            raise TypeError("expected a Lead and Verdict")
        if type(self.checked) is not bool:
            raise TypeError("checked must be a boolean")


def assess(lead: Lead, receipts: Iterable[Receipt]) -> Status:
    """Checked, exact-key receipts only. Mixed dispositions remain unresolved.

    This is a declared current snapshot, not an adjudicator of supersession,
    actual evidence quality or the completeness of a question roster.
    """
    if not isinstance(lead, Lead):
        raise TypeError("expected a Lead")
    verdicts = {receipt.verdict for receipt in receipts
                if receipt.checked and receipt.lead == lead}
    if not verdicts:
        return Status.UNASSESSED
    if len(verdicts) > 1:
        return Status.CONFLICT
    return Status(next(iter(verdicts)).value)


def assess_roster(leads: Iterable[Lead], receipts: Iterable[Receipt]) -> dict[Lead, Status]:
    """Report every supplied lead, including unassessed ones."""
    snapshot = tuple(receipts)
    return {lead: assess(lead, snapshot) for lead in leads}
