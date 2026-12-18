"""Check whether a hidden score is determined by the supplied public view.

This module does not reveal a hidden evaluator or decide whether a public
criterion is substantively adequate.  It finds only the elementary conflict
in which candidates with the same supplied public facts receive opposite
hidden scores.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class CandidateReceipt:
    label: str
    public_facts: tuple[str, ...]
    hidden_pass: bool

    def __post_init__(self) -> None:
        if not self.label.strip():
            raise ValueError("candidate label cannot be blank")


@dataclass(frozen=True)
class ScoreAmbiguity:
    public_facts: tuple[str, ...]
    passing_labels: tuple[str, ...]
    failing_labels: tuple[str, ...]


def find_score_ambiguities(
    candidates: Iterable[CandidateReceipt],
) -> tuple[ScoreAmbiguity, ...]:
    """Return public-equivalence classes containing both hidden outcomes."""

    groups: dict[tuple[str, ...], dict[bool, list[str]]] = {}
    for candidate in candidates:
        outcomes = groups.setdefault(candidate.public_facts, {True: [], False: []})
        outcomes[candidate.hidden_pass].append(candidate.label)

    return tuple(
        ScoreAmbiguity(facts, tuple(outcomes[True]), tuple(outcomes[False]))
        for facts, outcomes in groups.items()
        if outcomes[True] and outcomes[False]
    )


def score_is_determined_by_public_view(
    candidates: Iterable[CandidateReceipt],
) -> bool:
    """Test determinacy over the supplied, necessarily bounded candidates."""

    return not find_score_ambiguities(candidates)
