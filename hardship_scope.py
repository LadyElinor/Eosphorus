"""A small resource-floor comparison, not a measure of human worth or legal harm.

The same resource, date, unit, person and declared floor must be compared.
A floor is a supplied normative/operational premise, not inferred by this code.
We model a nonnegative loss from existing resources, with no other change.
"""
from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    RETAINED = "floor-retained"
    NEW_SHORTFALL = "new-shortfall"
    PREEXISTING_SHORTFALL = "preexisting-shortfall"
    UNRESOLVED = "unresolved"


@dataclass(frozen=True)
class Case:
    balance: int | None
    floor: int | None
    loss: int


@dataclass(frozen=True)
class Summary:
    total_loss: int
    new_shortfalls: int
    preexisting_shortfalls: int
    retained: int
    unresolved: int

    @property
    def possible_new_shortfalls(self) -> tuple[int, int]:
        """Conservative bounds; no claim that every joint completion is feasible."""
        return self.new_shortfalls, self.new_shortfalls + self.unresolved


def assess(case: Case) -> Status:
    if not isinstance(case, Case):
        raise ValueError("expected a case")
    for v in (case.balance, case.floor):
        if v is not None and (type(v) is not int or v < 0):
            raise ValueError("balance and floor must be nonnegative integers or unknown")
    if type(case.loss) is not int or case.loss < 0:
        raise ValueError("loss must be a nonnegative integer")
    if case.balance is not None and case.loss > case.balance:
        raise ValueError("loss exceeds initial balance in this no-debt model")
    if case.balance is None or case.floor is None:
        return Status.UNRESOLVED
    if case.balance < case.floor:
        return Status.PREEXISTING_SHORTFALL
    if case.balance - case.loss < case.floor:
        return Status.NEW_SHORTFALL
    return Status.RETAINED


def summarize(cases: tuple[Case, ...]) -> Summary:
    """Each entry must be a distinct person/occasion in one specified comparison."""
    if type(cases) is not tuple:
        raise ValueError("expected a tuple of cases")
    statuses = tuple(assess(c) for c in cases)
    return Summary(sum(c.loss for c in cases),
                   statuses.count(Status.NEW_SHORTFALL),
                   statuses.count(Status.PREEXISTING_SHORTFALL),
                   statuses.count(Status.RETAINED),
                   statuses.count(Status.UNRESOLVED))
