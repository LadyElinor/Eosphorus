"""Separate ordering, score identity, and threshold decisions on matched IDs.

These comparisons accept supplied integer scores. They neither authenticate
the scores nor warrant the underlying threshold or its institutional use.
"""

from dataclasses import dataclass
from itertools import combinations


@dataclass(frozen=True)
class ScoreComparison:
    order_agrees: bool
    scores_agree: bool
    eligibility_agrees: bool
    first_eligible: frozenset[str]
    second_eligible: frozenset[str]


def compare_scores(first: dict[str, int], second: dict[str, int],
                   threshold: int) -> ScoreComparison:
    """Compare the same nonempty population; preserve tied ranks."""
    if not first or first.keys() != second.keys():
        raise ValueError("a nonempty matched candidate population is required")
    if any(type(v) is not int for v in (*first.values(), *second.values(), threshold)):
        raise ValueError("scores and threshold must be integers")
    order = all(
        (first[a] <= first[b]) == (second[a] <= second[b])
        and (first[b] <= first[a]) == (second[b] <= second[a])
        for a, b in combinations(first, 2)
    )
    eligible_a = frozenset(k for k, v in first.items() if v >= threshold)
    eligible_b = frozenset(k for k, v in second.items() if v >= threshold)
    return ScoreComparison(order, first == second, eligible_a == eligible_b,
                           eligible_a, eligible_b)


def scope_agreement(output: frozenset[str], effective: frozenset[str],
                    intended: frozenset[str]) -> tuple[bool, bool, bool]:
    """Report effective-result containment, scope binding, actual containment.

    Sets are supplied explicitly. An empty set is not an unrestricted query.
    This is not an authorization engine or a test of source retrieval code.
    """
    return output <= effective, effective <= intended, output <= intended


if __name__ == "__main__":
    print(compare_scores({"first": 82, "second": 76},
                         {"first": 72, "second": 66}, 80))
