# XIII · A backup has a horizon

> A restored prefix does not testify about the time after its cut.

At ten o'clock the clerk copied the service ledger. At eleven, Mara's request may have reached the dispatcher. The clerk's screen went dark before the reply returned. At noon the office restored the ten-o'clock copy.

The restored ledger can be accurate and still be unable to answer the urgent historical question. Two histories fit it:

1. the dispatcher never accepted the request after ten; or
2. the dispatcher accepted it after ten, but the receipt was not durably returned before the failure.

The backup is identical in both histories. Reading it again cannot distinguish them. This is not evidence that the request succeeded, and it is not evidence that it failed.

## Two questions, two controls

The office should retire credentials recovered from the old copy. Otherwise an old permission may be used twice or after its intended boundary. That precaution answers a question about **present authority**. It does not answer whether the earlier service already acted.

| Question | Safe initial answer |
| --- | --- |
| May the restored credential act now? | No. Issue current authority through the current process. |
| Did the post-cut request already take effect? | Unresolved until reconciled with evidence outside the recovery point. |

Conflating the questions creates opposite errors. Treating a restored credential as live can repeat an effect. Treating revocation as proof that no effect occurred can erase an obligation to reconcile, notify or repair.

## What can close the gap?

For this one request, a later receipt must bind at least the originating service instance, a sequence after the cut, the authority generation under which the request was attempted, the exact request bytes or their adequate digest, and its disposition. A lookup by request name alone is insufficient if the returned receipt does not bind the request. The receipt must also be authenticated by a mechanism outside this small model.

Even an exact accepted receipt establishes less than people often want from it. It can settle that the service recorded acceptance. It need not prove that a bus arrived, that Mara received notice, that the result was lawful or that the restored office may act again. Those remain separate questions of delivery, warrant and remedy.

## The strongest objection

A coordinated system can make the uncertainty window very small. Synchronous replication, durable idempotency keys, fencing and an independently queryable effect ledger may make a particular retry safe. Good engineering can therefore change the evidence available after the cut.

It cannot make an absent record describe events it did not capture. The warranted rule is conditional:

> When the retained recovery point admits histories with opposite later effects, keep the effect unresolved, retire recovered authority and reconcile before retrying.

The [formal countermodel](../../formal/RECOVERY.md) proves the indistinguishability claim under its stated definitions. The [executable model](../../recovery_horizon.py) shows one bounded reconciliation rule. Neither is a disaster-recovery procedure or a production-security assessment.

[Try the recovery-cut case](../../cases/recovery-cut.md) · [Receipt commitments](12-receipt.md) · [Sources and limits](../../SOURCES.md#unfinished-commonwealth--recovery-horizon)
