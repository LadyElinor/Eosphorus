"""Descriptive matched-cell comparison; not a causal estimator.

Cell identities specify method (reference/candidate) and aid (absent/present).
Packet identity, rubric identity and charged budget are supplied commitments.
The aid is the intended input intervention, not a free unexplained corpus change.
"""
from dataclasses import dataclass
from collections.abc import Iterable


@dataclass(frozen=True)
class Cell:
    method: bool
    aid: bool
    packet: str
    rubric: str
    budget: int
    score: int


@dataclass(frozen=True)
class Contrasts:
    diagonal: int | None
    method_without_aid: int | None
    method_with_aid: int | None
    aid_reference: int | None
    aid_candidate: int | None
    interaction: int | None


def compare(cells: Iterable[Cell], score_max: int) -> Contrasts:
    """Retain unknown contrasts rather than silently filling absent cells.

    All observed cells must share the supplied nonempty base-packet and rubric
    identifiers and the same positive charged budget. The declared aid must
    be held fixed across methods at each aid level outside this checker.
    """
    if type(score_max) is not int or score_max <= 0:
        raise ValueError("positive integer score maximum required")
    observed: dict[tuple[bool, bool], int] = {}
    context = None
    for cell in cells:
        if type(cell.method) is not bool or type(cell.aid) is not bool:
            raise ValueError("cell levels must be Boolean")
        if (not isinstance(cell.packet, str) or not cell.packet.strip()
                or not isinstance(cell.rubric, str) or not cell.rubric.strip()
                or type(cell.budget) is not int or cell.budget <= 0
                or type(cell.score) is not int or not 0 <= cell.score <= score_max):
            raise ValueError("invalid cell context or score")
        key = cell.method, cell.aid
        binding = cell.packet, cell.rubric, cell.budget
        if context is None:
            context = binding
        elif binding != context:
            raise ValueError("base packet, rubric or budget differs")
        if key in observed:
            raise ValueError("duplicate cell; aggregate with a declared protocol first")
        observed[key] = cell.score

    def diff(after, before):
        if after not in observed or before not in observed:
            return None
        return observed[after] - observed[before]

    m0 = diff((True, False), (False, False))
    m1 = diff((True, True), (False, True))
    return Contrasts(
        diff((True, True), (False, False)), m0, m1,
        diff((False, True), (False, False)),
        diff((True, True), (True, False)),
        None if m0 is None or m1 is None else m1 - m0,
    )
