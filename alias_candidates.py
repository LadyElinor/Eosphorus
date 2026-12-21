"""Exact-label candidate accounting for a stipulated roster.

A unique scoped candidate is not an authenticated identity.
"""
from dataclasses import dataclass
from collections.abc import Iterable


@dataclass(frozen=True)
class AliasReceipt:
    candidates: frozenset[str]
    scope_checked: bool
    roster_complete: bool

    @property
    def unique_in_roster(self) -> str | None:
        return next(iter(self.candidates)) if len(self.candidates) == 1 else None

    @property
    def scoped_candidate(self) -> str | None:
        if self.scope_checked and self.roster_complete:
            return self.unique_in_roster
        return None


def lookup_alias(rows: Iterable[tuple[str, str]], alias: str, *,
                 scope_checked: bool, roster_complete: bool) -> AliasReceipt:
    """Rows are (exact label, canonical roster key), not identity warrants.

    Blank labels or keys must be accounted for separately before constructing
    the roster. No silent normalization, case folding, or winner selection.
    """
    if not alias.strip():
        raise ValueError("blank query")
    keys = set()
    for label, key in rows:
        if not label.strip() or not key.strip():
            raise ValueError("blank roster label or key")
        if label == alias:
            keys.add(key)
    return AliasReceipt(frozenset(keys), scope_checked, roster_complete)
