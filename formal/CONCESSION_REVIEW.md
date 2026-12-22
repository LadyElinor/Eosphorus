# Long-duration concession review

[Book III XXVIII](../book/III/28-the-road-we-might-have-kept.md) ·
[Lean](ConcessionReview.lean) · [Lean cases](ConcessionReviewCases.lean) ·
[Python exercise](../concession_review.py) · [Regression tests](../tests/test_concession_review.py)

## Evidence rubric

Use 0 for an established failure of the stated standard, 1 for partial or
conditional support, 2 for strong verified support, and null/unknown when
coverage does not justify a grade. A missing document is not necessarily a
failed policy. Each grade needs document version, source and relevant
passage, scope, author/control, review date, competing evidence and reasons.
No assertion in the software authenticates these premises.

| Dimension | 0 — fails standard | 1 — partial/conditional | 2 — strong/verified | Evidence required |
|---|---|---|---|---|
| True counterfactual baseline | Only historical neglect or an infeasible comparator | Modern public path modeled with material feasibility questions | Strongest realistic public alternative independently established | Engineering, traffic, bond-market and legal feasibility; same service, public revenue bonds, tolling modernization and O&M alternatives |
| Valuation/discount transparency | Conflates cash, discounting or upfront preference | Assumptions disclosed but sensitivity incomplete | Matched and independently reviewed cash-flow and discount scenarios, risk-adjusted comparison | Low/base/high toll growth, traffic elasticity, CPI/GDP floors, costs, risk and discount matrix |
| Risk allocation vs solvency | Buyer distress treated as public gain or liabilities omitted | Risks mapped, distress/contingencies incompletely quantified | Distinct operational, demand, leverage, derivatives and refinancing risks, including state step-in exposure, tested | Covenants, bankruptcy, step-in, guarantees, resale and sensitivity |
| Option value/flexibility | Material corridor changes depend on unpriced consent | Changes allowed but cost, control or availability conditional | Necessary adaptations feasible under enforceable bounded terms and costs | Widening, transit/freight integration, pricing restrictions, non-compete, amendment and buyback terms |
| Intergenerational equity | Upfront receipt substitutes for future obligations account | Partial long-run incidence or capital account | Comparable multi-decade ledger of durable benefits, obligations and retained discretion | Lifecycle fiscal accounts, amendment windfalls, maintenance, handback and future user payments |
| Distributional/user incidence | Aggregate receipts conceal affected classes | Some regional or class data, gaps in mitigation | Verified class, income, regional, freight and diversion effects and enforceable mitigation | Schedules, exemptions, affordability, alternative routes, distributional study |
| Governance/auditability | Relevant inspection or remedy unavailable | Standards exist but oversight or enforcement incomplete | Enforceable open-book rights, independent inspections and tested remedies | Maintenance/handback specs, holdbacks, audit rights and inspection history |
| Reversibility/exit | Unbounded or unpriced practical exit | Trigger and costs partly evidenced | Verified feasible timely exit/step-in route, priced and accountable | Termination/valuation formula, control rights, fiscal exposure and handback obligations |

For complete eight-grade vectors, sum the eight 0–2 grades:
- **13–16:** proceed-with-guardrails band.
- **9–12:** conditional / renegotiate, including a narrower term, revised
  escalation or a shorter O&M contract.
- **0–8:** reject the concession as submitted and evaluate the public bond
  route independently.

Unknown yields no exact score or band; the Python output preserves the
interval over possible grades. The labels do not establish illegality,
a causal finding or a warrant to execute either alternative.

**Noncompensatory additions.** A guardrails-band result is eligible for
further guardrailed review only if no dimension has a demonstrated
failure, baseline and valuation are both strong, all six supplied findings
(independent baseline, comparable valuation, sensitivity, adaptability,
safeguards including risk and incidence/continuity protections, and current
authority) affirmatively pass, the independently reviewed signed
risk-adjusted comparative NPV is strictly positive, and the audit revision
equals the current contract/dossier revision. This is stricter than a
raw aggregate; the 0–8/9–12/13–16 bands themselves are unchanged.
A material change advances the version rather than relabeling an old
audit. No automatic act or public-bond authorization is produced.
Refer unresolved duties to [responsible urgency](REFORM_REVIEW.md).

