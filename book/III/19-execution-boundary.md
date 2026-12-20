# XIX · What crossed the boundary?

> A warranted intention is not yet a witnessed effect.

The council approved one notice to Mara. The record was unusually exact: one
connector, one destination, one argument set, one temporary capability and one
policy revision. The planning system reported success.

The notice was never sent. The delivery service had been unavailable all
morning.

This is an invented variation. It identifies a missing premise rather than an
actual event. Governance can improve the reasons for an action while leaving
the last mile untouched. A well-formed proposal proves what was proposed. An
approval proves what an identified authority allowed, within the limits of the
approval record. Neither proves what a tool actually did.

“Completed” has the same limit. A driver can complete a placeholder branch,
write a terminal row and exit normally without running the operation named by
the surrounding report. Completion answers whether that branch terminated. An
execution warrant additionally needs evidence that the operation was
performed, that its effect was observed and that the output is bound to that
effect.

## Keep three receipts apart

| Record | Narrow question it can answer |
| --- | --- |
| Agent or planner receipt | What operation did the reasoning process propose or claim? |
| Approval receipt | What bound act did the recorded authority permit? |
| Execution-boundary receipt | What tool, arguments, capability, destination, disposition, response and effect crossed the mediated boundary? |

The third record should commit to the first two. A display name is not an
immutable tool identity. “Repository access” is not an operation scope.
“Approved earlier” is not a reusable capability. The operation can change when
an adapter normalizes arguments, follows a redirect, substitutes a credential
or selects a destination. Record the final operation, not only the intention
that entered the queue.

This does not make a mediator an oracle. A compromised mediator can sign a
false record. A single mediation service can become a censor, surveillance
point, bottleneck or common-mode failure. Its warrant depends on authenticated
software and policy, scoped credentials, protected logs, challengeable rules,
independent observation where the risk warrants it, and a way to fail safely
without pretending that absence of service is success.

## A seam inherits the strength of what fills it

An interface for a signature verifier, evidence resolver or nonce checker is a
useful architectural seam. It lets a protocol fail closed and permits stronger
deployments later. The interface itself does not authenticate keys, make a
receipt store honest or provide durable replay state.

The inspected Fidelis pin demonstrates both the value and the limit. Its Attest
property suite exercises canonicalization, authority binding, signatures,
delegation, expiry and replay behavior. The reference verifier deliberately
accepts supplied resolver, signature and nonce implementations. Some tests use
accept-all or static fixtures to isolate protocol logic. Those are legitimate
unit tests. They do not establish the security of a production substrate.

Replay is stateful in a particularly unforgiving way. A process-local set can
reject a repeated nonce until restart. It cannot prove freshness across
processes, replicas or recovery unless an authoritative durable state covers
those boundaries. “Nonce accepted” must therefore name whose state was
consulted and whether the state survives the failure being discussed.

Persistence follows the same rule:

> Storage preserves provenance; it does not improve it.

An untrusted observation copied a thousand times is still an untrusted
observation. A memory system may quarantine, verify, expire or revoke it through
new recorded acts. Repetition alone is not corroboration.

## A passing seed is not an all-real clearance

At the exact reviewed Fidelis revision, the hosted seed-integrity job passed
and the hosted all-real integration job failed. A fresh archived copy likewise
produced mixed evidence: 81 selected integration and gaplog tests passed, all
34 Attest property tests passed, while the Attest example harness disagreed
with two of its expected outcomes and the all-real component runner failed in
two components in the review environment.

This does not erase the passing tests or show that every failure is a product
defect. One component failure concerned a missing runtime logging dependency;
another exposed an idempotency expectation that did not hold in the integrated
run. Tooling and environment can matter. The correction is simply to preserve
the layers: seed integrity, component behavior, harness expectation and
all-real integration are different claims.

The same discipline applies to documentation. A dated local-verification note
can accurately describe an earlier run while a later hosted run fails. A gap
ledger can call an item resolved while a default adapter does not carry the new
fields, or while an example corpus no longer satisfies the verifier's exact
binding rule. “Resolved” is a claim to retest, not a dispensation from testing.

The full dependency read resolves two of that batch's apparent conflicts.
First, the all-real smoke test patches the status precheck. The smoke function
then constructs a decision whose engine computes integration mode again from
the actual environment, and the artifact deliberately prefers that computed
mode. On a stub-only clone the precheck says `all-real` while the decision says
`stub`. The failing expectation patches one stage and asserts the result of
another. A repair must either inject the same detector into both stages or
preserve both values under distinct names; letting the precheck overwrite the
decision would make the artifact less truthful.

