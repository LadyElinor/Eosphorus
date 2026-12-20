"""Compare entity coverage with uniform evidence-class coverage."""
from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Coverage:
    represented: frozenset[str]
    missing_by_class: tuple[tuple[str, frozenset[str]], ...]
    common_classes: frozenset[str]
    distinct_cells: int


def assess(entities: Iterable[str], classes: Iterable[str],
           qualified_cells: Iterable[tuple[str, str]]) -> Coverage:
    """Account for supplied qualified cells, not source authenticity or merit.

    Each class is understood to fix a relevant record type, period and
    standard externally. Duplicate cells are not additional coverage.
    No cell is established merely by supplying an entity in the roster.
    """
    roster, kinds = frozenset(entities), frozenset(classes)
    if not roster or not kinds:
        raise ValueError("nonempty entity and class rosters required")
    if any(not isinstance(x, str) or not x.strip() for x in roster | kinds):
        raise ValueError("invalid roster identifier")
    cells = frozenset(qualified_cells)
    if any(e not in roster or k not in kinds for e, k in cells):
        raise ValueError("unregistered cell")
    missing = tuple((k, frozenset(e for e in roster if (e, k) not in cells))
                    for k in sorted(kinds))
    return Coverage(frozenset(e for e, _ in cells), missing,
                    frozenset(k for k, absent in missing if not absent),
                    len(cells))
