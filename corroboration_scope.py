"""A finite model for corroboration, selectors and authority states.

The model verifies no real file, claim, identity or grant.  It records three
boundaries that a verifier must not erase: an independent observation may be
irrelevant to the claim; a proposer-controlled selector needs both current
authority and independent validation before it receives high confidence; and
an unverifiable or scope-limited result cannot silently become authorization.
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
    print("corroboration-scope checks passed")
