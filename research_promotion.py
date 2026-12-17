"""A bounded distinction between an internal gate and physical support.

All fields are supplied.  Passing these predicates does not authenticate a
receipt, validate a model, or establish a physical fact.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ProbeReceipt:
    revision: str
    scope: str
    metric: str
    comparator: str
    inputs_frozen: bool
    required_gates_passed: bool
    model_valid_in_scope: bool
    empirical_observation: bool
    independent_replication: bool


def internally_promotable(
    receipt: ProbeReceipt,
    *,
    revision: str,
    scope: str,
    metric: str,
    comparator: str,
) -> bool:
    """Check the narrow, supplied conditions for one internal research gate."""
    return (
        bool(receipt.revision)
        and receipt.revision == revision
        and receipt.scope == scope
        and receipt.metric == metric
        and receipt.comparator == comparator
        and receipt.inputs_frozen
        and receipt.required_gates_passed
    )


def supports_physical_claim(
    receipt: ProbeReceipt,
    *,
    revision: str,
    scope: str,
    metric: str,
    comparator: str,
) -> bool:
    """Add three necessary supplied fields; do not treat them as sufficient truth.

    This is intentionally stronger than the internal gate and intentionally
    weaker than a real scientific validation protocol.
    """
    return (
        internally_promotable(
            receipt,
            revision=revision,
            scope=scope,
            metric=metric,
            comparator=comparator,
        )
        and receipt.model_valid_in_scope
        and receipt.empirical_observation
        and receipt.independent_replication
    )


def examples() -> dict[str, bool]:
    local_toy = ProbeReceipt(
        "r7", "core-toy", "spread", "matched-solver", True, True, True, False, False
    )
    failed_null = ProbeReceipt(
        "r7", "core-toy", "spread", "matched-solver", True, False, True, False, False
    )
    args = dict(revision="r7", scope="core-toy", metric="spread", comparator="matched-solver")
    return {
        "local_toy_internal": internally_promotable(local_toy, **args),
        "local_toy_physical": supports_physical_claim(local_toy, **args),
        "failed_null_internal": internally_promotable(failed_null, **args),
    }


if __name__ == "__main__":
    print(examples())
