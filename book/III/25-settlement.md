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

## Two accurate reports, one unknown total

One office reports that it returned sixty units to claimants this quarter.
A second reports fifty. We have checked the two totals, but the offices
may have counted some of the same transactions. If they measure the same
kind of completed payment, in the same units and within the same period,
the distinct total may lie anywhere between sixty and one hundred and ten
in a model with unrestricted nonnegative overlap. The lower endpoint is
not the actual amount, nor is the upper endpoint an estimate. Neither
office need have made an arithmetic error.

A verified disjoint partition of the accounts permits addition without
reviewing every transaction twice. That is a strong objection to requiring
transaction-level reconciliation for every public summary. Where the
partition is unknown, state a bound if the measurements are comparable,
and seek a crosswalk or independently established common amount. Indivisible
payments may restrict the possible totals further.

An estimate of future spending prevented, the balance of a referred
portfolio, a repayment order and money delivered to an injured person are
different achievements. Do not put them on the same scale merely because
the figures carry the same currency symbol. A receipt of delivery belongs
beside the outstanding loss, not in its place. And a publication index
counts publications, unless another record establishes how many distinct
cases those publications cover.

[Invented case](../../cases/two-recovery-reports.md) ·
[Sharp bounds and limits](../../formal/OVERLAP_ACCOUNTING.md)

## What did the payment settle?

A foundation's adviser recommends thirty units of support. Its paying
vehicle later reports a grant of thirty. The two roles are worth recording,
but when they describe the same grant they do not describe sixty units
delivered. Nor does an announcement of a commitment establish a completed
payment. Keep the recommendation, actual payor, ultimate donor if known,
award, installment, recipient and confirmed receipt distinct. Where the
identity of the episode is unresolved, preserve that uncertainty instead
of assuming that equal amounts refer to the same transfer. A portfolio
total does not reveal the share that reached any particular recipient.

The same distinction has a moral consequence. Imagine an employer who
gives everyone a hundred units at the end of a difficult season. One
worker is also owed 140 units for work already performed. If her hundred
was a separate gift, the debt is not reduced to forty by the mere fact
that money reached her. If instead it was a warranted credit toward that
debt, the remaining amount in this simple model is forty. The receipt
alone does not decide. There can be lawful or voluntary allocations and
offsets; the applicable terms, grounds and evidence must decide them.
A missing allocation record by itself proves neither nonpayment nor
wrongdoing.

**Let generosity be a gift, and let justice be paid.** Do not turn a
beneficiary's gift into their contribution to an already owed remedy.
When one receipt supports multiple distinct duties, its credits must
fit within that receipt; do not spend the same units twice. Keep a
separate account of any independently established obligations, the
credits warranted against each, and what remains unreconciled.

[Allocation model and limits](../../formal/SETTLEMENT_REPORTING.md#allocation-to-a-duty)
