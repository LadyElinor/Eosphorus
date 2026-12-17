"""A narrow gate for an already-produced comparison report.

The gate does not decide whether a baseline is true, independent, complete or
fit for a proposed use.  It only refuses to turn process completion into a
clean comparison when mismatches were reported.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ComparisonReport:
    mismatches: int
    exit_code: int

    def __post_init__(self) -> None:
        if self.mismatches < 0 or self.exit_code < 0:
            raise ValueError("counts and exit codes must be non-negative")


def process_succeeded(report: ComparisonReport) -> bool:
    return report.exit_code == 0


def comparisons_clean(report: ComparisonReport) -> bool:
    return report.mismatches == 0


def gate_open(report: ComparisonReport) -> bool:
    """Require both execution success and no reported mismatch."""
    return process_succeeded(report) and comparisons_clean(report)


def examples() -> dict[str, bool]:
    return {
        "clean_success": gate_open(ComparisonReport(0, 0)),
        "green_mismatch": gate_open(ComparisonReport(1, 0)),
        "failed_process": gate_open(ComparisonReport(0, 1)),
    }


if __name__ == "__main__":
    print(examples())
