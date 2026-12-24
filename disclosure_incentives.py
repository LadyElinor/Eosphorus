"""Exposed one-period cost comparison, not an empirical or authority model."""
from fractions import Fraction
from itertools import product


def compare(report_cost, hidden_benefit, discovered_cost, numerator, denominator):
    """Return the exact private-cost ordering under explicitly supplied inputs.

    None = unknown input; 'tie' supplies no basis to prefer either behavior.
    Costs are nonnegative integer units; probability is numerator/denominator.
    Neither ordering licenses concealment or establishes how anyone will act.
    """
    values = (report_cost, hidden_benefit, discovered_cost, numerator, denominator)
    if any(v is not None and (type(v) is not int or v < 0) for v in values):
        raise ValueError("expected nonnegative integer costs and probability terms")
    if denominator == 0 or (numerator is not None and denominator is not None
                            and numerator > denominator):
        raise ValueError("invalid probability")
    if any(v is None for v in values):
        return "unresolved"
    prompt_scaled = (report_cost + hidden_benefit) * denominator
    hidden_scaled = discovered_cost * numerator
    return ("prompt-correction-cheaper" if prompt_scaled < hidden_scaled
            else "concealment-cheaper" if prompt_scaled > hidden_scaled else "tie")


def exposed_grid():
    """Cross-check an exposed bounded grid against exact rational costs."""
    counts = {"prompt-correction-cheaper": 0, "concealment-cheaper": 0, "tie": 0}
    for r, b, d, den in product(range(5), range(5), range(9), range(1, 6)):
        for n in range(den + 1):
            hidden = Fraction(n, den) * d - b
            expected = ("prompt-correction-cheaper" if r < hidden
                        else "concealment-cheaper" if r > hidden else "tie")
            actual = compare(r, b, d, n, den)
            if actual != expected:
                raise AssertionError((r, b, d, n, den, actual, expected))
            counts[actual] += 1
    return counts


if __name__ == "__main__":
    print("EXPOSED SYNTHETIC GRID (not efficacy data):", exposed_grid())
