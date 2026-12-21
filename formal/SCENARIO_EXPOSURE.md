# SCENARIO-EXPOSURE-001 · Separate bounds and joint exposure

The inputs are nonnegative, additive exact amounts in a common unit,
scope, party definition, horizon, and valuation convention. A scenario
contains a value for every declared distinct component. For two
components with supplied separate upper bounds A and B, every
admitted scenario with amounts a and b obeys a+b ≤ A+B. The
sum is attained exactly when an admitted scenario attains both
bounds. This does not assert that the separate bounds are tight.

| Lean result | Conditional meaning |
| --- | --- |
| `joint_bound` | Pointwise addition preserves the two upper bounds. |
| `joint_eq_iff` | Pointwise equality requires equality of both components. |
| `attainable_iff` | Attainability of the sum in the supplied domain is equivalent to a simultaneous witness. |
| `no_joint_peak` | Every admitted scenario is strictly below the sum if none attains both bounds. |
| `same_marginals_different_joint` | Two finite tables share the separate peaks 60 and 50 but have joint peaks 60 and 110. |
| `added_scenario_changes_joint` | Adding the simultaneous scenario raises the first table's joint peak. |

The Python exercise supports any positive number of components and
a nonempty table. It rejects missing amounts, duplicate scenario
labels, duplicate components, negative or non-integer amounts and
unknown columns. It reports each scenario total, component peaks,
joint peak of supplied rows, gap and joint witnesses. Seven tests
include 256 two-by-two inputs, order reversal, ties, zero and
omissions. Python is not proved to refine the Lean model.

A scenario maximum is not a probability, expected value, adjudicated
liability, actual loss, fair reserve, or legal interpretation. The
joint table may omit a feasible combination; the broader upper bound
may be prudent. It too depends on the claimed bounds, compatible
valuation, no omitted charges, and non-overlapping measures. The
table does not identify actual contractual triggers or authenticate
source values. Keep unknowns distinct from zeros. A private,
independently checked schedule may protect confidential terms
without publishing the underlying agreement.

See [Book III](../book/III/25-settlement.md#the-sum-of-the-worst-cases-scenario-exposure-001)
and [overlap accounting](OVERLAP_ACCOUNTING.md): overlap of measured
items and simultaneous attainment across jointly feasible scenarios
are different questions.
