# ADDITIONALITY-001 · An observed ratio and a causal contrast

For one specified population, common unit, horizon and outcome definition,
let P be positive public funding and O be observed nonnegative private
funding. O/P is descriptive. A separately warranted no-program private
outcome B would give the signed difference O-B. If only L ≤ B ≤ H
is warranted, then O-H ≤ O-B ≤ O-L. Dividing by P preserves order.
If all integers in the interval are feasible, both endpoints are
attainable in that model; an actual baseline need not be an endpoint.

The Lean module proves the signed difference bound, both endpoint
witnesses over the supplied integer interval, three sign equivalences
and an observational non-identification counterexample. It does not
encode division, statistical sampling, identification assumptions,
or real-world feasible baselines. Python computes exact rational
descriptive and conditional effect ratios, returns unknown rather than
zero when no interval is supplied, and rejects malformed amounts.
Tests cover sign, missing baseline, fractional ratios, invalid inputs,
and every ordered baseline interval with endpoints and observations
from 0 through 5. No refinement proof links Python to Lean.

A valid descriptive co-investment ratio may be useful without a causal
answer. The baseline is a separate hypothetical outcome, not the
earlier observed amount by default. Bounds are not confidence intervals;
selection, spillovers, changes in project scope, earlier commitments,
and alternative uses can make them unjustified. A positive additional
amount does not establish net social benefit, financial return,
legitimate authority, or equitable incidence. All examples are invented.
