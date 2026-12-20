"""One confirmed receipt; allocate only independently warranted credits.

Credits are a disjoint partition, not overlapping recognition of the
same receipt under distinct instruments.

The result is the amount not reconciled by the supplied allocations, not
a legal finding that the amount remains due. All units must be comparable.
"""


def unreconciled_amounts(
    received: int, dues: tuple[int, ...], credits: tuple[int, ...]
) -> tuple[int, ...]:
    """Check a proposed disjoint allocation of a single receipt to duties."""
    if len(dues) != len(credits):
        raise ValueError("each duty needs its own explicit credit")
    if any(type(n) is not int or n < 0 for n in (received, *dues, *credits)):
        raise ValueError("expected nonnegative exact integer amounts")
    if any(credit > due for due, credit in zip(dues, credits)):
        raise ValueError("credit exceeds specified duty")
    if sum(credits) > received:
        raise ValueError("credits exceed the single receipt")
    return tuple(due - credit for due, credit in zip(dues, credits))
