"""Check a supplied sequence of scoped, recorded transfers.

This exercise compares exact externally resolved identifiers. It does not
discover transfers, resolve identity, authenticate receipts, determine legal
jurisdiction, or establish causation. Each leg's check must be warranted
from its own evidence and the stated question.
"""
from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Leg:
    source: str
    destination: str
    case: str
    issue: str
    input_state: str
    output_state: str
    start: int
    finish: int
    checked: bool


@dataclass(frozen=True)
class Assessment:
    office_path: bool
    same_scope: bool
    state_path: bool
    ordered: bool
    all_checked: bool

    @property
    def chain(self) -> bool:
        return (self.office_path and self.same_scope and self.state_path
                and self.ordered and self.all_checked)


def assess(legs: Iterable[Leg]) -> Assessment:
    """A failed gate withholds a joined claim, not a finding of no route.

    A state identifies the exact item/issue and revision at a handoff,
    not merely a generic label such as 'approved'. Times are supplied
    on one clock. Equal ticks are compatible; they do not prove ordering.
    The accepted scope and transition semantics are external premises.
    """
    rows = tuple(legs)
    if not rows:
        raise ValueError("a recorded transfer sequence must be nonempty")
    for r in rows:
        if not isinstance(r, Leg):
            raise ValueError("require Leg records")
        ids = (r.source, r.destination, r.case, r.issue,
               r.input_state, r.output_state)
        if (any(not isinstance(v, str) or not v or v.strip() != v for v in ids)
                or type(r.checked) is not bool
                or type(r.start) is not int or type(r.finish) is not int
                or not 0 <= r.start <= r.finish):
            raise ValueError("invalid leg identifiers, time bounds or check status")
    pairs = tuple(zip(rows, rows[1:]))
    return Assessment(
        all(a.destination == b.source for a, b in pairs),
        all((r.case, r.issue) == (rows[0].case, rows[0].issue) for r in rows),
        all(a.output_state == b.input_state for a, b in pairs),
        all(a.finish <= b.start for a, b in pairs),
        all(r.checked for r in rows),
    )
