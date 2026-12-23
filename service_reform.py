"""Bounded advisory review of essential-service reform and residual duties.

Affirmative findings are supplied, not authenticated. False/None never pass.
No result authorizes a contract, establishes eligibility, or executes a remedy.
"""
from dataclasses import dataclass, replace


def nat(value):
    if type(value) is not int or value < 0:
        raise ValueError("expected a nonnegative integer")
    return value


def finding(value):
    if value is not None and type(value) is not bool:
        raise ValueError("expected True, False or None")


def keys(values):
    if type(values) is not tuple:
        raise ValueError("expected a tuple of identifiers")
    for value in values:
        nat(value)
    if len(set(values)) != len(values):
        raise ValueError("duplicate identifiers")


@dataclass(frozen=True)
class Cell:
    # One canonical cohort x service x window identity.
    key: int
    floor: int
    delivered: int
    denials_checked: bool | None
    overpayments_checked: bool | None
    human_review: bool | None

    def __post_init__(self):
        for value in (self.key, self.floor, self.delivered):
            nat(value)
        for value in (self.denials_checked, self.overpayments_checked,
                      self.human_review):
            finding(value)

    def passes(self):
        return (self.delivered >= self.floor and self.denials_checked is True
                and self.overpayments_checked is True and self.human_review is True)


@dataclass(frozen=True)
class Duty:
    key: int
    resolved: bool | None
    conflict: bool | None

    def __post_init__(self):
        nat(self.key)
        finding(self.resolved)
        finding(self.conflict)

    def passes(self):
        return self.resolved is True and self.conflict is False


@dataclass(frozen=True)
class Review:
    provider: int
    public_owner: int
    revision: int
    reviewed_revision: int
    required_cells: tuple[int, ...]
    cells: tuple[Cell, ...]
    required_duties: tuple[int, ...]
    duties: tuple[Duty, ...]
    roster_verified: bool | None
    duty_roster_verified: bool | None
    public_responsibility: bool | None
    fallback_verified: bool | None
    burden_audited: bool | None
    comparator_reviewed: bool | None
    dissent_reviewed: bool | None

    def __post_init__(self):
        for value in (self.provider, self.public_owner, self.revision,
                      self.reviewed_revision):
            nat(value)
        keys(self.required_cells)
        keys(self.required_duties)
        if type(self.cells) is not tuple or any(type(c) is not Cell for c in self.cells):
            raise ValueError("invalid cell roster")
        if type(self.duties) is not tuple or any(type(d) is not Duty for d in self.duties):
            raise ValueError("invalid duty roster")
        keys(tuple(c.key for c in self.cells))
        keys(tuple(d.key for d in self.duties))
        for value in (self.roster_verified, self.duty_roster_verified,
                      self.public_responsibility, self.fallback_verified,
                      self.burden_audited, self.comparator_reviewed, self.dissent_reviewed):
            finding(value)


def screen(r: Review):
    cells = (bool(r.required_cells) and r.roster_verified is True
             and tuple(c.key for c in r.cells) == r.required_cells
             and all(c.passes() for c in r.cells))
    duties = (r.duty_roster_verified is True
              and tuple(d.key for d in r.duties) == r.required_duties
              and all(d.passes() for d in r.duties))
    service = (cells and r.revision == r.reviewed_revision
               and all(v is True for v in (r.public_responsibility, r.fallback_verified,
                                             r.burden_audited, r.comparator_reviewed,
                                             r.dissent_reviewed)))
    return {"service_review": service, "residual_duties_review": duties,
            "closure_review": service and duties}


def replace_provider(r: Review, provider: int) -> Review:
    """Replacement changes the revision, not the responsible public owner or ledger."""
    nat(provider)
    if provider == r.provider:
        raise ValueError("replacement requires a different provider")
    return replace(r, provider=provider, revision=r.revision + 1)


def judgment(gross: int, credits: int, other_offsets: int, cash_received: int | None):
    """Signed principal and separately observed cash; interest is not inferred."""
    for value in (gross, credits, other_offsets):
        nat(value)
    if cash_received is not None:
        nat(cash_received)
    return {"net_principal": gross - credits - other_offsets,
            "cash_received": cash_received}


def net_saving(baseline: int, administration: int, transition: int,
               shifted_cost: int, comparable_complete: bool | None):
    """Matched lifecycle monetary costs; categories assumed disjoint.

    Nonmonetary harms and service gates are separate, not offset by savings.
    """
    for value in (baseline, administration, transition, shifted_cost):
        nat(value)
    finding(comparable_complete)
    return baseline - administration - transition - shifted_cost if comparable_complete is True else None
