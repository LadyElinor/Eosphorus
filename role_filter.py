"""A scoped record query is not a person-level navigation category.

Inputs are recorded observations supplied by the caller, not verified
identities, current appointments or evidence of individual conduct.
"""
from dataclasses import dataclass
from typing import Iterable, Literal

Role = Literal["staff", "partner"]
Category = Literal["staff", "partner", "unclassified"]


@dataclass(frozen=True)
class RoleObservation:
    person: str
    role: Role
    source_scope: str

    def __post_init__(self) -> None:
        if not self.person or not self.source_scope:
            raise ValueError("person and source scope are required")
        if self.role not in ("staff", "partner"):
            raise ValueError("unknown role")


def display_category(rows: Iterable[RoleObservation], person: str) -> Category:
    """Illustrative priority policy for navigation over all supplied rows."""
    roles = {row.role for row in rows if row.person == person}
    if "partner" in roles:
        return "partner"
    if "staff" in roles:
        return "staff"
    return "unclassified"


def recorded_people(
    rows: Iterable[RoleObservation], role: Role, source_scopes: Iterable[str]
) -> frozenset[str]:
    """Distinct supplied IDs with a recorded role in the specified scopes.

    Not a population count or a finding of absence outside those scopes.
    """
    if role not in ("staff", "partner"):
        raise ValueError("unknown role")
    scopes = frozenset(source_scopes)
    return frozenset(
        row.person for row in rows
        if row.role == role and row.source_scope in scopes
    )
