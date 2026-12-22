"""Scoped readiness at the intended decision cutoff, not legal clearance.

The input roster and validity intervals are supplied assessments, not
inferred from aggregate progress or prospective funding milestones.
"""
from dataclasses import dataclass
from typing import Iterable

KINDS = ("land", "utilities", "agreements")


def _identity(value: str) -> None:
    if type(value) is not str or not value.strip():
        raise ValueError("nonempty identity required")


def _time(value: int) -> None:
    if type(value) is not int or value < 0:
        raise ValueError("cutoff must be a nonnegative integer")


def _finding(value: bool | None) -> None:
    if value is not None and type(value) is not bool:
        raise ValueError("finding must be true, false or unresolved")


@dataclass(frozen=True)
class Receipt:
    front: str
    revision: str
    kind: str
    available_at: int
    valid_through: int
    finding: bool | None

    def __post_init__(self) -> None:
        _identity(self.front)
        _identity(self.revision)
        if self.kind not in KINDS:
            raise ValueError("unrecognized prerequisite")
        _time(self.available_at)
        _time(self.valid_through)
        if self.available_at > self.valid_through:
            raise ValueError("invalid evidence interval")
        _finding(self.finding)


def query(receipt: Receipt, front: str, revision: str,
          kind: str, cutoff: int) -> bool | None:
    _identity(front)
    _identity(revision)
    _time(cutoff)
    if kind not in KINDS:
        raise ValueError("unrecognized prerequisite")
    if (receipt.front, receipt.revision, receipt.kind) != (front, revision, kind):
        return None
    if not receipt.available_at <= cutoff <= receipt.valid_through:
        return None
    return receipt.finding


def readiness(front: str, revision: str, cutoff: int,
              receipts: Iterable[Receipt], *, roster_complete: bool) -> bool | None:
    """Evaluate the three stipulated conditions; never derive permission.

    Duplicate current-scope, currently available assessments require
    resolution outside this exercise, rather than last-write-wins.
    A false finding blocks even when other conditions remain unknown.
    """
    _identity(front)
    _identity(revision)
    _time(cutoff)
    if type(roster_complete) is not bool:
        raise ValueError("roster completeness must be explicit")
    checks: dict[str, bool | None] = {}
    for receipt in receipts:
        if not isinstance(receipt, Receipt):
            raise ValueError("expected a Receipt")
        if (receipt.front, receipt.revision) != (front, revision):
            continue
        if not receipt.available_at <= cutoff <= receipt.valid_through:
            continue
        if receipt.kind in checks:
            raise ValueError("resolve overlapping assessments explicitly")
        checks[receipt.kind] = receipt.finding
    if False in checks.values():
        return False
    if roster_complete and all(checks.get(kind) is True for kind in KINDS):
        return True
    return None
