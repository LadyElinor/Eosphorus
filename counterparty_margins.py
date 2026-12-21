"""Conditional bounds on one cell of a closed two-by-two allocation.

Margins are supplied exact totals in one consistent unit and period.
No inference of identity, knowledge, authorization, or actual settlement.
"""


def cell_bounds(a: int, b: int, c: int, d: int) -> tuple[int, int]:
    """Return the inclusive possible range for seller A -> buyer C."""
    if any(type(n) is not int or n < 0 for n in (a, b, c, d)):
        raise ValueError("margins must be nonnegative integers")
    if a + b != c + d:
        raise ValueError("unbalanced margins; do not silently reconcile")
    return max(0, c - b), min(a, c)


def allocation(a: int, b: int, c: int, d: int, x: int) -> tuple[int, int, int, int]:
    """Construct a compatible (AC, AD, BC, BD) allocation for a possible x."""
    lo, hi = cell_bounds(a, b, c, d)
    if type(x) is not int or not lo <= x <= hi:
        raise ValueError("cell outside feasible interval")
    return x, a - x, c - x, b - (c - x)


def margins(cells: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    """Return seller A, seller B, buyer C, buyer D totals."""
    ac, ad, bc, bd = cells
    if any(type(n) is not int or n < 0 for n in cells):
        raise ValueError("cells must be nonnegative integers")
    return ac + ad, bc + bd, ac + bc, ad + bd
