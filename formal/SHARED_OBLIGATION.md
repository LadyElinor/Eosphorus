# SHARED-OBLIGATION-001 · Several obligors, one obligation

[Python](../shared_obligation.py) · [Lean](SharedObligation.lean) ·
[Book III](../book/III/25-settlement.md#how-many-debts-are-there-shared-obligation-001)

The invented register contains comparable nonnegative integer full
amounts at a fixed cutoff, not separate capped shares, individual
payments or a set of merely similar claims. Each row names an obligor
and a canonical obligation whose identity and full amount must be
established independently. Under the model, distinct obligations have
additive amounts. The same obligation reported for two obligors is
counted once; conflicting full amounts for the same key return no
total in Lean rather than choosing one.

| Result | Conditional meaning |
| --- | --- |
| `same_key`, `different_keys` | One common amount or two distinct amounts, respectively. |
| `inconsistent_key` | Different amounts under the same key cannot be reconciled by this checker. |
| `row_sum_upper` | Whenever the two-row distinct total exists it is no larger than the raw row sum. |
| `positive_shared_strict` | Positive equal full amounts on one key strictly overstate that common amount when summed twice. |
| `equal_rows_different_totals`, `no_amount_only_classifier` | Identical amount rows can imply 60 or 120 distinct units. |

Python groups any supplied roster under an expressly checked identity
scheme; unknown bindings and unknown amounts leave the distinct total
open, incompatible declared scopes and conflicting known amounts
raise errors. This deliberately conservative gate does not infer
missing values from other rows. Seven tests include 144 small
two-row combinations in both orders where consistent, identity gaps,
zero and disagreement. These tests are not a refinement proof.

This is a bookkeeping model, not a statement of joint-and-several
liability law, enforceability, apportionment, contribution rights,
actual receipts, losses or culpability. A sum of individual exposures
may be appropriate for a different question; no aggregate legal cap
or complete account is warranted by an ID alone. Partial overlap,
limits, changing valuation or different claims require a richer
partition or reconciliation (see [COUNT-001](OVERLAP_ACCOUNTING.md)).
An empty supplied roster gives zero within that roster, not absence
of obligations outside it.
