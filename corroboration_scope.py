"""A finite model for corroboration, selectors and authority states.

The model verifies no real file, claim, identity or grant.  It records three
boundaries that a verifier must not erase: an independent observation may be
irrelevant to the claim; a proposer-controlled selector needs both current
authority and independent validation before it receives high confidence; and
an unverifiable or scope-limited result cannot silently become authorization.
It also refuses to turn missing lineage into positive independence, a missing
confidence bound into satisfaction of a quantitative threshold, payload
integrity into a receipt for an unbound proposition, or a bare confirmation
into approval for an unbound act.  A declared verifier role likewise remains
a label until the supplied production boundary shows the separations required
by the local gate.
"""

from dataclasses import dataclass
from enum import Enum


class ClaimKind(str, Enum):
    EXISTS = "exists"
    CONTENT = "content"
    CHANGED = "changed"


@dataclass(frozen=True)
class Claim:
    target: str
    revision: str
    kind: ClaimKind


@dataclass(frozen=True)
class Evidence:
    observation: Claim
    independently_observed: bool


def supports(evidence: Evidence, claim: Claim) -> bool:
    """Require an exact target, revision and proposition kind.

    A richer system may implement defended inference rules.  This deliberately
    narrow model refuses to infer content or change from mere path existence.
    """

    return evidence.observation == claim


def corroborates(evidence: Evidence, claim: Claim) -> bool:
    """Corroboration requires both independence and proposition fit."""

    return evidence.independently_observed and supports(evidence, claim)


@dataclass(frozen=True)
class LineageAssessment:
    external_independence_witness: bool
    no_detected_overlap: bool


def warrants_independence(assessment: LineageAssessment) -> bool:
    """Require a positive witness as well as no detected shared lineage.

    A false result says only that positive independence credit is unwarranted;
    it does not establish that the sources are dependent.
    """

    return (
        assessment.external_independence_witness
        and assessment.no_detected_overlap
    )


@dataclass(frozen=True)
class VerifierSeparation:
    """A deliberately demanding local gate for an independent-verifier claim.

    These fields are supplied observations, not discoveries of this model.
    Another application may defend a different separation rule. Merely
    declaring the role does not fill any of the other fields.
    """

    role_declared: bool
    distinct_operator: bool
    distinct_trust_root: bool
    independent_evidence_path: bool


def warrants_declared_verifier_independence(
    separation: VerifierSeparation,
) -> bool:
    """Require the declared role and every separation named by this gate."""

    return (
        separation.role_declared
        and separation.distinct_operator
        and separation.distinct_trust_root
        and separation.independent_evidence_path
    )


@dataclass(frozen=True)
class ReceiptBinding:
    """Fields needed before an intact payload can warrant a transfer.

    ``payload_bound`` may come from a hash or signature check. The other
    fields are separate premises: the receipt must identify the proposition it
    answers and the run, case or decision context in which the answer belongs.
    This model does not perform any cryptographic or provenance check itself.
    """

    payload_bound: bool
    proposition_bound: bool
    context_bound: bool


def warrants_receipt_transfer(binding: ReceiptBinding) -> bool:
    """Require integrity, proposition fit and context binding together."""

    return (
        binding.payload_bound
        and binding.proposition_bound
        and binding.context_bound
    )


@dataclass(frozen=True)
class ApprovalBinding:
    """A confirmation and the three relations needed to fit it to an act."""

    confirmed: bool
    gate_bound: bool
    action_bound: bool
    target_bound: bool


def warrants_action_approval(binding: ApprovalBinding) -> bool:
    """A confirmed Boolean alone does not identify what was approved."""

    return (
        binding.confirmed
        and binding.gate_bound
        and binding.action_bound
        and binding.target_bound
    )


def quantitative_threshold_warrant(
    *, validated: bool, lower_bound: float | None, threshold: float
) -> bool:
    """Test a quantitative gate without inventing an absent lower bound.

    This model says nothing about a separately authorized nonquantitative
    precautionary rule.
    """

    if not 0.0 <= threshold <= 1.0:
        raise ValueError("threshold must lie in [0, 1]")
    if lower_bound is not None and not 0.0 <= lower_bound <= 1.0:
        raise ValueError("lower_bound must lie in [0, 1]")
    return validated and lower_bound is not None and lower_bound >= threshold


@dataclass(frozen=True)
class SelectorAssessment:
    proposer_controlled: bool
    current_selector_authority: bool
    independently_validated: bool


def warrants_high_confidence(assessment: SelectorAssessment) -> bool:
    """Validation is required; proposer control additionally requires authority."""

    return assessment.independently_validated and (
        not assessment.proposer_controlled
        or assessment.current_selector_authority
    )


class Effect(str, Enum):
    PASS = "pass"
    REVIEW = "review"
    BLOCK = "block"
    UNVERIFIABLE = "unverifiable"


def effective_effect(reported: Effect, *, has_scope_limit: bool) -> Effect:
    """A scope-limited pass remains reviewable rather than becoming PASS."""

    if reported is Effect.PASS and has_scope_limit:
        return Effect.REVIEW
    return reported


def warrants_authorized(effect: Effect, *, authority_resolved: bool) -> bool:
    """Only a passing result with resolved authority warrants this label."""

    return effect is Effect.PASS and authority_resolved


if __name__ == "__main__":
    existence = Claim("README.md", "r1", ClaimKind.EXISTS)
    changed = Claim("README.md", "r1", ClaimKind.CHANGED)
    local_check = Evidence(existence, independently_observed=True)
    assert corroborates(local_check, existence)
    assert not corroborates(local_check, changed)
    assert effective_effect(Effect.PASS, has_scope_limit=True) is Effect.REVIEW
    assert not warrants_independence(LineageAssessment(False, True))
    assert not warrants_declared_verifier_independence(
        VerifierSeparation(True, False, False, False)
    )
    assert not quantitative_threshold_warrant(
        validated=True, lower_bound=None, threshold=0.8
    )
    assert not warrants_receipt_transfer(ReceiptBinding(True, True, False))
    assert not warrants_action_approval(ApprovalBinding(True, False, False, False))
    print("corroboration-scope checks passed")
