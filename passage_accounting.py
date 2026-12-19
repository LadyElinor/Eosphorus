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


def original_page_coverage(original_page_count: int, page_map: list[int],
                           local_reviewed_pages: list[int]) -> frozenset[int]:
    """Map inspected whole extract pages to supplied original coordinates.

    Coordinates are one-based physical pages, not printed page labels.
    A mapping is an input warrant, not inferred from document identity.
    This check does not authenticate it or establish that a selected page
    is complete; cropped, redacted or partial pages need finer accounting.
    """
    if type(original_page_count) is not int or original_page_count < 0:
        raise ValueError("invalid original page count")
    if any(type(p) is not int or not 1 <= p <= original_page_count
           for p in page_map):
        raise ValueError("unresolved original page coordinate")
    if any(type(p) is not int or not 1 <= p <= len(page_map)
           for p in local_reviewed_pages):
        raise ValueError("unresolved local page coordinate")
    return frozenset(page_map[p - 1] for p in local_reviewed_pages)
