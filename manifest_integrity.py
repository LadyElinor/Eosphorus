"""Recompute retained-object SHA-256 digests on an explicit required roster.

The caller supplies bytes read from the selected snapshot and expected digest
declarations from the selected manifest. A passing report does not authenticate
either origin or establish that the required roster is the right one.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from typing import Iterable, Mapping
import re


@dataclass(frozen=True)
class ManifestReport:
    matched: frozenset[str]
    missing_declaration: frozenset[str]
    duplicate_declaration: frozenset[str]
    invalid_digest: frozenset[str]
    missing_payload: frozenset[str]
    mismatch: frozenset[str]
    extra_declaration: frozenset[str]
    extra_payload: frozenset[str]

    @property
    def complete(self) -> bool:
        """All required keys have unique, valid, matching declarations."""
        return not any((self.missing_declaration, self.duplicate_declaration,
                        self.invalid_digest, self.missing_payload,
                        self.mismatch))


def verify_manifest(
    required: Iterable[str],
    declarations: Iterable[tuple[str, str | None]],
    payloads: Mapping[str, bytes],
) -> ManifestReport:
    """Compare actual bytes, retaining missing, invalid and ambiguous states.

    Extra keys are reported but do not prevent a bounded required-roster
    claim. Blank keys and duplicate required keys are refused. A declaration
    without a digest is missing even if the retained bytes exist. Empty bytes
    are legitimate if explicitly bound. Payloads must be actual bytes.
    """
    keys = tuple(required)
    rows = tuple(declarations)
    if len(set(keys)) != len(keys) or any(not k for k in keys):
        raise ValueError("required keys must be distinct and nonblank")
    if any(not k for k, _ in rows) or any(not k for k in payloads):
        raise ValueError("artifact keys must be nonblank")
    if any(not isinstance(v, bytes) for v in payloads.values()):
        raise TypeError("payloads must be bytes")
    roster = set(keys)
    counts = Counter(k for k, _ in rows)
    by_key = dict(rows)
    groups: dict[str, set[str]] = {k: set() for k in (
        "matched", "missing_declaration", "duplicate_declaration",
        "invalid_digest", "missing_payload", "mismatch")}
    for key in roster:
        if counts[key] > 1:
            groups["duplicate_declaration"].add(key)
            continue
        digest = by_key.get(key)
        if digest is None:
            groups["missing_declaration"].add(key)
        elif not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            groups["invalid_digest"].add(key)
        elif key not in payloads:
            groups["missing_payload"].add(key)
        elif sha256(payloads[key]).hexdigest() != digest:
            groups["mismatch"].add(key)
        else:
            groups["matched"].add(key)
    return ManifestReport(
        **{k: frozenset(v) for k, v in groups.items()},
        extra_declaration=frozenset(set(by_key) - roster),
        extra_payload=frozenset(set(payloads) - roster),
    )
