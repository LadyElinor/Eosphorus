"""Distinguish a declared artifact from an available, verified one.

The functions are deliberately small.  They inspect supplied bytes and record
shapes; they do not authenticate a repository, infer which files matter, or
decide whether an accepted scientific claim is true.
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from typing import Iterable, Mapping


@dataclass(frozen=True)
class ManifestAudit:
    verified: tuple[str, ...]
    missing: tuple[str, ...]
    mismatched: tuple[str, ...]
    unlisted: tuple[str, ...]

    @property
    def complete(self) -> bool:
        return not self.missing and not self.mismatched


def audit_manifest(
    expected: Mapping[str, str], payloads: Mapping[str, bytes]
) -> ManifestAudit:
    """Compare a supplied SHA-256 manifest with supplied payload bytes."""

    verified: list[str] = []
    missing: list[str] = []
    mismatched: list[str] = []
    for name, digest in expected.items():
        if name not in payloads:
            missing.append(name)
        elif sha256(payloads[name]).hexdigest() == digest:
            verified.append(name)
        else:
            mismatched.append(name)
    return ManifestAudit(
        tuple(sorted(verified)),
        tuple(sorted(missing)),
        tuple(sorted(mismatched)),
        tuple(sorted(set(payloads) - set(expected))),
    )


@dataclass(frozen=True)
class RecordContract:
    """A minimal, explicitly versioned record-shape contract."""

    version: str
    required_fields: frozenset[str]
    allowed_fields: frozenset[str]
    allowed_statuses: frozenset[str]

    def __post_init__(self) -> None:
        if not self.version:
            raise ValueError("a contract version is required")
        if not self.required_fields <= self.allowed_fields:
            raise ValueError("required fields must be allowed")
        if not self.allowed_statuses:
            raise ValueError("at least one status is required")

    def violations(self, record: Mapping[str, object]) -> tuple[str, ...]:
        issues: list[str] = []
        missing = self.required_fields - set(record)
        extra = set(record) - self.allowed_fields
        if missing:
            issues.append("missing:" + ",".join(sorted(missing)))
        if extra:
            issues.append("extra:" + ",".join(sorted(extra)))
        if record.get("status") not in self.allowed_statuses:
            issues.append("status:not-allowed")
        return tuple(issues)

    def accepts(self, record: Mapping[str, object]) -> bool:
        return not self.violations(record)


def exercises_noncompletion(
    records: Iterable[Mapping[str, object]], completed_status: str = "COMPLETED"
) -> bool:
    """Return whether an observed run traversed a non-completion record path."""

    return any(record.get("status") != completed_status for record in records)

