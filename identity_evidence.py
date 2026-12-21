"""A conservative gate for assigning an exact, authorized record identity.

Statuses and checks must come from an external, authorized evidence process.
This does not search for, identify or authenticate real persons or entities.
"""
from enum import Enum, auto


class Primary(Enum):
    MISSING = auto()
    MATCH = auto()
    CONFLICT = auto()
    UNCHECKED = auto()


class Decision(Enum):
    PRIMARY = auto()
    FALLBACK = auto()
    UNRESOLVED = auto()
    CONFLICT = auto()


def resolve(primary: Primary, *, scope_checked: bool,
            alias_checked: bool, fallback_checked: bool) -> Decision:
    """Scope includes the identifier namespace, legal role and relevant time.

    MISSING means verified to be absent from this record, not globally absent.
    MATCH and CONFLICT refer to checked primary identifiers in the same scope.
    UNCHECKED includes a present identifier whose applicability is unresolved.
    A fallback must be checked against the exact record and proposed entity.
    Neither a compatible alias nor a fallback overrules a checked conflict.
    """
    if not isinstance(primary, Primary) or any(
        type(v) is not bool for v in (scope_checked, alias_checked, fallback_checked)
    ):
        raise ValueError("require a primary status and Boolean checks")
    if not scope_checked:
        return Decision.UNRESOLVED
    if primary is Primary.CONFLICT:
        return Decision.CONFLICT
    if not alias_checked:
        return Decision.UNRESOLVED
    if primary is Primary.MATCH:
        return Decision.PRIMARY
    if primary is Primary.MISSING and fallback_checked:
        return Decision.FALLBACK
    return Decision.UNRESOLVED
