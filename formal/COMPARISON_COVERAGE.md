# COMPARISON-COVERAGE-001 — disagreement and missing comparisons

[Book III](../book/III/25-settlement.md#when-no-discrepancy-is-not-a-complete-audit-comparison-coverage-001) ·
[Lean](ComparisonCoverage.lean) · [Python](../comparison_coverage.py) ·
[Tests](../tests/test_comparison_coverage.py)

For each independently stipulated key, two optional signed integer amounts
must refer to the same unit, account, amount kind, effective version and
comparison rule. Both supplied and equal means agreement; both supplied
and different means disagreement; either absent means missing. No missing
amount is converted to zero. Full agreement is equivalent to both no
disagreement and no missing comparison on this roster.

The Lean example has one required key with a supplied zero but no
reference. There are no disagreements, yet full agreement fails. The
unknown reference could later agree or disagree. A complete empty scope
is logically possible; whether an empty scope is justified is external.
The Python implementation detects absent rows, duplicate keys and
unexpected keys. Its categorical counts partition the declared required
scope. Counts do not authenticate the inputs or establish independence,
scope completeness, authorized spending or delivery.

Strong objection: some historic accounts genuinely need no current-period
summary. Excluding them may be correct when an explicit comparison rule
and independently checked period/coverage warrant it. Report that
exclusion separately, not as an agreed comparison. When the reference is
unavailable but optional, distinguish the narrower verified reconciliation
from the broader question. A row-level comparison cannot detect costs
omitted from both source tables, compensating errors or common provenance.

Seven conditional Lean theorems; seven tests including exhaustive
comparison of 4,096 three-key assignments (missing, -1, 0, +1).
