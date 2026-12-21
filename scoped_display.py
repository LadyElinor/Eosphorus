"""Distinguish scope exclusion, missing measurements and observed counts.

Inputs are stipulated for one declared index, period and counting rule.
A counted zero is not proof of absence outside the recorded index.
"""
from dataclasses import dataclass
from enum import Enum


class CellKind(Enum):
    OUTSIDE = "outside-selection"
    MISSING = "selected-missing"
    COUNTED = "selected-counted"


@dataclass(frozen=True)
class Cell:
    kind: CellKind
    count: int | None = None

    def __post_init__(self):
        if not isinstance(self.kind, CellKind):
            raise ValueError("unknown cell kind")
        if self.kind is CellKind.COUNTED:
            if type(self.count) is not int or self.count < 0:
                raise ValueError("count must be a nonnegative integer")
        elif self.count is not None:
            raise ValueError("uncounted cell must not carry a number")


def display_cell(selected: bool, count: int | None) -> Cell:
    """Return a typed cell; an outside row cannot contribute to this display."""
    if type(selected) is not bool:
        raise ValueError("selection must be explicit")
    if count is not None and (type(count) is not int or count < 0):
        raise ValueError("invalid count")
    if not selected:
        return Cell(CellKind.OUTSIDE)
    if count is None:
        return Cell(CellKind.MISSING)
    return Cell(CellKind.COUNTED, count)


def selected_complete(cells: tuple[Cell, ...]) -> bool:
    """Completeness of supplied display rows only, not of the world or roster."""
    return all(c.kind is not CellKind.MISSING for c in cells)
