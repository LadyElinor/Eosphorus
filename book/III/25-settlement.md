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
