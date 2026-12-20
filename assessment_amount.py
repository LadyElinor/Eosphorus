"""An explicit determination is not the numeric display of an assessment.

The supplied determination is for exactly the same scope, unit, kind and
effective version as the displayed field. Authenticity, applicability and
evidentiary warrant are external. None means unresolved, never zero.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class AmountAssessment:
    displayed: int
    determined: int | None

    def __post_init__(self) -> None:
        if type(self.displayed) is not int or self.displayed < 0:
            raise ValueError("display must be a nonnegative integer")
        if self.determined is not None and (
            type(self.determined) is not int or self.determined < 0
        ):
            raise ValueError("determination must be a nonnegative integer or None")

    @property
    def discrepancy(self) -> bool:
        return self.determined is not None and self.displayed != self.determined

    @property
    def exact(self) -> int | None:
        return None if self.discrepancy else self.determined


def exact_total(records: tuple[AmountAssessment, ...], *, roster_complete: bool) -> int | None:
    """Total only for a stipulated complete disjoint roster of comparable items."""
    if type(roster_complete) is not bool:
        raise ValueError("roster completeness must be explicit")
    if type(records) is not tuple or any(
        not isinstance(record, AmountAssessment) for record in records
    ):
        raise ValueError("records must be a tuple of amount assessments")
    if not roster_complete:
        return None
    total = 0
    for record in records:
        exact = record.exact
        if exact is None:
            return None
        total += exact
    return total
