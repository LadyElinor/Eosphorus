"""Summarize signed movements without erasing their opposing magnitudes.

Rows must share measure, period, units and currency. Completeness and an
operative version per identity are supplied, not authenticated by this model.
Amounts are integer smallest units, not estimates or balance snapshots.
"""

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Entry:
    identity: str
    amount: int | None
    action: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.identity, str) or not self.identity.strip():
            raise ValueError("entry identity required")
        if self.amount is not None and type(self.amount) is not int:
            raise ValueError("amount must be integer smallest units or unresolved")
        if self.action is not None and not isinstance(self.action, str):
            raise ValueError("action must be a supplied label or unresolved")


@dataclass(frozen=True)
class Movement:
    added: int
    released: int
    row_count: int
    zero_rows: int

    @property
    def net(self) -> int:
        return self.added - self.released

    @property
    def gross(self) -> int:
        return self.added + self.released


def summarize(entries: Iterable[Entry], *, complete: bool) -> Movement | None:
    """Withhold exact totals for incomplete or unresolved rosters.

    Reject repeated identities rather than silently summing or choosing a
    version. Zero-valued rows count as rows, not necessarily cash movement.
    The action label is not inferred from the amount.
    """
    rows = tuple(entries)
    if type(complete) is not bool:
        raise ValueError("completeness must be explicit")
    if len({r.identity for r in rows}) != len(rows):
        raise ValueError("repeated entry identity")
    if not complete or any(r.amount is None for r in rows):
        return None
    amounts = [r.amount for r in rows if r.amount is not None]
    return Movement(
        sum(n for n in amounts if n > 0),
        -sum(n for n in amounts if n < 0),
        len(rows),
        sum(n == 0 for n in amounts),
    )
