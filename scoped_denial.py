"""Combine independently assessed parts of one explicitly bounded event scope.

The retained part plus its complement partition the broad question. Statuses
are inputs to this exercise, not findings produced by it. ABSENT means absence
established for the specified part, not that a search happened to return no
hits; PRESENT means a verified counterexample to absence; UNKNOWN means not
resolved. Disputed observations and unverified scope membership stay unknown.
"""
from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    ABSENT = "established absent"
    PRESENT = "established present"
    UNKNOWN = "unresolved"


@dataclass(frozen=True)
class ScopeAssessment:
    """Preserve both components, rather than replace the broad question."""
    retained: Status
    omitted: Status

    def __post_init__(self) -> None:
        if not isinstance(self.retained, Status) or not isinstance(self.omitted, Status):
            raise ValueError("both component assessments must be explicit statuses")

    @property
    def broad(self) -> Status:
        if Status.PRESENT in (self.retained, self.omitted):
            return Status.PRESENT
        if self.retained is Status.ABSENT and self.omitted is Status.ABSENT:
            return Status.ABSENT
        return Status.UNKNOWN
