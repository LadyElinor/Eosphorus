"""Bounded temporal release model. Field metadata is supplied, not authenticated."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Field:
    name: str
    value: str
    available_at: int | None


def release(fields: tuple[Field, ...], cutoff: int) -> tuple[Field, ...]:
    """Project reviewed scalar fields; unknown availability stays out."""
    return tuple(f for f in fields
                 if f.available_at is not None and f.available_at <= cutoff)


def packet(record_available_at: int, fields: tuple[Field, ...],
           cutoff: int) -> tuple[Field, ...]:
    """Access to a record need not authorize release of its later annotations."""
    return release(fields, cutoff) if record_available_at <= cutoff else ()


def outer_only(record_available_at: int, fields: tuple[Field, ...],
               cutoff: int) -> tuple[Field, ...]:
    """Counterexample: a dated envelope can carry a later answer."""
    return fields if record_available_at <= cutoff else ()
