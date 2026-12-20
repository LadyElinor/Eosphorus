# Execution boundary

`ExecutionBoundary.lean` separates a proposed operation from the operation and
effect observed at an execution boundary.

| Declaration | Bounded result |
| --- | --- |
| `exact_mediated_effect_warrants` | An exact operation can be warranted when the model is supplied matching proposal, actual operation, permission, authenticated mediator, observed effect and response binding. |
| `proposal_alone_is_not_execution` | Approval and an authenticated mediator do not turn a proposal with no actual operation into an effect. |
| `authentication_without_effect_is_insufficient` | Authentication alone does not show that an operation took effect. |
| `actual_mismatch_blocks` | A changed tool, arguments, destination, capability or policy version blocks transfer. |
| `ephemeral_acceptance_is_not_freshness` | A nonce accepted without durable state does not establish cross-restart freshness. |
| `freshness_requires_durability` | Durability is a premise of the modeled freshness warrant. |
| `persistence_does_not_upgrade` | Repetition or storage does not silently promote provenance. |
| `completed_placeholder_is_not_execution` | A terminal status can be true while operation, effect and output binding are false. |
| `completed_observed_bound_run_can_warrant_execution` | Completion can satisfy the narrow modeled warrant when the independent execution premises are also supplied. |

These are implications over supplied values. The model does not execute a
tool, authenticate a mediator, observe a network or prove that a response
digest describes the world. A compromised mediator can supply false premises.
An external execution plane is therefore an evidence source and control
boundary, not an oracle.

`CompletionReceipt` is deliberately smaller than the operation receipt. It
formalizes only the refusal to infer execution from a terminal Boolean. It
does not identify an engine, validate a trace or establish that an observed
effect came from the named operation.

## Occurrence boundary (ATTEMPT-BINDING-001)

The description-level warrant does not encode the occurrence of an
operation. `Attempt` names a request and retry within a stipulated
canonical scope. `WarrantsAttempt` requires the exact occurrence,
verified receipt-to-occurrence binding and the existing description
warrant. The six additional results show projection to the description
warrant, rejection of unverified binding and distinct request/attempt
identities, a positive exact witness, and the same-description retry
counterexample. `warrants_attempt` in Python mirrors the distinction,
rejecting an unchecked relabeling and still requiring observed effect.

Neither model establishes that IDs were unique or honestly assigned,
authenticates an actual receipt, decides whether a fresh action is
required, or grants authority to execute again. No refinement claim.
