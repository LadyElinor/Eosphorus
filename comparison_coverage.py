"""Exact signed amounts on an independently supplied comparison roster."""
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Coverage:
    agreed: tuple[str, ...]
    disagreed: tuple[str, ...]
    missing: tuple[str, ...]

    @property
    def required(self) -> int:
        return len(self.agreed) + len(self.disagreed) + len(self.missing)

    @property
    def compared(self) -> int:
        return len(self.agreed) + len(self.disagreed)

    @property
    def fully_agrees(self) -> bool:
        return not (self.disagreed or self.missing)


def audit(required: Iterable[str],
          rows: Iterable[tuple[str, int | None, int | None]]) -> Coverage:
    """One result per required key; absent rows/values are missing.

    Duplicate or out-of-roster input is rejected, not overwritten.
    Callers must establish the required roster, units and reference scope.
    """
    keys = tuple(required)
    if any(not isinstance(k, str) or not k for k in keys):
        raise ValueError("required keys must be nonempty strings")
    if len(set(keys)) != len(keys):
        raise ValueError("duplicate required key")
    expected = set(keys)
    values = {}
    for key, left, right in rows:
        if key not in expected or key in values:
            raise ValueError("unexpected or duplicate comparison key")
        if any(v is not None and type(v) is not int for v in (left, right)):
            raise ValueError("amounts must be exact integers or missing")
        values[key] = left, right
    agreed, disagreed, missing = [], [], []
    for key in keys:
        left, right = values.get(key, (None, None))
        if left is None or right is None:
            missing.append(key)
        elif left == right:
            agreed.append(key)
        else:
            disagreed.append(key)
    return Coverage(tuple(agreed), tuple(disagreed), tuple(missing))
