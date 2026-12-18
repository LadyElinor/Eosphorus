"""Check whether an artifact receipt binds the artifact it names.

The caller supplies the observations.  This module does not parse CAD, infer a
file format, authenticate a revision, or decide whether an artifact is safe.
It only prevents presence and non-emptiness from standing in for identity.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ArtifactReceipt:
    present: bool
    size_bytes: int
    declared_digest: str
    observed_digest: str
    declared_format: str
    observed_format: str
    declared_revision: str
    observed_revision: str

    def __post_init__(self) -> None:
        if self.size_bytes < 0:
            raise ValueError("artifact size must be nonnegative")


def presence_check_passed(receipt: ArtifactReceipt) -> bool:
    """The named artifact exists and is nonempty."""

    return receipt.present and receipt.size_bytes > 0


def digest_bound(receipt: ArtifactReceipt) -> bool:
    """A nonblank declared digest equals the observed payload digest."""

    return bool(receipt.declared_digest) and (
        receipt.declared_digest == receipt.observed_digest
    )


def format_bound(receipt: ArtifactReceipt) -> bool:
    """A nonblank declared format equals the independently observed format."""

    return bool(receipt.declared_format) and (
        receipt.declared_format == receipt.observed_format
    )


def revision_bound(receipt: ArtifactReceipt) -> bool:
    """A nonblank declared revision equals the observed source revision."""

    return bool(receipt.declared_revision) and (
        receipt.declared_revision == receipt.observed_revision
    )


def artifact_identity_bound(receipt: ArtifactReceipt) -> bool:
    """Require presence, payload, format and source-revision binding together."""

    return (
        presence_check_passed(receipt)
        and digest_bound(receipt)
        and format_bound(receipt)
        and revision_bound(receipt)
    )
