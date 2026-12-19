"""Classify overlap of two uninterrupted, inclusive integer periods.

Bounds are supplied constraints on effective endpoints, not filing dates.
Unknown bounds, fragmented service, or correlations need a different model.
"""
from dataclasses import dataclass
from enum import Enum


@dataclass(frozen=True)
class PeriodBounds:
    start_low: int
    start_high: int
    end_low: int
    end_high: int

    def __post_init__(self) -> None:
        if any(type(x) is not int or x < 0 for x in (
            self.start_low, self.start_high, self.end_low, self.end_high
        )):
            raise ValueError("endpoints must be nonnegative integer ticks")
        if not (self.start_low <= self.start_high
                and self.end_low <= self.end_high
                and self.start_low <= self.end_high):
            raise ValueError("no valid period")

    @property
    def earliest_end(self) -> int:
        return max(self.start_low, self.end_low)

    @property
    def latest_start(self) -> int:
        return min(self.start_high, self.end_high)


class Overlap(Enum):
    IMPOSSIBLE = "impossible"
    POSSIBLE_ONLY = "possible but not guaranteed"
    GUARANTEED = "guaranteed"


def classify(a: PeriodBounds, b: PeriodBounds) -> Overlap:
    """Exactly classify all independent nonempty endpoint assignments."""
    if a.end_high < b.start_low or b.end_high < a.start_low:
        return Overlap.IMPOSSIBLE
    if (a.earliest_end < b.latest_start
            or b.earliest_end < a.latest_start):
        return Overlap.POSSIBLE_ONLY
    return Overlap.GUARANTEED
