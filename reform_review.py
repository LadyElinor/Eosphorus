"""Advisory ordinary-reform, bounded-wait and separate preservation screens.

Inputs are supplied findings, not authenticated evidence, permission or proof
of service delivery. None means unresolved. No screen executes an operation.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Review:
    now: int
    next_review: int
    review_duration: int
    last_start: int
    act_authority: bool | None
    assumptions_checked: bool | None
    transition_continuity: bool | None
    wait_basis: bool | None
    interim_continuity: bool | None
    preservation_warrant: bool | None
    preservation_feasible: bool | None

    def __post_init__(self):
        for name in ("now", "next_review", "review_duration", "last_start"):
            value = getattr(self, name)
            if type(value) is not int or value < 0:
                raise ValueError(f"{name} must be a nonnegative integer")
        for name in ("act_authority", "assumptions_checked", "transition_continuity",
                     "wait_basis", "interim_continuity", "preservation_warrant",
                     "preservation_feasible"):
            value = getattr(self, name)
            if value is not None and type(value) is not bool:
                raise ValueError(f"{name} must be true, false or None")


def screen(r: Review) -> dict[str, bool]:
    return {
        "ordinary_act": (
            r.act_authority is True and r.assumptions_checked is True
            and r.transition_continuity is True and r.now <= r.last_start
        ),
        "bounded_wait": (
            r.wait_basis is True and r.interim_continuity is True
            and r.now < r.next_review and r.review_duration > 0
            and r.next_review + r.review_duration <= r.last_start
        ),
        "temporary_preservation": (
            r.preservation_warrant is True and r.preservation_feasible is True
        ),
    }


def continuous(floor: int, a: int, b: int) -> bool:
    """Two consecutive windows; late delivery cannot fill an earlier floor."""
    if any(type(value) is not int or value < 0 for value in (floor, a, b)):
        raise ValueError("floor and service amounts must be nonnegative integers")
    return a >= floor and b >= floor
