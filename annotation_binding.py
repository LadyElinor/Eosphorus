"""Invented example of binding a dated annotation at the point of use.

The gate checks supplied identity, revision and time fields, not the truth or
authenticity of the underlying document. A missing annotation stays unknown.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class RecordKey:
    filing: str
    subject: str
    office: str
    role: str
    revision: str


@dataclass(frozen=True)
class Annotation:
    key: RecordKey
    start: int
    end: int
    resumed: int
    observed: int


def bound(key: RecordKey, annotation: Annotation) -> bool:
    return (
        all(isinstance(s, str) and bool(s.strip()) for s in (
            key.filing, key.subject, key.office, key.role, key.revision))
        and key == annotation.key
        and all(type(t) is int for t in (
            annotation.start, annotation.end, annotation.resumed, annotation.observed))
        and 0 <= annotation.start <= annotation.end < annotation.resumed <= annotation.observed
    )


def select_annotation(key: RecordKey, annotations: tuple[Annotation, ...]) -> Annotation | None:
    """Accept a single bound candidate. Duplicate keys require reconciliation."""
    candidates = tuple(a for a in annotations if a.key.filing == key.filing)
    if not candidates:
        return None
    if len(candidates) != 1:
        raise ValueError("ambiguous annotation key; preserve candidates for review")
    result = candidates[0]
    if not bound(key, result):
        raise ValueError("annotation does not bind this record and chronology")
    return result


def unchecked_projection(annotations: tuple[Annotation, ...]) -> dict[str, tuple[int, int]]:
    """A deliberately inadequate comparison: last duplicate silently wins."""
    return {a.key.filing: (a.end, a.resumed) for a in annotations}
