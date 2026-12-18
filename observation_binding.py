"""Structural checks for requested inputs and time-bound observations.

The examples are invented.  The module does not inspect a file, simulator,
metric or receipt.  It keeps supplied facts about the requested input,
actually applied input and observation time from being collapsed.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class InputReceipt:
    requested_input: str
    applied_input: str
    requested_available: bool
    fallback_used: bool
    applied_digest_bound: bool


def warrants_requested_input(receipt: InputReceipt) -> bool:
    """Whether supplied fields bind execution to the requested input."""
    return (
        bool(receipt.requested_input)
        and receipt.requested_available
        and not receipt.fallback_used
        and receipt.applied_input == receipt.requested_input
        and receipt.applied_digest_bound
    )


def observed_output(receipt: InputReceipt, operation: dict[str, int]) -> int | None:
    """Evaluate a supplied operation by applied input, never by its label."""
    return operation.get(receipt.applied_input)


@dataclass(frozen=True)
class MetricReceipt:
    observed_at: int
    target_at: int
    value: int
    unchanged_after_observation: bool

    def __post_init__(self) -> None:
        if self.observed_at < 0 or self.target_at < 0:
            raise ValueError("ticks must be nonnegative")


def warrants_target_value(receipt: MetricReceipt) -> bool:
    """Require a target-time sample or supplied evidence of no later change."""
    return (
        receipt.observed_at <= receipt.target_at
        and (
            receipt.observed_at == receipt.target_at
            or receipt.unchanged_after_observation
        )
    )


def examples() -> dict[str, bool]:
    exact = InputReceipt("corpus-a", "corpus-a", True, False, True)
    fallback = InputReceipt("corpus-a", "default", False, True, True)
    stale = MetricReceipt(10, 12, 7, False)
    stable = MetricReceipt(10, 12, 7, True)
    return {
        "exact_input": warrants_requested_input(exact),
        "fallback_input": warrants_requested_input(fallback),
        "stale_metric": warrants_target_value(stale),
        "stable_metric": warrants_target_value(stable),
    }


if __name__ == "__main__":
    print(examples())
