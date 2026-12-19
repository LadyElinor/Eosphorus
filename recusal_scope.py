"""Conditional check for a specified recusal rule.

One matter, revision and effective window. Stage and controller identities,
required decisive stages, verification, and inventory completeness are
supplied assessments. Affiliation alone is not evidence of control.
A true result is not a general warrant to decide or a finding of fairness.
"""
from dataclasses import dataclass


def _id(value):
    if type(value) is not int or value < 0:
        raise ValueError("expected nonnegative exact integer")


@dataclass(frozen=True)
class StageRecord:
    stage: int
    signer: int
    controllers: tuple[int, ...]
    verified: bool

    def __post_init__(self):
        if type(self.controllers) is not tuple or type(self.verified) is not bool:
            raise ValueError("controllers must be a tuple; verified must be Boolean")
        for value in (self.stage, self.signer, *self.controllers):
            _id(value)


def cleared(inventory_checked, required, barred, rows):
    """Check only the supplied decisive stages and excluded controllers."""
    if type(inventory_checked) is not bool:
        raise ValueError("inventory_checked must be Boolean")
    required, barred, rows = tuple(required), tuple(barred), tuple(rows)
    for value in (*required, *barred):
        _id(value)
    if any(type(row) is not StageRecord for row in rows):
        raise ValueError("expected stage records")
    return (inventory_checked
            and all(r.stage in required and r.signer not in barred
                    and r.verified and not set(r.controllers).intersection(barred)
                    for r in rows)
            and set(required) <= {r.stage for r in rows})


def signing_summary(rows):
    """A deliberately lossy public projection; not the recusal assessment."""
    return tuple((r.stage, r.signer, r.verified) for r in rows)
