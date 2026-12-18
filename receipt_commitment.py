"""Small structural checks for replay claims and evidence references.

These functions do not authenticate an artifact or validate a real system.  They
make two narrower failures executable: a digest that omits nested settings can
collide after a decisive change, and a named reference can remain unavailable.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from pathlib import PurePosixPath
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


@dataclass(frozen=True)
class RelativeDependency:
    """A location-sensitive reference made by one included file.

    The same file bytes can resolve this reference differently after the file
    moves.  This model normalizes POSIX paths only; it neither loads a module
    nor models a language-specific resolver.
    """

    consumer: str
    reference: str
    expected: str


def resolved_relative_target(dependency: RelativeDependency) -> str:
    """Resolve a supplied relative reference from the consumer's directory."""

    if PurePosixPath(dependency.reference).is_absolute():
        raise ValueError("reference must be relative")
    combined = PurePosixPath(dependency.consumer).parent / dependency.reference
    parts: list[str] = []
    for part in combined.parts:
        if part in ("", "."):
            continue
        if part == "..":
            if parts:
                parts.pop()
            continue
        parts.append(part)
    return str(PurePosixPath(*parts))


def relative_dependency_resolves(dependency: RelativeDependency) -> bool:
    """Whether this location-sensitive reference reaches its supplied target."""

    return resolved_relative_target(dependency) == str(
        PurePosixPath(dependency.expected)
    )


@dataclass(frozen=True)
class KeyMatchReceipt:
    """Coverage for a summary-key comparison.

    A zero mismatch count says nothing when no keys were compared.  The
    minimum is part of the consuming contract, not something inferred from the
    output files.
    """

    shared_keys: int
    mismatched_shared_keys: int
    minimum_shared_keys: int

    def __post_init__(self) -> None:
        if min(
            self.shared_keys,
            self.mismatched_shared_keys,
            self.minimum_shared_keys,
        ) < 0:
            raise ValueError("key counts must be nonnegative")
        if self.mismatched_shared_keys > self.shared_keys:
            raise ValueError("mismatches cannot exceed shared keys")


def key_match_has_coverage(receipt: KeyMatchReceipt) -> bool:
    """Require a positive floor, enough shared keys and no mismatches."""

    return (
        receipt.minimum_shared_keys > 0
        and receipt.shared_keys >= receipt.minimum_shared_keys
        and receipt.mismatched_shared_keys == 0
    )


@dataclass(frozen=True)
class RequiredKeyReceipt:
    """A named-field comparison for one consuming contract.

    Counts alone cannot show that the same required fields were present in
    both artifacts.  These sets are supplied observations; this model does not
    parse either artifact or decide which fields ought to be required.
    """

    required_keys: frozenset[str]
    keys_a: frozenset[str]
    keys_b: frozenset[str]
    mismatched_keys: frozenset[str]

    def __post_init__(self) -> None:
        all_keys = self.required_keys | self.keys_a | self.keys_b | self.mismatched_keys
        if any(not key.strip() for key in all_keys):
            raise ValueError("key names must be nonblank")
        if not self.mismatched_keys <= (self.keys_a & self.keys_b):
            raise ValueError("a mismatched key must be present in both artifacts")


def required_keys_match(receipt: RequiredKeyReceipt) -> bool:
    """Require every named field in both artifacts with no required mismatch."""

    return (
        bool(receipt.required_keys)
        and receipt.required_keys <= receipt.keys_a
        and receipt.required_keys <= receipt.keys_b
        and not (receipt.required_keys & receipt.mismatched_keys)
    )


@dataclass(frozen=True)
class FrozenItem:
    """One supplied event time and label considered for a fixed cutoff."""

    label: str
    observed_at: int

    def __post_init__(self) -> None:
        if not self.label:
            raise ValueError("label must be nonempty")
        if self.observed_at < 0:
            raise ValueError("observed_at must be nonnegative")


def admitted_before_cutoff(item: FrozenItem, cutoff: int) -> bool:
    """Whether the supplied observation is no later than the supplied cutoff."""

    if cutoff < 0:
        raise ValueError("cutoff must be nonnegative")
    return item.observed_at <= cutoff
