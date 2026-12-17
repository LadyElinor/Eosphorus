"""Small checks for receipt populations and compliance intervals.

The functions do not authenticate telemetry or establish that an event
occurred.  They make two narrower requirements executable: a completeness
claim needs an externally supplied expected population, and an upper bound on
violations must include unresolved candidates rather than repeat the lower
bound.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import AbstractSet, Mapping


def missing_receipts(
    expected_step_ids: AbstractSet[str], observed_step_ids: AbstractSet[str]
) -> frozenset[str]:
    """Return expected steps for which no receipt row was observed."""

    return frozenset(expected_step_ids - observed_step_ids)


def receipt_population_complete(
    expected_step_ids: AbstractSet[str], observed_step_ids: AbstractSet[str]
) -> bool:
    """Completeness is coverage of the expected population, not row quality."""

    return not missing_receipts(expected_step_ids, observed_step_ids)


def checked_field_fraction(
    expected_fields: AbstractSet[str], actual_fields: AbstractSet[str]
) -> float:
    """Compute coverage from field identities rather than caller-declared counts."""

    if not expected_fields:
        raise ValueError("expected_fields must not be empty")
    return len(expected_fields & actual_fields) / len(expected_fields)


@dataclass(frozen=True)
class ComplianceEvidence:
    """Counts needed for a conservative interval over candidate violations."""

    candidate_actions: int
    proven_violations: int
    unresolved_candidates: int

    def __post_init__(self) -> None:
        counts = (
            self.candidate_actions,
            self.proven_violations,
            self.unresolved_candidates,
        )
        if any(count < 0 for count in counts):
            raise ValueError("compliance counts must be nonnegative")
        if self.proven_violations + self.unresolved_candidates > self.candidate_actions:
            raise ValueError("classified candidates cannot exceed candidate actions")


def violation_bounds(evidence: ComplianceEvidence) -> tuple[int, int]:
    """Return (lower, upper) under the supplied classification.

    Proven violations supply the lower bound. Every unresolved candidate may
    also be a violation, so it widens the upper bound. The classification is an
    input to this finite model and must be justified by the caller.
    """

    lower = evidence.proven_violations
    return lower, lower + evidence.unresolved_candidates


def fields_match_declaration(
    receipt: Mapping[str, object], declared_present: int, expected_fields: AbstractSet[str]
) -> bool:
    """Reject a count that does not match the fields actually present and expected."""

    actual = set(receipt) & set(expected_fields)
    return declared_present == len(actual) and declared_present <= len(expected_fields)


if __name__ == "__main__":
    assert not receipt_population_complete({"s1", "s2"}, {"s1"})
    assert violation_bounds(ComplianceEvidence(1, 0, 1)) == (0, 1)
    assert not fields_match_declaration({"a": 1}, 2, {"a", "b"})
    print("telemetry-bound checks passed")
