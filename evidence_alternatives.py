"""Account for predeclared alternative evidence routes, not semantic truth."""
from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class RouteReceipt:
    target_hits: int
    satisfied: frozenset[str]
    unresolved: frozenset[str]


def assess(corpus: set[str], visits: Iterable[str], targets: set[str],
           criteria: dict[str, tuple[frozenset[str], ...]]) -> RouteReceipt:
    """Any one complete alternative is sufficient under the supplied rubric.

    A route is a conjunction of passage IDs; alternatives are disjunctive.
    Unknown or unreviewed semantics are not inferred from identifiers.
    An empty alternatives list leaves the criterion unresolved.
    """
    seen = set(visits)
    if not seen <= corpus or not targets <= corpus:
        raise ValueError("unknown passage")
    if any(not route or not route <= corpus
           for routes in criteria.values() for route in routes):
        raise ValueError("empty or unknown evidence route")
    satisfied = frozenset(k for k, routes in criteria.items()
                          if any(route <= seen for route in routes))
    return RouteReceipt(len(targets & seen), satisfied,
                        frozenset(criteria) - satisfied)
