# Settlement and its projection

[SettlementReporting.lean](SettlementReporting.lean) isolates an event
projection that sets a flag and increments a counter. A repeated observation
leaves the flag unchanged but increases the count again. A projection
that checks event receipt before incrementing is idempotent for that event.
The premise is correct durable identity of the event; the model does not
authenticate a chain, handle reorganizations or implement transactional storage.

A separate, Boolean guard model follows the pinned demo's rules for accepted,
completed, settled and expired. An accepted, unfinished, unsettled, expired
job can satisfy both completion and refund guards. Completion disables refund;
refund disables completion. The next accepted transition matters. This is
not a Solidity verification, assurance of payment, or an argument that a
particular deadline rule is just. The Python test and [source checkpoint](../integration/notes/ESCROW-001.md)
distinguish the observed projection from on-chain settlement and real service.

## Allocation to a duty

ALLOC-001 models exact nonnegative integer amounts within one common
unit, one confirmed receipt, and separately established disjoint economic
credits against distinct duties.
Credit is an input supported by an independent allocation warrant, not
inferred from the receipt amount.

- `allocation_bounds`: credit not exceeding a receipt leaves an
  unreconciled amount between truncated due-minus-receipt and due.
- `same_receipt_different_credit`: a receipt of 100 can be entirely
  unallocated to the specified duty of 140, or allocated to it in full;
  the unreconciled amounts are respectively 140 and 40.
- `one_receipt_no_double_full_credit`: a disjoint allocation fully
  credited to one duty leaves zero units for another.

The [Python allocation check](../settlement_allocation.py) also rejects
credit exceeding the stated duty, mismatched duty/credit lists, invalid
amounts and over-allocation across duties. It does not authenticate
receipts or allocations or establish that two descriptions of duties
really are distinct or expressly recognize the same transfer. Its remaining amount is a reconciliation result,
not an adjudicated legal balance. Partial payments, reversals, multiple
receipts, interest, lawful offsets, noncommensurable claims and disputed
duties need their own accounting and review. One verified partition or
an allocation agreed under applicable terms can be sufficient; this is
not a demand to repeat an investigation whenever evidence is adequate.
No proof of Python refinement is claimed.

## Cumulative targets and overlapping recognition

[CumulativeRelief.lean](CumulativeRelief.lean) shows that an integral
target not yet reached fixes the unique nonnegative top-up, while
equal installments preserve a prior disparity. An already surpassed
target yields zero additional payment and a separately visible excess.
It also illustrates that one receipt may be recognized under two
supplied labels without changing the transfer amount. This is not a
disjoint allocation of money to two claimants.

The [Python exercise](../cumulative_relief.py) checks distinct
identifiers and exact nonnegative integer amounts. The model requires
independently established targets, earlier credits and full recognition
warrants. It neither adjudicates cross-credit nor derives a fair
distribution rule, rounding, reversal, liquidity, or actual receipt.
No refinement between the two implementations is asserted.
