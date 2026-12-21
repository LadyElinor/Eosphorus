"""Keep relative rank, peer-roster changes and supplied score changes distinct."""
from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class RankComparison:
    before_rank: int
    after_rank: int
    before_common_rank: int
    after_common_rank: int
    entered: frozenset[str]
    exited: frozenset[str]
    # None means there is no supplied common measurement basis.
    score_change: int | None


def _validate(scores: Mapping[str, int]) -> None:
    for key, value in scores.items():
        if not isinstance(key, str) or not key.strip():
            raise ValueError("exact peer keys must be nonblank strings")
        if type(value) is not int:
            raise TypeError("scores must be exact integers, not booleans or floats")


def _rank(subject: str, scores: Mapping[str, int], roster: set[str]) -> int:
    # Competition ranking: ties share rank, no hidden tie-break.
    return 1 + sum(scores[peer] > scores[subject] for peer in roster)


def compare(subject: str, before: Mapping[str, int], after: Mapping[str, int],
            *, comparable_score_basis: bool = False) -> RankComparison:
    """Report whole-snapshot and common-cohort competition ranks.

    No missing subject is filled with zero. A matching roster does not
    certify a matching method, score scale, edge set or causal explanation.
    The common-cohort ranks reuse the supplied scores: they do not rerun a
    graph metric on the induced subgraph.
    """
    _validate(before)
    _validate(after)
    if type(comparable_score_basis) is not bool:
        raise TypeError("comparable_score_basis must be a boolean")
    if subject not in before or subject not in after:
        raise ValueError("subject requires a score in both snapshots")
    b, a = set(before), set(after)
    common = b & a
    return RankComparison(
        _rank(subject, before, b), _rank(subject, after, a),
        _rank(subject, before, common), _rank(subject, after, common),
        frozenset(a - b), frozenset(b - a),
        after[subject] - before[subject] if comparable_score_basis else None,
    )
