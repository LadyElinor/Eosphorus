"""Structural checks for bounded certificates and larger claims.

The examples are invented.  The module does not evaluate a mathematical,
scientific or civic certificate.  It checks only whether supplied bindings
carry a result to the interval and claim kind named by the caller.
"""

from dataclasses import dataclass
from enum import Enum


class ClaimKind(Enum):
    BOUNDED = "bounded"
    RECURRING = "recurring"


@dataclass(frozen=True)
class IntervalCertificate:
    revision: str
    left: int
    right: int
    all_positions_checked: bool
    replayed: bool
    assumptions_recorded: bool

    def __post_init__(self) -> None:
        if self.left > self.right:
            raise ValueError("certificate interval is reversed")


def warrants_interval(
    certificate: IntervalCertificate,
    *,
    revision: str,
    left: int,
    right: int,
) -> bool:
    """Check one claimed subinterval against supplied certificate fields."""
    return (
        bool(certificate.revision)
        and certificate.revision == revision
        and left <= right
        and certificate.left <= left
        and right <= certificate.right
        and certificate.all_positions_checked
        and certificate.replayed
        and certificate.assumptions_recorded
    )


def supports_claim(
    certificate: IntervalCertificate,
    *,
    revision: str,
    kind: ClaimKind,
    left: int | None = None,
    right: int | None = None,
) -> bool:
    """Keep a bounded interval warrant from becoming a recurrence warrant."""
    if kind is ClaimKind.RECURRING:
        return False
    if left is None or right is None:
        return False
    return warrants_interval(
        certificate, revision=revision, left=left, right=right
    )


def endpoint_record_covers_middle(
    endpoint_values: tuple[bool, bool], *, all_positions_checked: bool
) -> bool:
    """Endpoint success covers the middle only with a supplied continuum check.

    The endpoint values alone cannot determine an unrecorded interior value.
    This function does not infer how a continuum check was performed.
    """
    return all(endpoint_values) and all_positions_checked


def examples() -> dict[str, bool]:
    full = IntervalCertificate("r9", 256, 1024, True, True, True)
    endpoints = IntervalCertificate("r9", 256, 1024, False, True, True)
    return {
        "inside": supports_claim(
            full,
            revision="r9",
            kind=ClaimKind.BOUNDED,
            left=400,
            right=800,
        ),
        "outside": supports_claim(
            full,
            revision="r9",
            kind=ClaimKind.BOUNDED,
            left=400,
            right=2048,
        ),
        "endpoints_only": supports_claim(
            endpoints,
            revision="r9",
            kind=ClaimKind.BOUNDED,
            left=256,
            right=1024,
        ),
        "recurring": supports_claim(
            full, revision="r9", kind=ClaimKind.RECURRING
        ),
    }


if __name__ == "__main__":
    print(examples())
