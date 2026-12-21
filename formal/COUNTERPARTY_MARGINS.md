# COUNTERPARTY-MARGINS-001 · Allocation is not identified by its margins

[Book III](../book/III/25-settlement.md#who-received-the-payment-counterparty-margins-001)
· [Lean](CounterpartyMargins.lean) · [Python](../counterparty_margins.py).

Let A and B be distinct sellers, C and D distinct buyers. Assume
a closed allocation of one comparable item in nonnegative whole
units, with no other routes or parties, and exactly reconciled
gross margins a, b, c, d respectively. These are hypotheses,
not conclusions from the existence of two holdings reports.

The AC cell x can be anywhere in the inclusive interval
max(0,c-b) to min(a,c), and nowhere else. Construct the remaining
cells as a-x, c-x, b-(c-x). The balanced-margin hypothesis is
necessary, and the bounds ensure no negative cells. If the
interval collapses, the amount is determined, but transaction
identity, knowledge and authority are still not certified.

| Declaration | Conditional result |
| --- | --- |
| `conserved` | Valid allocation has equal grand totals. |
| `cell_bounds` | Necessity of inclusive lower and upper bounds. |
| `bounds_sufficient` | Every feasible x has a compatible allocation. |
| `possible_iff` | Exact characterization including balance. |
| `collapsed_bounds_determine` | Singleton interval determines AC. |
| `equal_margins_different_counterparty` | Positive equal margins fit direct and crossed histories. |
| `no_margin_only_cell_classifier` | No universal exact cell classifier from margins alone. |

The Python exercise rejects invalid or unbalanced inputs rather
than filling in missing amounts. Tests cover the empty ledger,
collapsed and nonzero lower bounds, out-of-range values and every
four-cell allocation with total at most eight units. The example
does not identify actual trades, source independence, timing,
beneficial ownership, intent or legal participation. In open
or partially reported systems even these conditional bounds need
not apply. Separate transaction-level records may identify a route.
