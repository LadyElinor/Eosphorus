"""Sharp possibility bounds for one withdrawal from a completely specified pool.

Categories are exact, disjoint and exhaustive integer balances immediately
before a single withdrawal. No legal tracing convention, purpose, knowledge,
provenance authentication or finding of liability is inferred.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class OriginBounds:
    lower: int
    upper: int

    def permits(self, traced_contribution: int) -> bool:
        """Whether the proposed allocation is arithmetically possible."""
        return (type(traced_contribution) is int
                and self.lower <= traced_contribution <= self.upper)


def origin_bounds(traced: int, other: int, withdrawal: int) -> OriginBounds:
    """Return inclusive endpoints; reject ill-formed and overdrawn pools."""
    if not all(type(x) is int and x >= 0 for x in (traced, other, withdrawal)):
        raise ValueError("expected nonnegative integer balances and withdrawal")
    if withdrawal > traced + other:
        raise ValueError("withdrawal exceeds the supplied complete pool")
    return OriginBounds(max(0, withdrawal - other), min(withdrawal, traced))
