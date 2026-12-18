"""A narrow model of temporal and cumulative authority budgets.

The records are invented.  The module does not authenticate a grant, decide
whether it is legitimate, or persist a real usage ledger.  It makes two
implementation obligations explicit: the issue time is part of the grant and
operation use accumulates against one grant identity.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BudgetGrant:
    grant_id: str
    issued_at: int
    ttl: int
    max_operations: int

    def live_at(self, tick: int) -> bool:
        return self.issued_at <= tick <= self.issued_at + self.ttl


def admits(grant: BudgetGrant, *, used: int, requested: int, tick: int) -> bool:
    """Check one request against the grant's fixed clock and cumulative use."""
    if min(used, requested, tick, grant.issued_at, grant.ttl, grant.max_operations) < 0:
        raise ValueError("budget fields and operation counts must be non-negative")
    return grant.live_at(tick) and used + requested <= grant.max_operations


def record_use(grant: BudgetGrant, *, used: int, requested: int, tick: int) -> int:
    """Return the new cumulative use or reject the request."""
    if not admits(grant, used=used, requested=requested, tick=tick):
        raise ValueError("request exceeds the fixed grant budget")
    return used + requested
