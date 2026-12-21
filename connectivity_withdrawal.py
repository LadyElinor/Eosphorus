"""Finite undirected graph withdrawal audit, with fixed and survivor denominators.

Edges represent supplied, already scoped relationships. This module does not
authenticate edge facts, establish direction or infer causation or control.
"""
from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable


@dataclass(frozen=True)
class Connectivity:
    nodes: int
    edges: int
    largest: int
    connected_pairs: int
    survivor_share: Fraction | None
    original_share: Fraction | None


@dataclass(frozen=True)
class Withdrawal:
    before: Connectivity
    after: Connectivity


def _graph(nodes: Iterable[str], edges: Iterable[tuple[str, str]]):
    if isinstance(nodes, str):
        raise TypeError("supply a roster")
    n = tuple(nodes)
    if any(not isinstance(x, str) or not x.strip() for x in n):
        raise ValueError("node keys must be nonblank strings")
    if len(set(n)) != len(n):
        raise ValueError("duplicate node key")
    roster = frozenset(n)
    links = set()
    for edge in edges:
        if not isinstance(edge, (tuple, list)) or len(edge) != 2:
            raise ValueError("each edge must be a pair")
        a, b = edge
        if not isinstance(a, str) or not isinstance(b, str) or a not in roster or b not in roster:
            raise ValueError("edge outside roster")
        if a == b:
            raise ValueError("self-loop outside simple graph model")
        links.add(frozenset((a, b)))
    return roster, frozenset(links)


def _measure(nodes, edges, original_count):
    adj = {n: set() for n in nodes}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    unseen = set(nodes)
    sizes = []
    while unseen:
        stack = [unseen.pop()]
        size = 0
        while stack:
            n = stack.pop()
            size += 1
            new = adj[n] & unseen
            unseen.difference_update(new)
            stack.extend(new)
        sizes.append(size)
    largest = max(sizes, default=0)
    pairs = sum(k * (k - 1) // 2 for k in sizes)
    return Connectivity(len(nodes), len(edges), largest, pairs,
                        Fraction(largest, len(nodes)) if nodes else None,
                        Fraction(largest, original_count) if original_count else None)


def assess(before_nodes, before_edges, after_nodes, after_edges) -> Withdrawal:
    """Compare an exact deletion-only transformation of a simple graph.

    Distinct undirected connections are intentionally deduplicated, not counted
    as independent evidence. Removed nodes and their incident paths do not
    contribute to the after numerator; original_share preserves the original
    population as denominator. No finite roster completeness asserted.
    """
    a, e = _graph(before_nodes, before_edges)
    b, f = _graph(after_nodes, after_edges)
    if not b <= a or not f <= e:
        raise ValueError("not a deletion-only transformation")
    return Withdrawal(_measure(a, e, len(a)), _measure(b, f, len(a)))
