"""Teaching examples. No automatic redirection of legal citations."""
from dataclasses import dataclass, replace
from enum import Enum, auto
from authority_history import GrantInterval, resolve_at


class Survival(Enum):
    PRESERVED = auto()
    UNRESOLVED = auto()
    DISCHARGED = auto()


@dataclass(frozen=True)
class Matter:
    original: str
    locator: str
    due: int
    survival: Survival
    scope: str  # independent, specific actor/act/matter commission

    def relabel(self, candidate: str) -> "Matter":
        return replace(self, locator=candidate)

    def follow_up(self) -> bool:
        return self.survival is not Survival.DISCHARGED

    def ready(self, grants: tuple[GrantInterval, ...], tick: int) -> bool:
        if self.survival is not Survival.PRESERVED or tick > self.due:
            return False
        try:
            return resolve_at(grants, self.scope, tick) is not None
        except ValueError:  # multiple competing records
            return False


@dataclass(frozen=True)
class RangeReview:
    printed: str
    candidate: str
    missing: tuple[int, ...]
    repeated: tuple[int, ...]


def inspect_range(printed: str, candidate: str, first: int, last: int,
                  labels: tuple[int, ...]) -> RangeReview:
    """Compare direct numeric children from one supplied version. No adoption."""
    if first < 1 or last < first:
        raise ValueError("empty or reversed range")
    wanted = range(first, last + 1)
    return RangeReview(printed, candidate,
                       tuple(i for i in wanted if i not in labels),
                       tuple(i for i in wanted if labels.count(i) > 1))


class Route(Enum):
    ORDINARY = auto()
    REQUIRED = auto()
    OTHER = auto()


def closure(route: Route, present: int, yes: int, *, quorum: bool,
            noticed_open: bool, permitted_purpose: bool) -> bool | None:
    """Utah 52-4-204(1)(a)(iii)(A,B) only. None requires review."""
    if type(present) is not int or type(yes) is not int or not 0 <= yes <= present or not present:
        return None
    if route is Route.ORDINARY:
        votes = 3 * yes >= 2 * present
    elif route is Route.REQUIRED:
        votes = 2 * yes > present
    else:
        return None
    facts = (quorum, noticed_open, permitted_purpose)
    if any(type(f) is not bool for f in facts):
        return None
    return all(facts) and votes


def deadline(start: int, days: int, blocked: dict[int, bool]) -> int | None:
    """Calendar supplied by reviewer. Stop at the first unknown day."""
    if days <= 0:
        return None
    day = start + days
    while blocked.get(day) is True:
        day += 1
    return day if blocked.get(day) is False else None
