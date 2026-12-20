"""Scoped comparison of supplied decision replays, not legal or causal review.

Scenario identities, admissibility, replay fidelity and completeness of the
chosen outcome fields require independent warrant.
"""
from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Outcome:
    disposition: str
    amount: int
    delay: int


@dataclass(frozen=True)
class Replay:
    scenario: str
    outcome: Outcome


@dataclass(frozen=True)
class StabilityReceipt:
    missing: frozenset[str]
    changed_fields: tuple[tuple[str, frozenset[str]], ...]
    stable_fields: frozenset[str]


FIELDS = frozenset({"disposition", "amount", "delay"})


def _identifier(value: object) -> bool:
    return type(value) is str and bool(value) and value.strip() == value


def _validate(outcome: Outcome) -> None:
    if (not isinstance(outcome, Outcome)
            or not _identifier(outcome.disposition)
            or any(type(n) is not int or n < 0
                   for n in (outcome.amount, outcome.delay))):
        raise ValueError("expected exact disposition and nonnegative integer dimensions")


def assess(baseline: Outcome, required: Iterable[str],
           replays: Iterable[Replay]) -> StabilityReceipt:
    """Compare all declared scenarios with baseline; preserve incomplete coverage.

    No fields receive stability credit unless every required scenario is
    supplied. A changed component does not by itself show an invalid decision.
    """
    _validate(baseline)
    scope = tuple(required)
    if (not scope or not all(_identifier(x) for x in scope)
            or len(set(scope)) != len(scope)):
        raise ValueError("expected nonempty, distinct scenario identifiers")
    supplied = {}
    for row in replays:
        if (not isinstance(row, Replay) or not _identifier(row.scenario)
                or row.scenario not in scope or row.scenario in supplied):
            raise ValueError("unknown, malformed or duplicate scenario")
        _validate(row.outcome)
        supplied[row.scenario] = frozenset(
            f for f in FIELDS if getattr(row.outcome, f) != getattr(baseline, f))
    missing = frozenset(scope) - supplied.keys()
    changed = frozenset().union(*supplied.values())
    stable = frozenset() if missing else FIELDS - changed
    return StabilityReceipt(missing, tuple(sorted(supplied.items())), stable)
