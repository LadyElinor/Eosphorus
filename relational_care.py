"""Finite, invented controls for distinguishing gifts, duties and association.

No inferred consent, affection, legitimacy, historical or real-person data.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Provision:
    """Matched units, one person, one period; supplied entitlement and capacity."""
    owed: int
    funded: int
    paid_delivered: int
    gift_received: int

    def __post_init__(self):
        if min(self.owed, self.funded, self.paid_delivered, self.gift_received) < 0:
            raise ValueError("units must be nonnegative")
        if self.paid_delivered > self.funded:
            raise ValueError("paid delivery exceeds available funded units")

    @property
    def observed_total(self) -> int:
        return self.paid_delivered + self.gift_received

    @property
    def independent_floor(self) -> bool:
        # Gift can be zero in the next matching period.
        return self.funded >= self.owed

    def next_shortfall(self, renewed_gift: int) -> int:
        if renewed_gift < 0:
            raise ValueError("gift must be nonnegative")
        return max(0, self.owed - self.funded - renewed_gift)

@dataclass(frozen=True)
class Undertaking:
    giver: str
    beneficiary: str
    act: str
    revision: int
    reliance_by: frozenset[str]
    live: bool

    def permits_reliance(self, *, giver: str, beneficiary: str,
                         act: str, revision: int, relying: str) -> bool:
        """Supplied, checked offer terms, not a license to compel an act."""
        return (self.live and (giver, beneficiary, act, revision) ==
                (self.giver, self.beneficiary, self.act, self.revision)
                and relying in self.reliance_by)

@dataclass(frozen=True)
class Participant:
    accepts: bool
    safe_decline: bool
    present: bool

@dataclass(frozen=True)
class Invitation:
    """Two distinct participants, one common occasion; no diagnosis of love."""
    accessible: bool
    first: Participant
    second: Participant

    @property
    def participation_count(self) -> int:
        return int(self.first.present) + int(self.second.present)

    @property
    def joint_opportunity(self) -> bool:
        return (self.accessible and self.first.accepts and self.second.accepts
                and self.first.safe_decline and self.second.safe_decline)

@dataclass(frozen=True)
class RoleAccess:
    """Supplied grounds and route for one person and one opportunity.

    No inference of belonging, consent, legitimacy or actual attendance.
    """
    independent_ground: bool
    role_ground: bool
    reachable: bool

    def admitted(self, active: bool) -> bool:
        return self.independent_ground or (self.role_ground and active)

    def reachable_opportunity(self, active: bool) -> bool:
        return self.admitted(active) and self.reachable


def examples():
    protected = Provision(2, 2, 1, 1)
    dependent = Provision(2, 1, 1, 1)
    yes = Participant(True, True, True)
    constrained = Participant(True, False, True)
    return (protected, dependent, Invitation(True, yes, yes),
            Invitation(True, yes, constrained))

if __name__ == "__main__":
    a, b, c, d = examples()
    print("same delivered total:", a.observed_total, b.observed_total)
    print("independent floors:", a.independent_floor, b.independent_floor)
    print("shortfalls after gift not renewed:", a.next_shortfall(0), b.next_shortfall(0))
    print("same attendance:", c.participation_count, d.participation_count)
    print("joint opportunity under stated safeguards:", c.joint_opportunity, d.joint_opportunity)
