"""Small structural checks for replay claims and evidence references.

These functions do not authenticate an artifact or validate a real system.  They
make two narrower failures executable: a digest that omits nested settings can
collide after a decisive change, and a named reference can remain unavailable.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from typing import Any, Iterable


def _legacy_projection(value: Any, allowed: tuple[str, ...]) -> Any:
    """Model JSON.stringify(value, Object.keys(value).sort()).

    An array replacer is a property-name allowlist at every object depth.  Keys
    that appear only inside nested objects therefore disappear.
    """

    if isinstance(value, dict):
        return {
            key: _legacy_projection(value[key], allowed)
            for key in allowed
            if key in value
        }
    if isinstance(value, list):
        return [_legacy_projection(item, allowed) for item in value]
    return value


def shallow_config_digest(config: dict[str, Any]) -> str:
    allowed = tuple(sorted(config))
    projected = _legacy_projection(config, allowed)
    payload = json.dumps(projected, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def recursive_config_digest(config: dict[str, Any]) -> str:
    payload = json.dumps(
        config,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


@dataclass(frozen=True)
class EvidenceReference:
    locator: str
    available: bool
    relevant: bool
    source_kind: str


def reviewable(reference: EvidenceReference) -> bool:
    return bool(reference.locator and reference.available and reference.relevant)


def warrants_field_claim(references: Iterable[EvidenceReference]) -> bool:
    return any(
        reviewable(reference) and reference.source_kind == "field"
        for reference in references
    )


@dataclass(frozen=True, order=True)
class RuntimeDependency:
    """One declared in-artifact dependency.

    The declaration is supplied by the caller.  This module checks closure of
    that declaration; it does not discover imports or prove that the list is
    complete.
    """

    consumer: str
    dependency: str


@dataclass(frozen=True, order=True)
class DecisionReceipt:
    """One supplied item/reason pair in a closed-world decision record.

    ``relevant`` is itself an assessment supplied to this small model.  The
    structural checker below deliberately does not infer it from prose.
    """

    item: str
    reason: str
    relevant: bool


def declared_record_closed(
    declared_items: Iterable[str], receipts: Iterable[DecisionReceipt]
) -> bool:
    """Whether every declared item has a receipt with a nonblank reason."""

    rows = tuple(receipts)
    return all(
        any(row.item == item and bool(row.reason.strip()) for row in rows)
        for item in declared_items
    )


def semantically_adequate(
    declared_items: Iterable[str], receipts: Iterable[DecisionReceipt]
) -> bool:
    """Whether each declared item has a supplied relevant, nonblank reason."""

    rows = tuple(receipts)
    return all(
        any(
            row.item == item and bool(row.reason.strip()) and row.relevant
            for row in rows
        )
        for item in declared_items
    )


def inventory_exact(declared_items: Iterable[str], actual_items: Iterable[str]) -> bool:
    """Compare the declared closed-world inventory with a separately supplied world."""

    return frozenset(declared_items) == frozenset(actual_items)


def unresolved_runtime_dependencies(
    members: Iterable[str], requirements: Iterable[RuntimeDependency]
) -> tuple[RuntimeDependency, ...]:
    """Return dependencies missing for consumers shipped in an artifact."""

    included = frozenset(members)
    return tuple(
        sorted(
            edge
            for edge in requirements
            if edge.consumer in included and edge.dependency not in included
        )
    )


def artifact_is_closed(
    members: Iterable[str], requirements: Iterable[RuntimeDependency]
) -> bool:
    """Whether every declared dependency of every included consumer is included."""

    return not unresolved_runtime_dependencies(members, requirements)
