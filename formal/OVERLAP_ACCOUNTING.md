# COUNT-001 · Marginals and a common amount

[Lean](OverlapAccounting.lean) · [Python](../overlap_accounting.py) ·
[Invented case](../cases/two-recovery-reports.md) · [Book III](../book/III/25-settlement.md#two-accurate-reports-one-unknown-total)

For two reports of exact nonnegative additive amounts a and b, let
x, y, z be the amount only in A, only in B, and in both. Assume a common
measurement universe, time scope, unit, status and consistent valuation
of each common item; assume no further partition or capacity constraints.

- `feasible_iff`: a union amount u is possible iff max(a,b) ≤ u ≤ a+b.
  The constructive witness is (u−b, u−a, a+b−u); every integer in the
  interval is attainable in this unrestricted model.
- `with_overlap`: a known common amount z fixes the union a+b−z.
- `bounded_universe`: a separately supported capacity upper bound
  additionally restricts the possible union.
- `same_marginals_two_unions`: identical 60 and 50 reports can mean 60
  or 110 distinct units.

Python rejects incompatible declared scope and non-exact integer inputs;
matching labels are not proof of comparability. Five regression tests
include all 441 marginal pairs through 20 and check every feasible union
against independent enumeration of the common amount. There is no proof
of Python refinement.

The model gives neither a probability distribution nor an estimate of
the actual overlap. Real indivisible weighted items or audit constraints
can rule out intermediate values. Currency conversion, different time
windows, annual rates, exposures, losses, proposed recoveries and confirmed
collections cannot be combined simply because all are denominated in
money. Bounds require real comparability. Additional source linkage or
a verified disjoint partition can make the exact total knowable without
a complete reread of the reports. This is not a forensic finding or a
claim of independent corroboration.
