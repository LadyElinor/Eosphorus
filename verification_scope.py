"""Small model of revision- and target-scoped verification receipts.

The data are invented.  Acceptance here checks supplied fields only; it does
not authenticate an artifact, invoke a proof kernel, or establish that the
formal target matches an institutional claim.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Receipt:
    revision: str
    target: str
    input_fingerprint: str
    artifact_digest: str
    built: bool
    replayed: bool


@dataclass(frozen=True)
class BuildRun:
    exit_code: int
    receipts: tuple[Receipt, ...]

    def __post_init__(self) -> None:
        if self.exit_code < 0:
            raise ValueError("exit code must be non-negative")


@dataclass(frozen=True)
class Timing:
    separate: int
    bundle: int

    def __post_init__(self) -> None:
        if self.separate < 0 or self.bundle < 0:
            raise ValueError("timings must be non-negative")


@dataclass(frozen=True)
class StudyReceipt:
    revision: str
    workload_fingerprint: str
    evaluator_material_digest: str
    inputs_frozen: bool
    evaluator_withheld: bool
    observations_executed: bool
    comparator_matched: bool


def accepts(
    receipt: Receipt,
    *,
    revision: str,
    target: str,
    fingerprint: str,
    artifact_digest: str,
) -> bool:
    """Apply a narrow structural gate to one supplied target receipt."""
    return (
        bool(receipt.revision)
        and receipt.revision == revision
        and receipt.target == target
        and receipt.input_fingerprint == fingerprint
        and bool(receipt.artifact_digest)
        and receipt.artifact_digest == artifact_digest
        and receipt.built
        and receipt.replayed
    )


def accepted_targets(
    run: BuildRun, *, revision: str, fingerprint: str, artifact_digests: dict[str, str]
) -> tuple[str, ...]:
    """Return exact targets accepted independently of the run's global exit."""
    return tuple(
        receipt.target
        for receipt in run.receipts
        if receipt.target in artifact_digests
        and accepts(
            receipt,
            revision=revision,
            target=receipt.target,
            fingerprint=fingerprint,
            artifact_digest=artifact_digests[receipt.target],
        )
    )


def warrants_study(
    receipt: StudyReceipt,
    *,
    revision: str,
    workload_fingerprint: str,
    evaluator_material_digest: str,
) -> bool:
    """Check supplied bindings needed for the narrow claim of a matched study.

    This does not authenticate the receipt, judge the measures, or establish
    independence.  In particular, fixture integrity is not evaluator blinding,
    and a planned slot is not an executed observation.
    """
    return (
        bool(receipt.revision)
        and receipt.revision == revision
        and receipt.workload_fingerprint == workload_fingerprint
        and bool(receipt.evaluator_material_digest)
        and receipt.evaluator_material_digest == evaluator_material_digest
        and receipt.inputs_frozen
        and receipt.evaluator_withheld
        and receipt.observations_executed
        and receipt.comparator_matched
    )


def bundle_faster(timing: Timing) -> bool:
    return timing.bundle < timing.separate


def examples() -> dict[str, object]:
    dependency = Receipt("7", "dependency-10", "inputs", "sha256:a", True, True)
    listed_only = Receipt("7", "service-20", "inputs", "sha256:b", True, False)
    interrupted = BuildRun(137, (dependency, listed_only))
    return {
        "accepted_after_interruption": accepted_targets(
            interrupted,
            revision="7",
            fingerprint="inputs",
            artifact_digests={"dependency-10": "sha256:a", "service-20": "sha256:b"},
        ),
        "dependency_verifies_service": accepts(
            dependency,
            revision="7",
            target="service-20",
            fingerprint="inputs",
            artifact_digest="sha256:a",
        ),
        "cold_bundle_faster": bundle_faster(Timing(1884, 620)),
        "incremental_bundle_faster": bundle_faster(Timing(818, 939)),
    }


if __name__ == "__main__":
    print(examples())
