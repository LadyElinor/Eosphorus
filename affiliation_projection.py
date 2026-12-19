"""A small, typed-by-convention affiliation projection for synthetic examples.

An affiliation is not a finding of control, contact or wrongdoing.
"""
from collections.abc import Iterable
from itertools import combinations

Pair = tuple[str, str]
Support = dict[Pair, frozenset[str]]


def project(groups: Iterable[tuple[str, Iterable[str]]]) -> Support:
    """Return undirected distinct-member pairs and their exact group IDs."""
    seen: set[str] = set()
    out: dict[Pair, set[str]] = {}
    for identity, members in groups:
        if not identity or identity in seen:
            raise ValueError("blank or duplicate group identifier")
        seen.add(identity)
        unique = set(members)
        if "" in unique:
            raise ValueError("blank member identifier")
        for pair in combinations(sorted(unique), 2):
            out.setdefault(pair, set()).add(identity)
    return {p: frozenset(s) for p, s in out.items()}


def weights(support: Support) -> dict[Pair, int]:
    """Counts alone forget which affiliations supplied them."""
    return {p: len(s) for p, s in support.items()}


def withdraw(support: Support, groups: Iterable[str]) -> Support:
    """Delete only the supplied witnesses; retain every surviving pair."""
    removed = set(groups)
    return {p: remaining for p, s in support.items()
            if (remaining := s - removed)}


def affected(support: Support, groups: Iterable[str]) -> set[Pair]:
    """Pairs with at least one removed witness, not necessarily lost."""
    removed = set(groups)
    return {p for p, s in support.items() if s & removed}
