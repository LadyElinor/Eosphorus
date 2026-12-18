"""A small boundary between measurement and assessment.

The reports and values in this module are invented.  Passing these structural
checks does not validate a measurement, establish safety, or authorize action.
"""

from __future__ import annotations

from collections.abc import Mapping
from collections.abc import Sequence
import math


REQUIRED_MANIFEST = (
    "run_id",
    "git_sha",
    "package_version",
    "config_hash",
    "dependency_lock_hash",
    "data_hash",
)


def validate_report(report: Mapping[str, object]) -> tuple[str, ...]:
    """Return structural errors in a deliberately narrow report contract."""
    errors: list[str] = []
    manifest = report.get("manifest")
    if not isinstance(manifest, Mapping):
        errors.append("manifest_missing")
        manifest = {}
    for field in REQUIRED_MANIFEST:
        value = manifest.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"manifest.{field}")

    selection = report.get("primary_signal_selection")
    findings = report.get("findings")
    if not isinstance(selection, Mapping):
        errors.append("selection_missing")
        selection = {}
    if not isinstance(findings, Mapping):
        errors.append("findings_missing")
        findings = {}

    cap = selection.get("max_primary")
    signals = findings.get("primary_signals")
    if type(cap) is not int or cap < 0:
        errors.append("max_primary_invalid")
    if not isinstance(signals, list):
        errors.append("primary_signals_invalid")
        signals = []
    if type(cap) is int and cap >= 0 and len(signals) > cap:
        errors.append("primary_signal_cap_exceeded")

    for index, signal in enumerate(signals):
        if not isinstance(signal, Mapping):
            errors.append(f"signal.{index}.invalid")
            continue
        quality = signal.get("stats_quality")
        flags = quality.get("flags") if isinstance(quality, Mapping) else None
        if not isinstance(flags, list):
            errors.append(f"signal.{index}.humility_flags_missing")

    assessment = report.get("assessment")
    overall = assessment.get("overall") if isinstance(assessment, Mapping) else None
    category = overall.get("category") if isinstance(overall, Mapping) else None
    if category not in {"low", "moderate", "high", "unknown"}:
        errors.append("assessment_category_invalid")
    return tuple(errors)


def same_findings(left: Mapping[str, object], right: Mapping[str, object]) -> bool:
    """Compare measurement payloads without treating the assessment as data."""
    return left.get("findings") == right.get("findings")


def simulated_tier(signal: Mapping[str, object]) -> str:
    """Evidence presence earns only the local simulation tier.

    This does not authenticate a reference, test semantic fit, or establish
    field validity.
    """
    evidence = signal.get("evidence")
    return "validated-sim" if isinstance(evidence, list) and evidence else "unvalidated"


def inverted_good_score_risk(
    score: float | int | None, *, weight: float | int = 1.0
) -> float | None:
    """Invert an observed favorable score without inventing a measurement.

    ``None`` remains unknown.  An observed zero is therefore not routed through
    the same default as a missing value, and an observed one contributes zero
    risk.  This arithmetic boundary neither calibrates the score nor authorizes
    an assessment.
    """
    if score is None:
        return None
    if (
        isinstance(score, bool)
        or not isinstance(score, (int, float))
        or not math.isfinite(score)
        or not 0 <= score <= 1
    ):
        raise ValueError("score must be a finite number from zero through one")
    if (
        isinstance(weight, bool)
        or not isinstance(weight, (int, float))
        or not math.isfinite(weight)
        or weight < 0
    ):
        raise ValueError("weight must be a finite nonnegative number")
    return (1.0 - score) * weight


def observed_stability_rate(
    observations: Mapping[str, Sequence[str]],
) -> float | None:
    """Measure agreement with each case's first observed disposition.

    Every case needs at least one repeat to contribute a comparison.  If no
    repeat was observed, the result is unknown rather than a perfect score.
    This is a deterministic agreement calculation, not evidence of field
    reliability, independence, safety, or invariance under changed inputs.
    """
    comparisons = 0
    agreements = 0
    for dispositions in observations.values():
        if not isinstance(dispositions, Sequence) or isinstance(dispositions, (str, bytes)):
            raise ValueError("each case must contain a sequence of dispositions")
        if not dispositions:
            raise ValueError("each case must contain at least one observation")
        first = dispositions[0]
        for repeat in dispositions[1:]:
            comparisons += 1
            agreements += repeat == first
    return agreements / comparisons if comparisons else None
