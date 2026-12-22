"""Query supplied statements about a safeguard, not actual compliance.

A policy declaration, financial audit or disclosure requirement is not an
answer to a scoped question about the operation of that safeguard.
"""
from dataclasses import dataclass
from enum import Enum


class Statement(Enum):
    YES = "yes"
    NO = "no"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class Scope:
    control: str
    period: str
    question: str

    def __post_init__(self) -> None:
        if not all(isinstance(s, str) and s.strip()
                   for s in (self.control, self.period, self.question)):
            raise ValueError("control, period and question are required")


@dataclass(frozen=True)
class ControlRecord:
    scope: Scope
    written_policy: Statement
    annual_disclosure: Statement
    financial_audit: Statement
    monitoring: Statement

    def __post_init__(self) -> None:
        if not isinstance(self.scope, Scope):
            raise ValueError("scope is required")
        if not all(isinstance(s, Statement) for s in
                   (*self.proxy(), self.monitoring)):
            raise ValueError("explicit statement states are required")

    def proxy(self) -> tuple[Statement, Statement, Statement]:
        return self.written_policy, self.annual_disclosure, self.financial_audit


def reported_monitoring(expected: Scope, record: ControlRecord) -> Statement:
    """Return the recorded answer only within its declared scope.

    UNKNOWN means no matching answer, not a finding that monitoring failed.
    YES is a supplied statement, not authentication or tested operation.
    """
    if expected != record.scope:
        return Statement.UNKNOWN
    return record.monitoring
