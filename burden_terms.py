"""Compare three dimensions of a stipulated, single obligation.

Amounts are in common integer units at one cutoff. The cash required now
is assumed to be credited against the face amount if paid. This is not
a model of bail law, actual payment, forfeiture or total welfare.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Terms:
    face: int | None
    required_cash: int | None
    monitoring_required: bool | None

    def __post_init__(self):
        for value in (self.face, self.required_cash):
            if value is not None and (type(value) is not int or value < 0):
                raise ValueError("known amounts must be nonnegative integers")
        if (self.face is not None and self.required_cash is not None
                and self.required_cash > self.face):
            raise ValueError("required credited cash exceeds face amount")
        if (self.monitoring_required is not None
                and type(self.monitoring_required) is not bool):
            raise ValueError("monitoring must be true, false or unknown")

    @property
    def conditional_remainder(self) -> int | None:
        if self.face is None or self.required_cash is None:
            return None
        return self.face - self.required_cash

    def dimensions(self) -> tuple[int | None, int | None, bool | None]:
        """Keep the cash requirement, conditional remainder and condition distinct."""
        return self.required_cash, self.conditional_remainder, self.monitoring_required


def same_known_cash(a: Terms, b: Terms) -> bool | None:
    """Unknown is neither equality nor inequality."""
    if a.required_cash is None or b.required_cash is None:
        return None
    return a.required_cash == b.required_cash
