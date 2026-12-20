# Reference binding and non-unique reconciliation

Two limited formalizations, both using invented observations.

- [ReferenceBinding.lean](ReferenceBinding.lean): one reference identifier
  and one supplied source. A wrong identifier is rejected; for the same
  record and matching identifiers, different source bodies give different
  bound pairs. A concrete counterexample shows the record alone cannot
  distinguish two bodies. No theorem about hash collision resistance.
- [LedgerReconciliation.lean](LedgerReconciliation.lean): two nonnegative
  rows and a total. The exact observation admits three distinct balanced
  one-field repairs. Equal totals also admit different balanced rows.
  The predicates are algebraic and do not specify a cause or true history.
- [Python reference receipt](../reference_binding.py) and
  [reconciliation helper](../ledger_reconciliation.py) model direct text
  binding and enumerate one-field repairs for an arbitrary finite list.
  SHA-256 is a practical fingerprint, not an injectivity guarantee. The
  programs are separately tested; the Lean models are not their refinement
  proofs. The Python reconciliation returns no one-field corrections for
  a balanced input; that says nothing about compensating errors.

Use an independently authenticated immutable source store instead of
duplicating bindings when that store guarantees the required identity.
Use known, independently supported field constraints to eliminate candidate
repairs. Neither method alone can decide evidence credibility, the required
materiality tolerance, authority, delivery, or when a provisional
protection may be lifted.

[Exercise](../cases/two-ledgers.md) · [Book III receipt](../book/III/12-receipt.md) · [Settlement](../book/III/25-settlement.md)


## Status does not follow row order

The additional Lean results cover the predicate that a specified subject
and status occur in a supplied list. An adjacent swap preserves that
predicate, even for duplicate entries; a first-row selector need not
survive the same swap. An explicit removal and an absent entry give the
same negative listed predicate but different removal predicates.

The Python index demands unique nonblank exact identifiers and a status
from the explicit vocabulary. It rejects duplicate rows, even if their
statuses agree, and never assigns status by rank. A missing index key is
not an explicit removal. These models do not verify authority, completeness,
identity resolution, historical status transitions, or applicability of
the register to a particular action. Lean does not prove Python refinement.
Where order is an actual substantive criterion (e.g. a separately warranted
rank cutoff), bind that ordering rule and version, and test ties and
revisions rather than imposing order invariance.

## A reported disposition and its instrument

The proceeding key has four supplied canonical coordinates: deciding
authority, affected entity, exact docket/order identifier, and conduct
scope. The two predicates accept an independently classified observation
of a terminal disposition only if that key matches and the observation
was available by the cutoff; instrument evidence additionally requires
that the operative instrument, not merely a report of it, was observed.
The Lean results show mismatch and late observation exclusion, the report
boundary, and a concrete two-order counterexample. The Python helper
retains deduplicated source IDs in two separate categories, without
converting an empty category into a finding of nontermination. Its five
new tests include a change in every key coordinate.

This is evidence accounting, not a test of current legal effect. The
input classification must be independently warranted; authentication,
canonical resolution, exact legal effect, supersession, appeal, scope
and any remaining obligations are outside the proof. Some jurisdictions
give an authorized notice operative effect, and a controlling order may
not be public. If so, use the appropriate independently justified
classification and preserve the limitation; do not demand an irrelevant
form. No claim of Python refinement or independence among reports.
