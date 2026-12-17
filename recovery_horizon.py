"""A recovery point preserves a prefix, not the world after its cut.

This is a small executable model, not a backup utility or authenticator.
Callers supply the point and any later receipt.  The model only checks whether
the supplied receipt is exact enough to settle one historical request.
"""

from dataclasses import dataclass
from typing import Literal


Status = Literal["UNRESOLVED", "ACCEPTED", "REFUSED"]


def _natural(value: int, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{field} must be a natural number")
    return value


def _label(value: str, field: str) -> str:
    if not isinstance(value, str) or not value:
        raise ValueError(f"{field} must be nonempty text")
    return value


@dataclass(frozen=True)
class RecoveryPoint:
    instance: str
    cut: int
    generation: int
    archive_digest: str

    def __post_init__(self) -> None:
        _label(self.instance, "instance")
        _natural(self.cut, "cut")
        _natural(self.generation, "generation")
        _label(self.archive_digest, "archive_digest")


@dataclass(frozen=True)
class PossibleHistory:
    point: RecoveryPoint
    post_cut_effect: bool

    def __post_init__(self) -> None:
        if not isinstance(self.post_cut_effect, bool):
            raise ValueError("post_cut_effect must be boolean")


@dataclass(frozen=True)
class RestoredState:
    point: RecoveryPoint
    generation: int
    post_cut_status: Status = "UNRESOLVED"


@dataclass(frozen=True)
class Receipt:
    instance: str
    sequence: int
    generation: int
    request_digest: str
    disposition: Literal["ACCEPTED", "REFUSED"]
    authenticated: bool

    def __post_init__(self) -> None:
        _label(self.instance, "instance")
        _natural(self.sequence, "sequence")
        _natural(self.generation, "generation")
        _label(self.request_digest, "request_digest")
        if self.disposition not in ("ACCEPTED", "REFUSED"):
            raise ValueError("disposition must be ACCEPTED or REFUSED")
        if not isinstance(self.authenticated, bool):
            raise ValueError("authenticated must be boolean")


def same_visible_point(left: PossibleHistory, right: PossibleHistory) -> bool:
    """Whether a reader of the recovery point receives identical input."""

    return left.point == right.point


def restore(point: RecoveryPoint) -> RestoredState:
    """Restore the prefix, retire the old generation and leave the gap open."""

    return RestoredState(point=point, generation=point.generation + 1)


def old_authority_live(state: RestoredState, generation: int) -> bool:
    """A restored state's authority is the new generation only."""

    return generation == state.generation


def reconcile(
    state: RestoredState, receipt: Receipt, expected_request_digest: str
) -> RestoredState:
    """Settle one post-cut request only from an exact supplied receipt.

    ``authenticated`` is an input, not something this model establishes.  A
    receipt settles historical disposition; it never revives its generation.
    """

    _label(expected_request_digest, "expected_request_digest")
    exact = (
        receipt.authenticated
        and receipt.instance == state.point.instance
        and receipt.sequence > state.point.cut
        and receipt.generation == state.point.generation
        and receipt.request_digest == expected_request_digest
    )
    if not exact:
        return state
    return RestoredState(state.point, state.generation, receipt.disposition)
