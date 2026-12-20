"""Recognition under one stipulated conditional-release rule, not a legal test.

Amounts must refer to the same obligation, unit and accounting cutoff.
The gates are observations to verify, not conclusions inferred from balances.
"""
from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    PAID = "paid"
    RELEASE_RECOGNIZED = "conditional-release-recognized"
    GATE_NOT_MET = "conditional-release-gate-not-met"
    UNRESOLVED = "conditional-release-unresolved"


@dataclass(frozen=True)
class Case:
    due: int
    credited: int
    horizon_reached: bool | None
    available_applied: bool | None
    request_verified: bool | None
    effective_release_verified: bool | None


@dataclass(frozen=True)
class Assessment:
    status: Status
    credited: int
    unreceived_against_original_amount: int


def assess(case: Case) -> Assessment:
    """A release never manufactures a cash receipt or establishes other duties."""
    if not isinstance(case, Case):
        raise ValueError("expected a case")
    if (type(case.due) is not int or type(case.credited) is not int
            or not 0 <= case.credited <= case.due):
        raise ValueError("expected 0 <= credited <= due, integer amounts")
    gates = (case.horizon_reached, case.available_applied,
             case.request_verified, case.effective_release_verified)
    if any(g is not None and type(g) is not bool for g in gates):
        raise ValueError("gates must be true, false or unknown")
    gap = case.due - case.credited
    if gap == 0:
        status = Status.PAID
    elif all(g is True for g in gates):
        status = Status.RELEASE_RECOGNIZED
    elif any(g is False for g in gates):
        status = Status.GATE_NOT_MET
    else:
        status = Status.UNRESOLVED
    return Assessment(status, case.credited, gap)
