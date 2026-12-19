"""Sharp bounds on additive, nonnegative, commensurable marginal totals.

Matching declared scope is a necessary gate here, not authentication.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Scope:
    unit: str
    population: str
    window: str
    stage: str

    def __post_init__(self):
        if any(type(s) is not str or not s.strip()
               for s in (self.unit, self.population, self.window, self.stage)):
            raise ValueError("all scope fields must be explicit")


@dataclass(frozen=True)
class Total:
    amount: int
    scope: Scope

    def __post_init__(self):
        if type(self.amount) is not int or self.amount < 0:
            raise ValueError("amount must be an exact nonnegative integer")
        if not isinstance(self.scope, Scope):
            raise ValueError("scope required")


def union_bounds(a: Total, b: Total, *, capacity: int | None = None) -> tuple[int, int]:
    """Inclusive feasible endpoints for an otherwise unrestricted overlap."""
    if a.scope != b.scope:
        raise ValueError("incompatible measurement scopes")
    lower, upper = max(a.amount, b.amount), a.amount + b.amount
    if capacity is not None:
        if type(capacity) is not int or capacity < lower:
            raise ValueError("capacity contradicts marginals")
        upper = min(upper, capacity)
    return lower, upper


def partition(a: Total, b: Total, combined: int, *, capacity: int | None = None) -> tuple[int, int, int]:
    """A-only, B-only, both; a possible world, not an inferred history."""
    lower, upper = union_bounds(a, b, capacity=capacity)
    if type(combined) is not int or not lower <= combined <= upper:
        raise ValueError("combined amount outside feasible interval")
    return combined - b.amount, combined - a.amount, a.amount + b.amount - combined
