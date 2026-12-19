"""Finite-population screening bounds, not a sampling estimator.

The caller supplies two exhaustive, disjoint strata (flagged and not flagged)
for one target, population, screen and reference period. Verified labels must
be correct, mutually exclusive and bound to distinct units in those strata.
Uninspected units remain unresolved. No missing-at-random assumption is made.
"""
from dataclasses import dataclass

Bounds = tuple[int, int]


@dataclass(frozen=True)
class Stratum:
    total: int
    confirmed_target: int
    confirmed_other: int

    def __post_init__(self):
        counts = (self.total, self.confirmed_target, self.confirmed_other)
        if any(type(x) is not int or x < 0 for x in counts):
            raise ValueError("counts must be nonnegative integers")
        if self.confirmed_target + self.confirmed_other > self.total:
            raise ValueError("confirmed units exceed stratum population")

    @property
    def unknown(self) -> int:
        return self.total - self.confirmed_target - self.confirmed_other

    @property
    def target_bounds(self) -> Bounds:
        return self.confirmed_target, self.total - self.confirmed_other

    @property
    def other_bounds(self) -> Bounds:
        return self.confirmed_other, self.total - self.confirmed_target


@dataclass(frozen=True)
class ScreeningBounds:
    true_positive: Bounds
    false_positive: Bounds
    false_negative: Bounds
    true_negative: Bounds
    total_target: Bounds


def screening_bounds(flagged: Stratum, unflagged: Stratum) -> ScreeningBounds:
    """Sharp marginal bounds when each unresolved unit can have either label.

    These are marginal intervals, not a claim that all their combinations
    are attainable. Within each stratum positives and negatives sum to total.
    """
    if not isinstance(flagged, Stratum) or not isinstance(unflagged, Stratum):
        raise ValueError("both strata must be supplied explicitly")
    tp = flagged.target_bounds
    fn = unflagged.target_bounds
    return ScreeningBounds(tp, flagged.other_bounds, fn, unflagged.other_bounds,
                           (tp[0] + fn[0], tp[1] + fn[1]))
