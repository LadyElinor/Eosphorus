"""Finite controls for asking whether a reported parameter changed a run.

The model is deliberately narrow.  It can reject a contrast when only a label
changed.  It cannot establish that a chosen intervention is scientifically
meaningful, that an output is valid, or that an observed difference is causal
outside the matched fields represented here.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ParameterRun:
    revision: str
    input_value: int
    applied_delta: int
    reported_scale: int

    def __post_init__(self) -> None:
        if not self.revision:
            raise ValueError("revision must be nonempty")
        if self.reported_scale <= 0:
            raise ValueError("reported_scale must be positive")

    @property
    def output_value(self) -> int:
        """The only state transition in this finite model."""
        return self.input_value + self.applied_delta

    @property
    def displayed_ratio(self) -> float:
        """A report label; it is not an input to ``output_value``."""
        return self.applied_delta / self.reported_scale


def matched_parameter_contrast(left: ParameterRun, right: ParameterRun) -> bool:
    """Require the applied value, not merely its display, to change.

    The predicate also holds revision and modeled input fixed.  Passing it is a
    bookkeeping condition for this example, not a sufficient causal design.
    """

    return (
        left.revision == right.revision
        and left.input_value == right.input_value
        and left.applied_delta != right.applied_delta
        and left.output_value != right.output_value
    )


def label_only_change(left: ParameterRun, right: ParameterRun) -> bool:
    """Recognize a changed report scale with an unchanged transition."""

    return (
        left.revision == right.revision
        and left.input_value == right.input_value
        and left.applied_delta == right.applied_delta
        and left.output_value == right.output_value
        and left.reported_scale != right.reported_scale
    )


def examples() -> dict[str, bool]:
    baseline = ParameterRun("r1", 10, 1, 1_000_000)
    relabelled = ParameterRun("r1", 10, 1, 10_000)
    intervened = ParameterRun("r1", 10, 3, 1_000_000)
    return {
        "relabelled_is_label_only": label_only_change(baseline, relabelled),
        "relabelled_is_contrast": matched_parameter_contrast(baseline, relabelled),
        "applied_change_is_contrast": matched_parameter_contrast(baseline, intervened),
    }


if __name__ == "__main__":
    print(examples())
