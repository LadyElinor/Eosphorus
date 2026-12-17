"""A small executable model for status claims and their binding scope.

The model authenticates nothing. It records the minimum logical distinction:
matching words do not warrant a claim unless the observed value crossed the
receipt boundary and every decision-relevant coordinate matches.
"""

from dataclasses import dataclass
from enum import Enum


class Status(str, Enum):
    DONE = "done"
    SIGNED = "signed"
    VALIDATED = "validated"
    INTEGRATED = "integrated"
    DELIVERED = "delivered"


@dataclass(frozen=True)
class Binding:
    artifact: str
    revision: str
    actor: str
    authority: str
    dependency_state: str
    workload: str


@dataclass(frozen=True)
class Claim:
    status: Status
    binding: Binding


@dataclass(frozen=True)
class Receipt:
    observed: Claim
    exported: bool

    def warrants(self, claim: Claim) -> bool:
        return self.exported and self.observed == claim


@dataclass(frozen=True)
class Lifecycle:
    done: bool = False
    signed: bool = False
    validated: bool = False
    integrated: bool = False
    delivered: bool = False


def same_label(left: Claim, right: Claim) -> bool:
    """Compare the status word only; this is intentionally not warrant."""

    return left.status == right.status


def signature_confers_authority(*, signed: bool, authorized: bool) -> bool:
    """Return the conjunction; neither input is inferred from the other."""

    return signed and authorized


if __name__ == "__main__":
    binding = Binding("report", "r1", "verifier", "review", "deps-a", "cold")
    claim = Claim(Status.VALIDATED, binding)
    assert Receipt(claim, exported=True).warrants(claim)
    assert not Receipt(claim, exported=False).warrants(claim)
    print("attested-state checks passed")

