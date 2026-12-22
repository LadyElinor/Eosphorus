"""Two equally weighted states and a supplied private-payoff comparison.

Support is a nonrepayable transfer; the action-specific premium is
paid in either state. This is not a real-world welfare estimate, a
guarantee valuation, an inference of intent, or a rescue warrant.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Action:
    good: int
    bad: int
    good_support: int
    bad_support: int
    fee: int

    def __post_init__(self) -> None:
        if any(type(v) is not int for v in
               (self.good, self.bad, self.good_support, self.bad_support, self.fee)):
            raise ValueError("all amounts must be exact integer units")
        if min(self.good_support, self.bad_support, self.fee) < 0:
            raise ValueError("support and fee must be nonnegative")

    def base_score(self) -> int:
        return self.good + self.bad

    def net_transfer_score(self) -> int:
        return self.good_support + self.bad_support - 2 * self.fee

    def supported_score(self) -> int:
        return self.base_score() + self.net_transfer_score()

    def good_receipt(self) -> tuple[int, int, int]:
        return self.good, self.good_support, self.fee


def reversal(safe: Action, risky: Action, *,
             comparable_basis: bool | None) -> bool | None:
    """Strict reversal of the pre-support ranking under the fixed model.

    A tie is not a strict reversal. Unknown or failed comparability
    prevents a conclusion; that does not establish no moral hazard.
    """
    if comparable_basis is not None and type(comparable_basis) is not bool:
        raise ValueError("comparability must be true, false or unknown")
    if not isinstance(safe, Action) or not isinstance(risky, Action):
        raise ValueError("both actions must be supplied")
    if comparable_basis is not True:
        return None
    return (risky.base_score() < safe.base_score()
            and safe.supported_score() < risky.supported_score())
