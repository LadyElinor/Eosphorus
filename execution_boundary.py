"""A small model of the boundary between an approved proposal and an effect.

The model does not execute tools, authenticate mediators, or inspect networks.
It makes the premises of an execution claim explicit so tests can remove them.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from enum import Enum


class Disposition(Enum):
    ALLOW = "allow"
    DENY = "deny"
    REDACT = "redact"
    QUARANTINE = "quarantine"


@dataclass(frozen=True)
class Operation:
    tool_digest: str
    arguments_digest: str
    destination: str
    capability: str
    policy_version: str


def operation_digest(operation: Operation) -> str:
    body = json.dumps(
        operation.__dict__, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(body).hexdigest()


@dataclass(frozen=True)
class ExecutionReceipt:
    proposal_digest: str
    actual: Operation | None
    disposition: Disposition
    mediator_authenticated: bool
    effect_observed: bool
    response_digest: str | None


def warrants_execution(receipt: ExecutionReceipt, proposal: Operation) -> bool:
    """Warrant an observed operation with this exact description.

    The description does not identify a particular request or retry. Use
    warrants_attempt for attribution to a particular occurrence.
    """

    return (
        receipt.proposal_digest == operation_digest(proposal)
        and receipt.actual == proposal
        and receipt.disposition is Disposition.ALLOW
        and receipt.mediator_authenticated
        and receipt.effect_observed
        and bool(receipt.response_digest)
    )


@dataclass(frozen=True)
class FreshnessReceipt:
    nonce_accepted: bool
    authoritative_state: bool
    durable_across_restart: bool


def warrants_freshness(receipt: FreshnessReceipt) -> bool:
    """A local nonce answer is not an authoritative cross-restart freshness proof."""

    return (
        receipt.nonce_accepted
        and receipt.authoritative_state
        and receipt.durable_across_restart
    )


@dataclass(frozen=True)
class CompletionReceipt:
    """Keep a terminal status separate from execution and observed effect."""

    completed: bool
    operation_performed: bool
    effect_observed: bool
    output_bound: bool


def completion_warrants_execution(receipt: CompletionReceipt) -> bool:
    """Completion is sufficient only with the other supplied execution facts."""

    return (
        receipt.completed
        and receipt.operation_performed
        and receipt.effect_observed
        and receipt.output_bound
    )


def persisted_trust_class(original: str, copies: int) -> str:
    """Copying a record does not silently promote its provenance."""

    if copies < 0:
        raise ValueError("copies must be nonnegative")
    return original


@dataclass(frozen=True)
class Attempt:
    """Canonical request and retry identifiers supplied by the caller."""

    request_id: str
    attempt_id: str
    operation: Operation

    def __post_init__(self) -> None:
        if any(not isinstance(s, str) or not s.strip()
               for s in (self.request_id, self.attempt_id)):
            raise ValueError("request and attempt identities must be supplied")
        if not isinstance(self.operation, Operation):
            raise ValueError("operation description required")


@dataclass(frozen=True)
class AttemptReceipt:
    observed: Attempt
    execution: ExecutionReceipt
    binding_verified: bool


def warrants_attempt(receipt: AttemptReceipt, target: Attempt) -> bool:
    """Require externally verified receipt-to-occurrence binding.

    IDs must name actual non-reused occasions within the stipulated scope,
    not arbitrary labels added by a recorder. Verification is a premise;
    this check does not authenticate a log, issue a fresh authorization,
    prove uniqueness across restarts or determine real-world delivery.
    """
    return (
        receipt.binding_verified is True
        and receipt.observed == target
        and warrants_execution(receipt.execution, target.operation)
    )
