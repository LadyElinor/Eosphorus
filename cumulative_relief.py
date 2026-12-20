"""Cumulative target accounting and scoped recognition of one receipt.

All quantities are supplied exact nonnegative integer units. The targets,
earlier credits and recognition warrants must be independently established.
This is not a payment system or an adjudication of entitlement.
"""
from collections.abc import Iterable
from dataclasses import dataclass


def _amount(value: int) -> bool:
    return type(value) is int and value >= 0


def _identity(value: str) -> bool:
    return isinstance(value, str) and bool(value) and value.strip() == value


@dataclass(frozen=True)
class Topup:
    claimant: str
    target: int
    prior: int
    additional: int
    excess: int


def plan_topups(rows: Iterable[tuple[str, int, int]]) -> tuple[Topup, ...]:
    """One row per claimant: supplied cumulative target and confirmed prior credit.

    Excess is reported, not silently treated as a negative disbursement.
    Targets may encode a common proportion, but this function does not
    decide the proportion, actual losses, rounding, priority or available funds.
    """
    seen = set()
    result = []
    for claimant, target, prior in rows:
        if not _identity(claimant) or claimant in seen:
            raise ValueError("claimants require distinct exact identifiers")
        if not _amount(target) or not _amount(prior):
            raise ValueError("expected nonnegative exact integer units")
        result.append(Topup(claimant, target, prior, max(0, target - prior),
                            max(0, prior - target)))
        seen.add(claimant)
    return tuple(result)


@dataclass(frozen=True)
class RecognizedReceipt:
    amount: int
    recognized_by: tuple[str, ...]


def recognize_one_receipt(amount: int, labels: Iterable[str]) -> RecognizedReceipt:
    """Record supplied warrants recognizing the whole same receipt.

    Labels describe reports or obligations expressly referring to that one
    transfer. Neither the number of labels nor their use creates a second
    transfer. This is NOT the disjoint allocation of a receipt to losses.
    """
    if not _amount(amount) or isinstance(labels, (str, bytes)):
        raise ValueError("expected an amount and a collection of scope labels")
    seen = set()
    result = []
    for label in labels:
        if not _identity(label) or label in seen:
            raise ValueError("scope labels require distinct exact identifiers")
        seen.add(label)
        result.append(label)
    return RecognizedReceipt(amount, tuple(result))
