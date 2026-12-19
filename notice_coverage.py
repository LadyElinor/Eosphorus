"""Coverage of specified notice duties by checked delivery records.

A true result establishes coverage in this record, not comprehension,
action, actual authority, or the completeness of the duty list.
"""
from dataclasses import dataclass


def _nat(n):
    if type(n) is not int or n < 0:
        raise ValueError("expected a nonnegative exact integer")


@dataclass(frozen=True)
class Requirement:
    packet: int
    recipients: tuple[int, ...]
    opened: int
    deadline: int

    def __post_init__(self):
        for n in (self.packet, self.opened, self.deadline, *self.recipients):
            _nat(n)
        if type(self.recipients) is not tuple or not self.recipients:
            raise ValueError("specify at least one accepted recipient")
        if self.deadline < self.opened:
            raise ValueError("inverted decision window")


@dataclass(frozen=True)
class Receipt:
    packet: int
    recipient: int
    arrived: int
    verified: bool

    def __post_init__(self):
        for n in (self.packet, self.recipient, self.arrived):
            _nat(n)
        if type(self.verified) is not bool:
            raise ValueError("verification flag must be Boolean")


def matches(q: Requirement, r: Receipt) -> bool:
    return (r.verified and q.packet == r.packet and r.recipient in q.recipients
            and q.opened <= r.arrived <= q.deadline)


def strictly_prior(q: Requirement, r: Receipt, decision: int) -> bool:
    """Require a distinct earlier recorded tick; not proof of usable time."""
    _nat(decision)
    return matches(q, r) and r.arrived < decision


def uncovered(requirements, receipts):
    """Return unestablished duties, not findings of non-delivery."""
    mail = tuple(receipts)
    return tuple(q for q in requirements if not any(matches(q, r) for r in mail))


def office_summary(receipts):
    """The deliberately lossy projection used in the counterexample."""
    return tuple((r.packet, r.arrived, r.verified) for r in receipts)
