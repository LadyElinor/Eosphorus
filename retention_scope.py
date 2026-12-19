"""Conditional closure of a scoped disposal-and-preservation remedy.

The checked inventory is a supplied assessment, not proof of completeness,
legal authority, media sanitization, or current access control in the world.
A slot identifies one copy in the exact holder/content/time scope.
"""
from dataclasses import dataclass


def _slot(value):
    if type(value) is not int or value < 0:
        raise ValueError("slot must be a nonnegative exact integer")


@dataclass(frozen=True)
class Residual:
    slot: int
    restricted: bool
    verified: bool

    def __post_init__(self):
        _slot(self.slot)
        if type(self.restricted) is not bool or type(self.verified) is not bool:
            raise ValueError("restriction and verification must be Boolean")


def closed(inventory_checked, allowed, required, remaining):
    """Check the supplied residual inventory and both sides of the remedy."""
    if type(inventory_checked) is not bool:
        raise ValueError("inventory assessment must be Boolean")
    allowed, required, remaining = tuple(allowed), tuple(required), tuple(remaining)
    for slot in (*allowed, *required):
        _slot(slot)
    if any(type(row) is not Residual for row in remaining):
        raise ValueError("expected checked residual records")
    slots = {row.slot for row in remaining}
    return (inventory_checked and len(slots) == len(remaining)
            and all(row.slot in allowed and row.restricted and row.verified
                    for row in remaining) and set(required) <= slots)
