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
