"""A finite experiment about a public hearing. Python 3.11+, standard library.

All persons, records, costs and rules in this module are invented. The functions
return descriptions of possibilities. They cannot authorize or perform an act.
"""

from dataclasses import dataclass
from enum import Enum
from itertools import combinations
from typing import Callable


def named(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


@dataclass(frozen=True)
class Claim:
    subject: str
    verb: str
    object: str
    occasion: str

    def __post_init__(self):
        if not all(map(named, (self.subject, self.verb, self.object, self.occasion))):
            raise ValueError("A claim needs a subject, verb, object and occasion.")


@dataclass(frozen=True)
class Report:
    key: str
    origin: str
    claim: Claim
    supports: bool


class Status(Enum):
    UNKNOWN = "unknown"
    SUPPORT = "supported"
    OPPOSE = "opposed"
    CONFLICT = "disputed"


@dataclass(frozen=True)
class Finding:
    support: frozenset[str]
    opposition: frozenset[str]

    @property
    def status(self) -> Status:
        if self.support and self.opposition:
            return Status.CONFLICT
        if self.support:
            return Status.SUPPORT
        return Status.OPPOSE if self.opposition else Status.UNKNOWN


def assess(claim: Claim, reports: tuple[Report, ...],
           withdrawn: frozenset[str] = frozenset()) -> Finding:
    """Count supplied origins once per side. Withdrawal includes all derivatives."""
    if not isinstance(claim, Claim):
        raise ValueError("Expected a scoped claim.")
    seen = set()
    yes, no = set(), set()
    for r in reports:
        if (not isinstance(r, Report) or not isinstance(r.claim, Claim)
                or not named(r.key) or not named(r.origin) or r.key in seen
                or type(r.supports) is not bool):
            raise ValueError("Each report needs a unique ID, an origin and a polarity.")
        seen.add(r.key)
        if r.claim == claim and r.origin not in withdrawn:
            (yes if r.supports else no).add(r.origin)
    if withdrawn - {r.origin for r in reports}:
        raise ValueError("Unknown origin in withdrawal.")
    return Finding(frozenset(yes), frozenset(no))


@dataclass(frozen=True)
class History:
    name: str
    replies: frozenset[str]


def options(histories: tuple[History, ...], acts: tuple[str, ...],
            works: Callable[[str, str, str], bool]) -> dict[str, tuple[str, ...]]:
    """Return every common act on each reachable reply, including empty results.

    The acts are offers to evaluate. The person remains free to decline them.
    """
    names = {h.name for h in histories}
    if not histories or len(names) != len(histories) or not all(map(named, names)):
        raise ValueError("Supply distinct, named histories.")
    if any(not isinstance(h.replies, (set, frozenset)) or not h.replies
           or not all(map(named, h.replies)) for h in histories):
        raise ValueError("Every history needs at least one possible response.")
    if not acts or len(set(acts)) != len(acts) or not all(map(named, acts)):
        raise ValueError("Supply distinct actions to evaluate.")
    result = {}
    for q in sorted(set().union(*(h.replies for h in histories))):
        compatible = [h.name for h in histories if q in h.replies]
        allowed = []
        for a in acts:
            checks = [works(h, q, a) for h in compatible]
            if any(type(check) is not bool for check in checks):
                raise ValueError("Every feasibility cell must be explicitly true or false.")
            if all(checks):
                allowed.append(a)
        result[q] = tuple(allowed)
    return result


def minimum_message_menu(acts: tuple[str, ...],
                         rows: tuple[tuple[bool, ...], ...]) -> tuple[str, ...] | None:
    """Find a smallest cover of a finite, explicitly supplied feasibility table.

    One row per possible history; one column per distinct act. The idealized
    sender knows a workable act and can reliably select it before the deadline.
    None means no cover exists. The search is exponential in the menu size;
    this teaching exercise is not a production optimizer or privacy metric.
    """
    if not acts or not all(map(named, acts)) or len(set(acts)) != len(acts):
        raise ValueError("Supply distinct named acts.")
    if not rows or any(len(row) != len(acts) or any(type(x) is not bool for x in row)
                       for row in rows):
        raise ValueError("Supply a nonempty, complete Boolean feasibility table.")
    if any(not any(row) for row in rows):
        return None
    for size in range(1, len(acts) + 1):
        for indices in combinations(range(len(acts)), size):
            if all(any(row[i] for i in indices) for row in rows):
                return tuple(acts[i] for i in indices)
    return None


# These are public descriptions of fictional office resources.
BACKUP = Claim("second clerk", "available for", "late hearing", "Thursday")
EARLY = "early only"
LATE = "late only"
BOTH = "offer either"
QUIET = "no reply"
OFFERS = {EARLY: {"early"}, LATE: {"late"}, BOTH: {"early", "late"}}
RECORDS = (
    Report("roster", "staff schedule", BACKUP, True),
    Report("circular", "staff schedule", BACKUP, True),
    Report("correction", "clerk's call", BACKUP, False),
)


def hearing(*, ask: bool, silence: bool, reports: tuple[Report, ...],
            budget: int = 2, decision_at: int = 9, authority_until: int = 10,
            add_absent: bool = False) -> dict[str, tuple[str, ...]]:
    """Compute offers under a proposed rule. Time is in whole hours, inclusive.

    For this exercise the first clerk can staff either slot. Holding both
    requires a second clerk with unopposed support in the records provided.
    """
    if any(type(flag) is not bool for flag in (ask, silence, add_absent)):
        raise ValueError("Expected Boolean scenario switches.")
    for value in (budget, decision_at, authority_until):
        if type(value) is not int or value < 0:
            raise ValueError("Expected nonnegative integer resources and times.")
    available = assess(BACKUP, reports).status is Status.SUPPORT
    histories = []
    slots_to_check = ("early", "late", "neither") if add_absent else ("early", "late")
    for slot in slots_to_check:
        responses = {slot} if ask else set()
        if silence or not ask:
            responses.add(QUIET)
        histories.append(History(slot, frozenset(responses)))

    def works(h: str, q: str, offer: str) -> bool:
        # A reply can narrow the set of histories. It cannot supply staff.
        slots = OFFERS[offer]
        return (decision_at <= min(10, authority_until)
                and h in slots and len(slots) <= budget
                and (offer != BOTH or available))

    return options(tuple(histories), tuple(OFFERS), works)


def main() -> None:
    import argparse
    import json
    from decision_review import read_review

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review", metavar="PACKET", help="review evidence and exit")
    args = parser.parse_args()
    if args.review is not None:
        try:
            print(json.dumps(read_review(args.review), indent=2, sort_keys=True))
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
        return
    print("The last useful hour | a fictional hearing")
    for title, records in (("Roster and copy", RECORDS[:2]), ("With correction", RECORDS)):
        f = assess(BACKUP, records)
        print(f"{title}: {f.status.value}, {len(f.support)} source for, "
              f"{len(f.opposition)} against")
    cases = [
        ("Ask and assume an answer", dict(ask=True, silence=False, budget=1)),
        ("Allow silence", dict(ask=True, silence=True, budget=1)),
        ("Reserve both times without asking", dict(ask=False, silence=True)),
        ("Receive the conflicting account", dict(ask=False, silence=True, reports=RECORDS)),
        ("Wait past the booking cutoff", dict(ask=False, silence=True, decision_at=11)),
        ("Include a person who can use neither", dict(ask=False, silence=True, add_absent=True)),
    ]
    for title, changes in cases:
        table = hearing(**({"reports": RECORDS[:2]} | changes))
        print(f"\n{title}")
        for reply, acts in table.items():
            print(f"  {reply} -> {', '.join(acts) or 'no common offer'}")
    print("\nAn empty result leaves the request open. No attendance is inferred.")


if __name__ == "__main__":
    main()
