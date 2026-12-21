"""Conditional accounting of observed co-financing and counterfactual bounds.

Amounts are nonnegative integers in one declared common unit, population,
measurement basis and horizon. Neither the records nor the arithmetic
authenticate the baseline assumptions or identify a causal effect.
"""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Additionality:
    observed_ratio: Fraction
    effect_bounds: tuple[int, int] | None
    effect_ratio_bounds: tuple[Fraction, Fraction] | None


def compare(public: int, observed: int,
            without: tuple[int, int] | None = None) -> Additionality:
    """Subtract a *supplied* interval for the no-program private amount.

    None denotes an unresolved counterfactual, not a zero baseline.
    Negative net effects are preserved; these are conditional endpoints,
    not estimates, confidence intervals, proofs of causation or returns.
    """
    if type(public) is not int or public <= 0:
        raise ValueError("positive integer public amount required")
    if type(observed) is not int or observed < 0:
        raise ValueError("nonnegative integer private amount required")
    ratio = Fraction(observed, public)
    if without is None:
        return Additionality(ratio, None, None)
    if not isinstance(without, tuple) or len(without) != 2:
        raise ValueError("expected a two-endpoint baseline interval")
    low, high = without
    if (type(low) is not int or type(high) is not int
            or not 0 <= low <= high):
        raise ValueError("ordered nonnegative integer baseline required")
    bounds = observed - high, observed - low
    return Additionality(ratio, bounds, tuple(Fraction(x, public) for x in bounds))
