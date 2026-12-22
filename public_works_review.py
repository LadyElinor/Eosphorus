"""Conditional cost and liquidity checks for a supplied public-works dossier.

No source authentication, financing authority, actual service or investment
recommendation is implied by these arithmetic checks.
"""
from dataclasses import dataclass


def _amount(value: int) -> None:
    if type(value) is not int or value < 0:
        raise ValueError("amounts must be nonnegative integer monetary units")


@dataclass(frozen=True)
class ScopeBridge:
    retained_before: int
    retained_after: int
    removed_before: int
    added_after: int
    comparable_basis: bool | None

    def __post_init__(self) -> None:
        for value in (self.retained_before, self.retained_after,
                      self.removed_before, self.added_after):
            _amount(value)
        if self.comparable_basis is not None and type(self.comparable_basis) is not bool:
            raise ValueError("comparability must be a three-valued finding")

    def totals(self) -> tuple[int, int]:
        return (self.retained_before + self.removed_before,
                self.retained_after + self.added_after)

    def common_scope_change(self) -> int | None:
        """Withhold the change unless the common scope and basis are checked."""
        if self.comparable_basis is not True:
            return None
        return self.retained_after - self.retained_before


def prefix_coverage(
    opening: int,
    available: tuple[int | None, ...],
    due: tuple[int | None, ...],
) -> tuple[bool | None, ...]:
    """Cumulative coverage at each supplied payment cutoff.

    Only funds usable by the cutoff belong in available; anticipated
    allocations and unauthorized borrowing do not. Each flow is incremental,
    not cumulative. Missing amounts prevent exact subsequent checks.
    A false result is a shortfall on these inputs, not a legal default.
    """
    _amount(opening)
    if len(available) != len(due):
        raise ValueError("every cutoff needs both a receipt and obligation field")
    for value in (*available, *due):
        if value is not None:
            _amount(value)

    cash, obligations = opening, 0
    known = True
    result = []
    for receipt, payment in zip(available, due):
        if receipt is None or payment is None:
            known = False
        if not known:
            result.append(None)
        else:
            cash += receipt
            obligations += payment
            result.append(cash >= obligations)
    return tuple(result)


def scheduled_coverage(
    opening: int, available: tuple[int | None, ...], due: tuple[int | None, ...]
) -> bool | None:
    """Any exact shortfall blocks; otherwise unresolved cutoffs stay unknown."""
    checks = prefix_coverage(opening, available, due)
    if False in checks:
        return False
    if None in checks:
        return None
    return True