Second, one duplicate-key test sends the same governed request twice and
expects the second to halt as a duplicate. In this environment both decisions
are already halted or deferred before authorization, and the implementation
registers a key only for a consequential `PROCEED` path. Other current tests
expressly require `HALT` and `CONFIRM_HUMAN` not to consume the key. The older
expectation is therefore stale under the present contract. Reserving every
failed proposal would let an unauthorized or malformed attempt poison a later
valid operation.

The strongest reply is concurrency: waiting until after an effect is too late
to stop two authorized workers from acting. Correct. Reservation belongs in
the transaction at the authoritative executor boundary—after the exact act is
authorized, before its effect, durably and atomically with the resulting
receipt. The reviewed runtime exposes only a process-local, preview-only seam;
it validates no approval artifact, authority, expiry or durable external
reservation. Its non-consumption rule is safer than poisoning a key, but it
does not close the race.

## The strongest objection

Requiring mediation for every consequential action can centralize power and
make harmless work brittle. Exact argument binding can also be too strict when
safe adapters must add defaults, rotate endpoints or retry.

The answer is not one universal gateway. Use risk-proportionate boundaries and
make transformations explicit. A low-risk local read may need only a stable
tool identity and a result digest. A destructive, public or rights-affecting
act needs a narrower capability, exact or typed transformation rules, durable
freshness, a record of the final destination and an observable disposition.
Emergency bypasses are new authorities with their own scope, expiry and later
review; they are not silent exceptions.

## A proposed article on governed execution

1. A proposal, decision or approval shall not be reported as an executed
   effect without evidence from the relevant execution boundary.
2. A consequential operation shall bind its immutable tool definition, final
   arguments, capability, destination and active policy.
3. Credentials shall be scoped to the operation and shall not be exposed in
   ordinary reasoning records.
4. A resolver, signature-verifier or replay-checker interface shall not be
   reported as a trustworthy substrate without evidence about its deployed
   implementation and custody.
5. Replay freshness shall name the authoritative state and the restart,
   replication and recovery boundaries it covers.
6. Persistence shall not upgrade provenance. Promotion, expiry and revocation
   shall be explicit acts.
7. Denial, quarantine, partial effect and unavailable mediation shall remain
   visible rather than being converted into success.
8. Mediation rules and emergency paths shall be reviewable, proportionate and
   challengeable by those whose action or access they govern.

The [invented notice](../../cases/approved-but-not-done.md), [Python
counterexamples](../../tests/test_execution_boundary.py) and [Lean
model](../../formal/EXECUTION_BOUNDARY.md) remove these premises one at a time.
They authenticate no tool, mediator, credential, policy, person or delivery.

The pinned lunar-rover verification code makes the completion boundary
concrete. Its ODE scaffold records `completed=true` while its own notes say
that no physics execution occurred and the runtime remains blocked. The
comparative report preserves the placeholder label and does not pass its
evidence gate. That honesty is valuable. The counterexample concerns any
reader who lifts the completion field out of that context and reports an
executed simulation.

## Which occasion did the receipt witness?

Imagine that the very same notice is requested a second time.
The destination, payload, connector, policy revision and capability
description have not changed. There is an authenticated success receipt
from the first request. The second attempt may never have run.

The earlier operation-description checker answers a narrower question
than its name might suggest. It binds the description and observed
effect, not the particular occurrence of that description. A copied
success receipt can pass it for an identical retry. The additional
attempt-bound checker therefore requires the exact request and attempt
identities, with independently verified receipt-to-occurrence binding.
Do not let a new label supplied by the recorder turn an old receipt
into a new observation.

The same distinction matters in care and in ordinary paper records.
An earlier arrival described in a quoted thread does not prove that
a later proposed journey took place. An order that another office
perform a new act is not evidence that the office has done so.

There is an important objection. Some requests renew the inquiry into
one enduring state, or are deliberately idempotent. Evidence of that
state may answer the renewed question without another operation. Do
not require a costly or dangerous repetition merely to obtain a new
receipt. Specify whether the duty is a fresh action or a currently
warranted state, and verify the temporal scope of the observation.
For a fresh action, distinct requests and retries need distinct,
non-reused identities; a trusted binding to the actual occasion is
a premise, not something established by the identifier alone.
The model does not authenticate logs, grant authority for a retry,
or ensure exactly-once execution.

**The same instruction is not the same occasion.**

[Executable boundary](../../execution_boundary.py) ·
[Conditional implications](../../formal/ExecutionBoundary.lean)
