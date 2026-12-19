"""Pairwise listed provenance and conservative connected-family sensitivity.

Inputs are contribution IDs and their listed origins for ONE scoped claim.
Neither complete lineage nor actual independence is inferred.
"""
from collections.abc import Mapping
from dataclasses import dataclass
from itertools import combinations


@dataclass(frozen=True)
class Overlap:
    left: str
    right: str
    shared: tuple[str, ...]


@dataclass(frozen=True)
class LineageReport:
    pairs: tuple[Overlap, ...]
    connected_families: tuple[tuple[str, ...], ...]
    no_listed_origins: tuple[str, ...]


def _identifier(value):
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


def analyze(contributions: Mapping[str, list[str] | tuple[str, ...]]) -> LineageReport:
    """Retain literal pair intersections separately from their transitive closure.

    Empty origin lists represent missing information. An isolated component,
    even one with listed origins, makes no claim of independence.
    """
    if not isinstance(contributions, Mapping):
        raise ValueError("expected a mapping of contributions to origin lists")
    origins = {}
    for key, values in contributions.items():
        if not _identifier(key) or not isinstance(values, (tuple, list)):
            raise ValueError("expected nonblank contribution IDs and origin lists")
        if any(not _identifier(value) for value in values):
            raise ValueError("expected nonblank origin IDs")
        if len(set(values)) != len(values):
            raise ValueError("duplicate origin ID")
        origins[key] = set(values)

    keys = sorted(origins)
    pairs = []
    neighbors = {key: set() for key in keys}
    for left, right in combinations(keys, 2):
        shared = tuple(sorted(origins[left] & origins[right]))
        pairs.append(Overlap(left, right, shared))
        if shared:
            neighbors[left].add(right)
            neighbors[right].add(left)

    families = []
    unseen = set(keys)
    for key in keys:
        if key not in unseen:
            continue
        unseen.remove(key)
        component = {key}
        pending = [key]
        while pending:
            current = pending.pop()
            for neighbor in neighbors[current] & unseen:
                unseen.remove(neighbor)
                component.add(neighbor)
                pending.append(neighbor)
        families.append(tuple(sorted(component)))
    return LineageReport(tuple(pairs), tuple(families),
                         tuple(key for key in keys if not origins[key]))
