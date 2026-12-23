# Forecast scope and commitment review

[Book III XXXI](../book/III/31-the-assumption-no-one-owned.md) ·
[Lean](ForecastWarrant.lean) · [Lean cases](ForecastWarrantCases.lean) ·
[Python](../forecast_warrant.py) · [Tests](../tests/test_forecast_warrant.py)

A scope is a stipulated subject, revision, kind (appropriation or
lifecycle), horizon and canonical accounting basis (including currency,
price basis, component coverage and parties). Exact match is necessary
for this screen; a narrower valid estimate does not support a broader
scope. The equality predicate does not verify the estimate's calculation
or premise validity.

An ordinary commitment review needs:
1. Identical lifecycle scopes and evidence available no later than the
   decision and not expired (inclusive endpoints).
2. Independently established canonical unique scenario roster, complete
   matching rows, at least one base and one adverse scenario, all
   independently examined. The authorized limit is compared with each
   supplied comparable whole-scenario cost. Scenario completeness and
   feasibility cannot be inferred from IDs or costs.
3. Affirmative challenge of assumptions, lifecycle coverage, preservation
   of dissent, independent resolution of material objections (conflicts
   remain open), and competent authority for the specified exposure.
   Unknown findings do not pass.

An adverse scenario exceeding the stated ceiling is not evidence that
the commitment is illegal or that the adverse outcome will occur. It
blocks this *ordinary* screen until scope, terms, mitigation or authority
is legitimately revised. It does not select a new action. Disjoint
components, the scenario population, alternative courses, evidence and
authorization have to be justified outside the code. A limited
appropriation may pass the exact scope check for itself while failing the
lifecycle commitment screen. Material changes advance revision rather
than relabel prior work. Related [scenario exposure](SCENARIO_EXPOSURE.md),
[stage readiness](STAGE_READINESS.md), [responsible urgency](REFORM_REVIEW.md)
and [budget continuity](BUDGET_CONTINUITY.md) address separate limits.

The theorems require matching scope, prohibit promotion across kinds,
reject stale/late/expired evidence, unknown challenge and unresolved
objections, and disallow omission of the scenario roster or adverse case.
Finite examples distinguish a current reviewed scenario from one that
fits the limit. Python exercises all 729 assignments of six three-valued
findings, scope substitutions, missing/duplicate cases, high adverse
costs, inclusive boundaries and malformed input. The results do not
authenticate findings, calculate real war costs, verify Python refinement,
establish intent, or grant authority. See [DANIELS-004](../integration/notes/DANIELS-004.md).
