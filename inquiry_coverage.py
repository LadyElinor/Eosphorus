"""Account for an inquiry over a supplied finite, annotated packet.

The receipt does not classify passages or authenticate the declared packet.
A located counterexample is a lead, not automatically a true proposition.
"""
from dataclasses import dataclass
from enum import Enum
from typing import Iterable, Mapping


class Finding(Enum):
    COUNTEREXAMPLE = "counterexample lead"
    NO_DESIGNATED_COUNTEREXAMPLE = "none in reviewed packet"
    OPEN = "open"


@dataclass(frozen=True)
class Receipt:
    visits: int
    challenge_returns: int
    reviewed: frozenset[str]
    unreviewed: frozenset[str]
    unknown: frozenset[str]
    counterexamples: frozenset[str]

    @property
    def finding(self) -> Finding:
        if self.counterexamples:
            return Finding.COUNTEREXAMPLE
        if self.unreviewed or self.unknown:
            return Finding.OPEN
        return Finding.NO_DESIGNATED_COUNTEREXAMPLE


def account(packet: Mapping[str, bool | None],
            returns: Iterable[tuple[str, str]]) -> Receipt:
    """True = designated contrary lead, False = not, None = unresolved.

    Each return is (assignment role, passage identifier). Neither role nor
    repeated return upgrades the supplied annotation.
    """
    if any(v is not None and type(v) is not bool for v in packet.values()):
        raise ValueError("invalid annotation")
    trace = tuple(returns)
    seen = frozenset(p for _, p in trace)
    if not seen <= packet.keys():
        raise ValueError("return outside declared packet")
    return Receipt(len(trace), sum(role == "challenge" for role, _ in trace),
                   seen, frozenset(packet.keys() - seen),
                   frozenset(p for p in seen if packet[p] is None),
                   frozenset(p for p in seen if packet[p] is True))
