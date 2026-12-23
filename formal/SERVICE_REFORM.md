# Essential-service reform and continuing obligation

[Book III XXX](../book/III/30-the-person-the-system-misses.md) ·
[Lean](ServiceReform.lean) · [Lean cases](ServiceReformCases.lean) ·
[Python](../service_reform.py) · [Tests](../tests/test_service_reform.py)

The model complements [reform review](REFORM_REVIEW.md), [stage readiness](STAGE_READINESS.md),
[settlement reporting](SETTLEMENT_REPORTING.md) and [disposition history](DispositionHistory.lean).

- Supply an independently established, nonempty, unique, canonical ordered roster
  of cohort × service × time-window cells. Each row supplies its own floor
  and delivered count, verified audits in **both** directions (improper
  denial and payment) and effective human-review finding. Missing, reordered
  or duplicate keys cannot constitute complete coverage. A zero floor must
  itself be justified; the model does not select a lawful floor.
- Service review additionally needs current revision, retained public
  responsibility, verified fallback, burden audit, matched comparator and
  material dissent review. Each true/false/unknown finding is independent of
  a payroll or savings number. Audits must examine denominators, non-applicants,
  recertification, delays, adherence to deadlines, error thresholds and
  observed access, not merely the existence of a report.
- For the residual duty ledger, supply a distinct verified canonical roster,
  one row per original obligation, with independently verified disposition
  and affirmative evidence of no unresolved conflict. An empty roster
  passes only when independently verified as empty; missing is not empty.
  Closure is separate and requires both passing reviews. Replacement
  increments revision without removing the public owner or duty roster.
  The Python function rejects identical-provider replacement; the Lean
  transformation is defined on all provider IDs. Neither changes the
  underlying claim or proves a remedy was delivered. Preserve prior
  dispositions, due dates, owners and original records outside this model.
- Net principal is signed gross damages less credits and other principal
  offsets; cash is separately observed, optional, and may include
  separately reconciled interest. A judgment permits no inference of actual
  cash. Net savings are a signed matched comparison of disjoint monetary
  costs, with transition and shifted costs included; incomplete comparison
  withholds the result. Nonmonetary injury is not bought away by a positive sum.

The theorems include preservation of owner/duties under replacement,
expiry of a current review, two required closure predicates, unknown
or incomplete rosters, symmetric audit and human review gates, conflict
blocking resolution, gross/net/cash distinction and burden reversal.
Finite cases include equal aggregate delivery with an unmet cell floor,
and recovery without resolution. Python exercises all 729 combinations of
six three-valued service findings at a fixed positive fixture as well as
all nine residual resolution/conflict pairs, roster and accounting attacks.

This is a supplied-evidence screen, not a claims adjudicator, source
authentication, cost model for actual Indiana, proof of administrative
causality, exhaustive inventory, or code-refinement theorem. Revision
currency does not establish temporal freshness by itself; apply the
dated evidence receipt and authorization models as well. The checks
provide no authority. A separately warranted preservation or review route
remains possible. See [DANIELS-003](../integration/notes/DANIELS-003.md).
