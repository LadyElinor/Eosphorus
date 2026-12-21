"""Two different totals for a fixed, comparable obligation register.

Each row asserts the full amount of one indivisible common obligation,
not a capped individual share. Canonical identities and common scope
must be established outside this checker. This is not a legal rule.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Row:
    obligor: str
    obligation: str | None
    amount: int | None
    scope: str

    def __post_init__(self):
        for name in (self.obligor, self.scope):
            if not isinstance(name, str) or not name.strip():
                raise ValueError("nonblank obligor and scope required")
        if self.obligation is not None and (
            not isinstance(self.obligation, str) or not self.obligation.strip()
        ):
            raise ValueError("known obligation identity must be nonblank")
        if self.amount is not None and (type(self.amount) is not int or self.amount < 0):
            raise ValueError("known amount must be a nonnegative integer")


@dataclass(frozen=True)
class Totals:
    row_sum: int | None
    distinct_amount: int | None


def summarize(rows: list[Row], *, identities_checked: bool) -> Totals:
    """Unknown scope bindings or amounts leave the distinct total open.

    Conflicting known full amounts for one checked ID in a common scope
    are not silently reconciled. An empty supplied register totals zero,
    not evidence that no obligations exist beyond that register.
    """
    if type(identities_checked) is not bool:
        raise ValueError("identities_checked must be Boolean")
    if len({row.scope for row in rows}) > 1:
        raise ValueError("incompatible unit, measure or cutoff scope")
    row_sum = None if any(r.amount is None for r in rows) else sum(
        r.amount for r in rows if r.amount is not None
    )
    if not identities_checked:
        return Totals(row_sum, None)
    amounts: dict[str, int] = {}
    incomplete = False
    for row in rows:
        if row.obligation is None or row.amount is None:
            incomplete = True
            continue
        existing = amounts.get(row.obligation)
        if existing is not None and existing != row.amount:
            raise ValueError("conflicting amounts for one obligation")
        amounts[row.obligation] = row.amount
    return Totals(row_sum, None if incomplete else sum(amounts.values()))
