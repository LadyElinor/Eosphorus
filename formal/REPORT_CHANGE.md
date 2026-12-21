# REPORT-CHANGE-001 · Report revisions and endpoint changes

[Book III](../book/III/11-measurement.md#when-the-report-changes-report-change-001) ·
[Python](../report_change.py) · [Lean](ReportChange.lean)

The model separates literal reported nonnegative integer counts from
optional exact actual counts at two dates. The latter must be checked
for that date and mutually comparable in metric, units and population
scope. A missing endpoint or failed comparability check returns no
answer; equality and inequality of comparable exact endpoints determine
only whether their values differ.

| Result | Conditional meaning |
| --- | --- |
| `missing_before`, `missing_after`, `incomparable` | No endpoint result without these premises. |
| `checked_equal`, `checked_different` | Equality and inequality within the stipulated model. |
| `same_reports_different_histories`, `no_report_and_post_classifier` | The same 40→30 report pair and verified later count of 30 fit different histories; no function of just those inputs can classify both correctly. |

Seven executable regression tests include all 32 combinations of small
optional counts and comparability, malformed input, and an unchanged
report concealing a state change. These are finite checks, not a
refinement proof.

The example is invented. A trusted original endpoint, a justified
reconstruction or a reporting contract that establishes both exact
endpoints can discriminate between the histories. The model assumes
the endpoint observations and the comparability flag are warranted;
it does not authenticate them, measure uncertainty, estimate a causal
effect, establish continuous stability, or certify that a corrected
report is accurate. Correcting information can itself be worthwhile;
a report revision is not a defect merely because it does not prove
a distinct operational improvement.
