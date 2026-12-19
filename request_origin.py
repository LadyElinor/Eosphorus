"""Synthetic request-origin receipts; evidence authentication is external."""
from dataclasses import dataclass
from enum import Enum


class Origin(Enum):
    INDEPENDENT = "independent of beneficiary solicitation"
    SOLICITED = "solicited by beneficiary"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class Request:
    issuer: str
    beneficiary: str
    subject: str
    day: int


@dataclass(frozen=True)
class History:
    request: Request
    origin: Origin
    substantive_basis: bool


@dataclass(frozen=True)
class OriginEvidence:
    request: Request
    origin: Origin
    checked: bool


def warranted_origin(request: Request, evidence: OriginEvidence | None) -> Origin:
    """A supplied check must concern this exact request; unknown stays unknown.

    A checked origin is a model premise, not an authentication procedure.
    Neither origin decides whether the substantive case is sound.
    """
    if evidence is None or not evidence.checked or evidence.request != request:
        return Origin.UNKNOWN
    return evidence.origin
