"""A small accounting control, not a semantic evidence or reading-time model."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Passage:
    atoms: frozenset[str]
    units: int

    def __post_init__(self):
        if type(self.units) is not int or self.units < 0:
            raise ValueError("units must be a nonnegative integer")


@dataclass(frozen=True)
class Receipt:
    inspections: int
    units: int
    distinct_target_passages: int
    covered_atoms: frozenset[str]


def summarize(passages: dict[str, Passage], visits: list[str],
              targets: set[str]) -> Receipt:
    """Count repeat visits in cost, but not as additional target hits.

    Atom labels and unit costs must be supplied by the study designer.
    An atom label describes exposure to a designated content unit, not
    comprehension or warrant.
    """
    if not targets <= passages.keys() or any(v not in passages for v in visits):
        raise ValueError("unresolved passage")
    seen = set(visits)
    return Receipt(len(visits), sum(passages[v].units for v in visits),
                   len(seen & targets),
                   frozenset().union(*(passages[v].atoms for v in seen)))
