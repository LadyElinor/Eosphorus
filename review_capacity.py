"""Small, exact capacity exercise, not a staffing or productivity standard."""
from dataclasses import dataclass


@dataclass(frozen=True)
class ReviewWindow:
    capacities: tuple[int, int]
    demands: tuple[int, int]
    eligible: tuple[tuple[bool, bool], tuple[bool, bool]]


@dataclass(frozen=True)
class Assessment:
    individually_feasible: tuple[bool, bool]
    joint_feasible: bool


def assess(window: ReviewWindow) -> Assessment:
    """Exact two-duty feasibility for divisible integer units in one window.

    Eligibility rows refer to distinct workers. Their budgets cannot be
    reused across duties. Unknown capacities or qualifications are not
    modeled: supply independently verified inputs or withhold judgment.
    """
    c, d, e = window.capacities, window.demands, window.eligible
    if len(c) != 2 or len(d) != 2 or len(e) != 2 or any(len(r) != 2 for r in e):
        raise ValueError("requires two workers and two duties")
    if any(type(x) is not int or x < 0 for x in (*c, *d)):
        raise ValueError("capacity and demand must be nonnegative integers")
    if any(type(x) is not bool for row in e for x in row):
        raise ValueError("eligibility must be established")
    individual = tuple(d[j] <= sum(c[i] for i in range(2) if e[i][j])
                       for j in range(2))
    union = sum(c[i] for i in range(2) if any(e[i]))
    return Assessment(individual, all(individual) and sum(d) <= union)
