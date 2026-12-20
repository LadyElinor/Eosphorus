"""An explicit non-objection is neither an affirmative grant nor silence.

This exercise checks a chosen two-office rule at a fixed decision snapshot.
Authority, evidence authenticity, validity periods, withdrawals (including
grant denials), other duties and the applicable rule are resolved externally.
No result here authorizes actual execution.
"""
from collections.abc import Iterable
from dataclasses import dataclass
from enum import Enum


class Kind(Enum):
    GRANT = "grant"
    NO_OBJECTION = "no objection"
    OBJECTION = "objection"


@dataclass(frozen=True)
class Scope:
    actor: str
    act: str
    occasion: str

    def __post_init__(self) -> None:
        if any(not isinstance(v, str) or not v.strip()
               for v in (self.actor, self.act, self.occasion)):
            raise ValueError("scope identifiers must be nonblank strings")


@dataclass(frozen=True)
class Receipt:
    scope: Scope
    office: str
    kind: Kind
    checked: bool

    def __post_init__(self) -> None:
        if (not isinstance(self.scope, Scope) or
                not isinstance(self.office, str) or not self.office.strip() or
                not isinstance(self.kind, Kind) or type(self.checked) is not bool):
            raise ValueError("receipt must identify a scope, office, kind and check")


def ready(scope: Scope, grantor: str, reviewer: str, receipts: Iterable[Receipt],
          *, standing_authority: bool = False) -> bool:
    """Evaluate only the specified rule, assuming supplied grants are live.

    Standing authority means independently established authority for this
    exact act and occasion, not a default inferred from earlier conduct.
    An outstanding checked objection defeats the clearance even when
    another checked receipt says no objection.
    """
    if (not isinstance(scope, Scope) or
            any(not isinstance(v, str) or not v.strip() for v in (grantor, reviewer))
            or grantor == reviewer or type(standing_authority) is not bool):
        raise ValueError("two distinct offices and a checked standing-authority flag required")
    records = tuple(receipts)
    if any(not isinstance(r, Receipt) for r in records):
        raise ValueError("invalid receipt")
    matching = {(r.office, r.kind) for r in records if r.checked and r.scope == scope}
    return ((standing_authority or (grantor, Kind.GRANT) in matching)
            and (reviewer, Kind.NO_OBJECTION) in matching
            and (reviewer, Kind.OBJECTION) not in matching)
