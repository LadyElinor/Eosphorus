"""Bounds on individual performance of one documented collective action.

Input identities, event binding, checked affirmative/negative observations,
and the member-performance requirement are premises, not verified here.
"""
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Attribution:
    certain: frozenset[str]
    possible: frozenset[str]  # inclusive of certain
    excluded: frozenset[str]


def _keys(values: Iterable[str]) -> frozenset[str]:
    if isinstance(values, str):
        raise TypeError("supply an iterable of actor keys, not one string")
    values = tuple(values)
    if any(not isinstance(k, str) or not k.strip() for k in values):
        raise ValueError("actor keys must be nonblank strings")
    if len(set(values)) != len(values):
        raise ValueError("actor keys must be unique")
    return frozenset(values)


def assess(roster: Iterable[str], confirmed: Iterable[str] = (),
           excluded: Iterable[str] = (), *,
           member_performance_required: bool = False) -> Attribution:
    """All supplied observations concern the same exact act and occasion.

    A collective act is established separately. If an independently
    established premise says at least one listed member personally
    performed it, and all but one have been excluded, the last member is
    necessary. Otherwise membership never supplies individual performance.
    No inference about personal culpability, assent or delegated duty.
    Contradictory inputs are rejected, not resolved by counting votes.
    """
    if type(member_performance_required) is not bool:
        raise TypeError("member_performance_required must be a boolean")
    r, yes, no = _keys(roster), _keys(confirmed), _keys(excluded)
    if not (yes | no) <= r:
        raise ValueError("checked actor outside the stipulated roster")
    if yes & no:
        raise ValueError("conflicting performance observations")
    possible = r - no
    if member_performance_required:
        if not possible:
            raise ValueError("member-performance premise conflicts with exclusions")
        if len(possible) == 1:
            yes = possible
    return Attribution(yes, possible, no)
