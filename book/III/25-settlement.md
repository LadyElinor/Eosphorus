# XXV · One payment, two counts

An office pays a contractor once. The clerk returns the following morning
and reads the same payment notice again. The record still contains one
settled job; the reputation ledger now credits two payments.

The [pinned escrow demonstration](https://github.com/LadyElinor/agent-usdc-escrow/tree/2c68fef17eca2c871941ecc0a8249bcda113e76f)
separates a terminal contract flag from an event-derived dashboard. Replaying
a release event sets the same flag again but increments a separate counter
and volume again. A register of unique, authenticated events, updated in
the same durable transaction as its projection, can prevent that particular
error. It must also account for revisions, omitted intervals, interrupted
work and the scope of the source. The ledger is not the event.

The contract lets a third party finalize settlement under published guards,
reducing dependence on either party paying for that last step. That is an
interesting distribution of power. It also lets only the provider declare
completion, and an expired but unsettled, accepted job still admits both
completion and refund: whichever permissible transition happens first
closes the other door. The deadline is therefore not automatic return of
funds. A guarded action can be legitimate within an agreed protocol without
settling every issue of quality, reliance, recourse or actual delivery. A
mock receipt is not evidence of a real service.

One may genuinely want a narrowly defined, fast, inexpensive settlement
protocol, without a costly arbitration system. The price of that choice
should remain visible to both parties. A wider institution should not call
the ledger's closure the end of a duty when someone still has a warranted
claim. Nor should it infer consent to broader authority from acceptance
of this one agreement.

**A payment may close an account without closing a question.**

[Formal distinction](../../formal/SETTLEMENT_REPORTING.md) ·
[Source review and limitations](../../integration/notes/ESCROW-001.md)

## Which entry was wrong?

A ledger lists disbursements of 60 and 50 units against a declared
total of 100. The excess is 10. Even granting a very strong assumption
that exactly one of the three fields is wrong, the arithmetic does not
say which: either line could be reduced by 10, or the total could be
110. A balanced ledger can equally hide compensating errors.

A responsible reconciliation preserves the reported values and the
calculations, then requests the dated underlying account, payment
records and relevant delivery evidence. Reconciliation may require
different evidence from accounting correctness or lawful authorization.
If the total is independently authenticated, a total-only repair can be
eliminated, but two plausible row repairs may remain. If a legally
material decision depends on the amount, record the unresolved alternatives
and the person responsible for choosing among them on evidence.

See the [invented two-ledgers exercise](../../cases/two-ledgers.md).
The [small formal model](../../formal/REFERENCE_BINDING.md) makes
non-uniqueness explicit; it does not attribute an error to a person.
