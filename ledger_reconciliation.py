"""Enumerate single-field arithmetic repairs, not historical findings."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Repair:
    field: int | None  # None denotes the declared total; row indices are zero-based.
    rows: tuple[int, ...]
    total: int


def possible_repairs(rows: tuple[int, ...], total: int) -> tuple[Repair, ...]:
    """Return exact one-field balance candidates for an imbalanced ledger.

    Nonnegative integer units only. An already-balanced record yields no
    one-field changes; balance cannot exclude compensating errors.
    """
    if any(type(n) is not int or n < 0 for n in (*rows, total)):
        raise ValueError("expected nonnegative integer amounts")
    delta = total - sum(rows)
    if delta == 0:
        return ()
    repairs = [
        Repair(i, rows[:i] + (n + delta,) + rows[i + 1:], total)
        for i, n in enumerate(rows) if n + delta >= 0
    ]
    repairs.append(Repair(None, rows, sum(rows)))
    return tuple(repairs)
