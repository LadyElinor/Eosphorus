"""Check supplied phase-specific digest maps without overwriting a commitment.

The names here identify immutable artifacts, not mutable file locations.
Digest values are observations supplied by the caller; this does not hash,
authenticate or timestamp the actual records.
"""
from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class PhaseAssessment:
    declared: frozenset[str]
    conflicts: frozenset[str]
    missing: frozenset[str]
    mismatches: frozenset[str]

    @property
    def complete_match(self) -> bool:
        return bool(self.declared) and not (
            self.conflicts or self.missing or self.mismatches
        )


def assess(before: Mapping[str, str], after: Mapping[str, str],
           observed: Mapping[str, str]) -> PhaseAssessment:
    """Both declarations bind if they concern the same immutable identity."""
    for manifest in (before, after, observed):
        if any(not key.strip() or not digest.strip()
               for key, digest in manifest.items()):
            raise ValueError("blank identity or digest")
    names = frozenset(before.keys() | after.keys())
    conflicts = frozenset(k for k in before.keys() & after.keys()
                          if before[k] != after[k])
    missing = names - observed.keys()
    mismatches = frozenset(k for phase in (before, after)
                           for k, digest in phase.items()
                           if k in observed and observed[k] != digest)
    return PhaseAssessment(names, conflicts, frozenset(missing), mismatches)
