"""Keep rubric conformance separate from a validation warrant.

The fields are supplied observations.  This module does not authenticate an
evaluator, establish independence, or decide whether a scope is ethically
adequate.  It only prevents a clean internal comparison from silently
supplying those additional premises.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Evaluation:
    rubric_conforms: bool
    evidence_bound: bool
    independent_review: bool
    scope_fit: bool


def conformance_passed(evaluation: Evaluation) -> bool:
    return evaluation.rubric_conforms


def warranted_for_use(evaluation: Evaluation) -> bool:
    """A deliberately strict, local warrant for the modeled use."""
    return (
        conformance_passed(evaluation)
        and evaluation.evidence_bound
        and evaluation.independent_review
        and evaluation.scope_fit
    )


@dataclass(frozen=True)
class ControlGate:
    """One supplied validation population and reported pass threshold."""

    expected_controls: frozenset[str]
    counted_controls: frozenset[str]
    hit_controls: frozenset[str]
    minimum_hits: int

    def __post_init__(self) -> None:
        all_controls = (
            self.expected_controls | self.counted_controls | self.hit_controls
        )
        if any(not control.strip() for control in all_controls):
            raise ValueError("control identifiers must be nonblank")
        if self.minimum_hits < 0:
            raise ValueError("minimum_hits must be nonnegative")
        if not self.hit_controls <= self.counted_controls:
            raise ValueError("every reported hit must be in the counted population")


def reported_control_gate_passed(gate: ControlGate) -> bool:
    """Whether the supplied counted subset clears its supplied threshold."""

    return len(gate.hit_controls) >= gate.minimum_hits


def control_population_preserved(gate: ControlGate) -> bool:
    """Whether the counted controls are exactly the preregistered population."""

    return bool(gate.expected_controls) and gate.counted_controls == gate.expected_controls


def warranted_control_gate_passed(gate: ControlGate) -> bool:
    """A reported pass that keeps the expected control identities fixed."""

    return control_population_preserved(gate) and reported_control_gate_passed(gate)


def examples() -> dict[str, bool]:
    internal_only = Evaluation(True, True, False, True)
    externally_reviewed = Evaluation(True, True, True, True)
    out_of_scope = Evaluation(True, True, True, False)
    return {
        "internal_conformance": warranted_for_use(internal_only),
        "reviewed_and_scoped": warranted_for_use(externally_reviewed),
        "reviewed_out_of_scope": warranted_for_use(out_of_scope),
    }


if __name__ == "__main__":
    print(examples())
