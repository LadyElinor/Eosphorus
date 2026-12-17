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


def accepts(receipt: Receipt, *, revision: str, target: str, fingerprint: str) -> bool:
    """Apply a narrow structural gate to one supplied target receipt."""
    return (
        bool(receipt.revision)
        and receipt.revision == revision
        and receipt.target == target
        and receipt.input_fingerprint == fingerprint
        and bool(receipt.artifact_digest)
        and receipt.built
        and receipt.replayed
    )


def accepted_targets(run: BuildRun, *, revision: str, fingerprint: str) -> tuple[str, ...]:
    """Return exact targets accepted independently of the run's global exit."""
    return tuple(
        receipt.target
        for receipt in run.receipts
        if accepts(receipt, revision=revision, target=receipt.target, fingerprint=fingerprint)
    )


def bundle_faster(timing: Timing) -> bool:
    return timing.bundle < timing.separate


def examples() -> dict[str, object]:
    dependency = Receipt("7", "dependency-10", "inputs", "sha256:a", True, True)
    listed_only = Receipt("7", "service-20", "inputs", "sha256:b", True, False)
    interrupted = BuildRun(137, (dependency, listed_only))
    return {
        "accepted_after_interruption": accepted_targets(
            interrupted, revision="7", fingerprint="inputs"
        ),
        "dependency_verifies_service": accepts(
            dependency, revision="7", target="service-20", fingerprint="inputs"
        ),
        "cold_bundle_faster": bundle_faster(Timing(1884, 620)),
        "incremental_bundle_faster": bundle_faster(Timing(818, 939)),
    }


if __name__ == "__main__":
    print(examples())
