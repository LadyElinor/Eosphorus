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