## Mandatory amendment audit packet

1. **Cumulative cash versus cumulative gross yield.** Fix currency and
   price basis, asset, parties, boundary and end-exclusive cutoff. Record
   one canonical current state per payment identity, separate outstanding
   due-and-future commitments from confirmed cash receipts; exclude
   resale payments between private owners. Require a verified receipt
   roster. Gross tolls must cover consecutive, non-overlapping consolidated
   operator periods through the same cutoff (including successors);
   incomplete or unresolved coverage cannot give a complete total.
   Known received subtotals remain visible. A committed amount within the
   cutoff leaves the conservative receipt review open. Neither cumulative
   nominal series is NPV: costs, taxes, financing and risk require their own
   ledgers. Do not subtract gross tolls from state cash and call it taxpayer
   loss, investor return or optimal public value.
2. **Floor ratchet.** Keep the original and amended tariff regime; specify
   escalation frequencies, basis-point floors, CPI/GDP reference windows,
   cap, exemptions, vehicle class and rounding. The Python function
   computes only the exact product of supplied floor factors; two 150 bps
   changes imply 3.0225%, compared with one 200 bps change (2%). A minimum
   permitted tariff change does not guarantee realized rates, demand,
   profit or an inflation-indexed annuity. Review actual tariff decisions
   and diversion/elasticity; if contract permits rather than mandates an
   increase, distinguish the permitted floor from implementation.
3. **Attribution.** Reconcile completed projects by stable unique ID and
   cost scope. Record lease, federal/formula public, other contributions
   (no overlapping classification); unknown amounts are not zero.
   Categorize exclusively as lease-only, federal/formula-only, co-funded,
   other non-lease, unresolved, not completed or completion unverified.
   Keep sources and amounts for every co-funded item; never count the
   same project twice or infer causal necessity from a funding tag.
   Public formula/federal funding must not include lease proceeds passed
   through an intermediate public fund. The program cannot discover
   omitted projects, verify completion or detect falsely distinct IDs.

The scenario matrix accepts exactly low/base/high, separate toll growth and
discount assumptions for both paths, and comparable signed NPVs only on
a supplied common basis. It discloses sign reversal; it does not compute
NPVs from cash flows, scenario probabilities or discount rates. Choose a
risk convention before evaluating results; retain the entire series
including unfavorable scenarios and independent objection responses.

## Formal boundaries and regressions

The named Lean results establish: each legal grade contributes at most
two points; a completed eight-dimension score is bounded by 16; improving
the realistic public baseline cannot improve the relative concession
advantage, and can reverse it; identical investor losses can coexist with
opposite comparative public advantage; the proceed screen requires its
score band and is blocked by unresolved baseline or advantage,
nonpositive advantage, or a stale amendment review; committed positive
cash is not cash received; identical state cash and gross operator tolls
do not identify net operating yield; two 1.5% floors compound above
a 2% one-year floor, and gross revenue may fall despite a price rise;
unknown sources do not establish exclusive funding, mixed sources are
co-funded, and equal project costs need not share attribution.

Concrete cases exercise all three score bands, 13/16 boundaries,
unknown grades, high-score gate failures, version changes and funding
categories. Python regressions exercise all 3^8 = 6,561 complete vectors,
each unresolved grade and gate, signed NPV reversals, matched matrix
defects, future commitments, missing coverage, duplicate IDs, overlapping
toll spans, exact floors and attribution. Lean and Python are related
advisory models, not a proven refinement, a financial model, or legal
enforcement. The user's rubric is adopted as a proposed standard rather
than a factual score for Indiana.

Run `python3 -m unittest discover -s tests -v` and
`bash formal/check.sh` using the pinned Lean 4.19.0 toolchain.
