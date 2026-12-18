"""Keep a failed gate, instability, and a numerical guard as separate facts.

The model accepts classifications supplied by a caller.  It does not decide
whether a solver is stable, a gate is scientifically appropriate, or a guard
invalidates a result.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class ProbeOutcome:
    stable: bool
    required_gates: tuple[bool, ...]
    guard_hit: bool = False

    def __post_init__(self) -> None:
        if not self.required_gates:
            raise ValueError("at least one required gate must be supplied")

    @property
    def failed_gate(self) -> bool:
        return not all(self.required_gates)


@dataclass(frozen=True)
class FailureTally:
    total: int
    failed_gate: int
    unstable: int
    guard_hits: int

    def __post_init__(self) -> None:
        counts = (self.total, self.failed_gate, self.unstable, self.guard_hits)
        if any(count < 0 for count in counts):
            raise ValueError("failure counts must be nonnegative")
        if any(count > self.total for count in counts[1:]):
            raise ValueError("a category count cannot exceed the population")

    def rates(self) -> dict[str, float]:
        if self.total == 0:
            return {"failed_gate": 0.0, "unstable": 0.0, "guard_hits": 0.0}
        return {
            "failed_gate": self.failed_gate / self.total,
            "unstable": self.unstable / self.total,
            "guard_hits": self.guard_hits / self.total,
        }


def summarize(outcomes: Iterable[ProbeOutcome]) -> FailureTally:
    rows = tuple(outcomes)
    return FailureTally(
        total=len(rows),
        failed_gate=sum(row.failed_gate for row in rows),
        unstable=sum(not row.stable for row in rows),
        guard_hits=sum(row.guard_hit for row in rows),
    )


# Recalculated from the pinned PHYS-002 GRQM table.  The constants are an
# example receipt, not a validator for the source classifications.
GRQM_SHOULDER_TALLY = FailureTally(
    total=1500,
    failed_gate=1250,
    unstable=439,
    guard_hits=996,
)


if __name__ == "__main__":
    print(GRQM_SHOULDER_TALLY.rates())
