"""Check a declared mandatory dependency graph, not the actual runtime graph."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Mapping


@dataclass(frozen=True)
class DependencyReport:
    reached: frozenset[str]
    missing_declarations: frozenset[str]
    missing_verification: frozenset[str]

    @property
    def complete(self) -> bool:
        return not (self.missing_declarations or self.missing_verification)


def inspect_dependencies(
    roots: Iterable[str],
    requirements: Mapping[str, tuple[str, ...]],
    verified: Iterable[str],
) -> DependencyReport:
    """Every reached key must have an explicit declaration and verification.

    Missing declarations are not leaves. Keys are exact, not aliases.
    Cycles terminate; this does not establish feasible execution order.
    The graph represents mandatory conjunction, not route alternatives.
    """
    def check_key(key: str) -> None:
        if not isinstance(key, str) or not key.strip():
            raise ValueError("dependency keys must be nonblank strings")

    def keys(values: Iterable[str]) -> set[str]:
        if isinstance(values, (str, bytes)):
            raise TypeError("expected a collection of keys")
        result = set(values)
        for key in result:
            check_key(key)
        return result

    pending = keys(roots)
    receipts = keys(verified)
    for key, dependents in requirements.items():
        check_key(key)
        if not isinstance(dependents, tuple):
            raise TypeError("dependency declaration must be a tuple")
        keys(dependents)

    reached: set[str] = set()
    missing: set[str] = set()
    while pending:
        current = pending.pop()
        if current in reached:
            continue
        reached.add(current)
        if current not in requirements:
            missing.add(current)
            continue
        pending.update(set(requirements[current]) - reached)
    return DependencyReport(
        frozenset(reached), frozenset(missing), frozenset(reached - receipts)
    )
