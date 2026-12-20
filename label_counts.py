"""Count exact record labels separately from represented entities.

Entity assignments and their canonical identifier scheme must already have
been checked by an authorized process. This exercise does not identify,
authenticate or discover persons, or estimate an unobserved population.
"""
from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Resolution:
    row_id: str
    entity_id: str
    checked: bool


@dataclass(frozen=True)
class Counts:
    rows: int
    labels: int
    entities: int | None


def count_labels(rows: Iterable[tuple[str, str]],
                 resolutions: Iterable[Resolution] = (),
                 *, canonical_ids_checked: bool = False) -> Counts:
    """Count supplied rows only; no entity total on incomplete verification.

    Row identifiers designate exact immutable records in the supplied scope.
    Labels are compared literally. Blank labels require separate accounting
    by the caller rather than being treated as names of entities.
    """
    def exact_id(value):
        return isinstance(value, str) and bool(value) and value.strip() == value

    if type(canonical_ids_checked) is not bool:
        raise ValueError("canonical check must be Boolean")
    row_labels = {}
    for row_id, label in rows:
        if not exact_id(row_id) or not isinstance(label, str) or not label.strip():
            raise ValueError("require exact row identifier and nonblank label")
        if row_id in row_labels:
            raise ValueError("duplicate row identifier")
        row_labels[row_id] = label

    matches = {}
    for resolution in resolutions:
        if (not exact_id(resolution.row_id)
                or not exact_id(resolution.entity_id)
                or type(resolution.checked) is not bool):
            raise ValueError("invalid resolution")
        if resolution.row_id not in row_labels or resolution.row_id in matches:
            raise ValueError("out-of-scope or repeated resolution")
        matches[resolution.row_id] = resolution

    entities = None
    if not row_labels:
        entities = 0
    elif (canonical_ids_checked and len(matches) == len(row_labels)
          and all(r.checked for r in matches.values())):
        entities = len({r.entity_id for r in matches.values()})
    return Counts(len(row_labels), len(set(row_labels.values())), entities)
