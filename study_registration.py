"""Keep study preparation, registration, execution, and result claims distinct.

Every field is supplied by the caller.  These checks do not authenticate a
timestamp, registration service, model call, ledger, or scientific analysis.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class StudyReceipt:
    protocol_ready: bool
    externally_timestamped: bool
    registration_id: str
    model_manifest_complete: bool
    expected_cells: int
    completed_cells: int
    noncompleted_cells: int
    real_model_calls: int
    analysis_finalized: bool

    def __post_init__(self) -> None:
        counts = (
            self.expected_cells,
            self.completed_cells,
            self.noncompleted_cells,
            self.real_model_calls,
        )
        if any(value < 0 for value in counts):
            raise ValueError("study counts cannot be negative")


def is_registered(receipt: StudyReceipt) -> bool:
    """Check the supplied act that binds a ready protocol to an external record."""

    return (
        receipt.protocol_ready
        and receipt.externally_timestamped
        and bool(receipt.registration_id.strip())
    )


def has_complete_ledger(receipt: StudyReceipt) -> bool:
    """Require every expected cell to be retained as completed or noncompleted."""

    return (
        receipt.expected_cells > 0
        and receipt.completed_cells + receipt.noncompleted_cells
        == receipt.expected_cells
    )


def is_executed_registered_matrix(receipt: StudyReceipt) -> bool:
    """Check a narrow supplied boundary for one complete registered matrix."""

    return (
        is_registered(receipt)
        and receipt.model_manifest_complete
        and receipt.real_model_calls > 0
        and has_complete_ledger(receipt)
    )


def supports_registered_result(receipt: StudyReceipt) -> bool:
    """Require a complete registered matrix and a finalized supplied analysis."""

    return is_executed_registered_matrix(receipt) and receipt.analysis_finalized

