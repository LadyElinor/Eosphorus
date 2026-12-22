# The Anatomy of Power in Lean

[Book III](../book/III/README.md) · [Power.lean](Power.lean) · [Depot.lean](Depot.lean) · [ExecutionBoundary.lean](ExecutionBoundary.lean) · [Earlier proofs](README.md)

From the repository root run `bash formal/check.sh` with Lean 4.19.0. The script builds from source in dependency order and treats warnings as errors. It reports the axiom dependencies of each named theorem. The new modules contain seven principal results, four supporting results and 37 checked examples. All examples in this book use `by decide`.

The later [execution-boundary module](EXECUTION_BOUNDARY.md) is deliberately
separate from the original route and veto counts summarized in that sentence.
It adds seven named logical boundaries and six examples concerning exact
operation binding, witnessed effect, replay durability and persistence of
provenance. It authenticates none of the supplied premises.

The [budget-continuity module](BUDGET_CONTINUITY.md) adds a related boundary:
the clock and operation count belong to the grant, not to whichever request is
currently being evaluated. A TTL stamped anew at each evaluation never ages,
and two locally acceptable requests can exceed one advertised cap unless use
is accumulated under a stable grant identity.

The [annotation-binding module](ANNOTATION_BINDING.md) checks whether a dated annotation actually belongs to the exact record presented. It rejects conflicting short-key candidates instead of allowing input order to determine the displayed date. It does not authenticate tenure or mandate.

## The first opportunity

`Eosphorus.Power.earliest test n` searches integer ticks from zero through **n**, inclusive. `first_opportunity` proves by induction on the bound that the answer satisfies `First`.

- For `some t`, the tick is in bounds, the test succeeds there and it fails at every earlier tick.
- For `none`, the test fails at every tick through the bound.

At the next tick an earlier success is still the first. Only if the entire earlier interval failed can the new tick be the first. No assumption that availability persists is needed.

For a particular office and action, use `ready d r` as the test. A fixed Book II [duty](CONTINUITY.md) supplies the outcome, revision, tenure, access requirements and original deadline. The route supplies its lead office, date sufficiently informed, duration and a resource record for each possible start. Book II's `viable` checks the lead's authority, capacity and timely completion using this duration. It also requires a positive backup duration. This is a review of possible action while a duty is open. It makes no transfer.

`documented_start` extracts the information and finish bounds and excludes every earlier start. `usable_iff` characterizes a route still available from a given review date by the existence of a qualifying tick between that date and the deadline.

**Limit.** Enter dated evidence as it stood at each tick. `informed` is an input about a specific route. The program cannot establish what an office knew, what it should have discovered, or whether it owed a duty to act. Supply an explicit negative result only within the search you can defend. A failed test can reflect missing documentation.

## Power to withhold

Fix one outcome, one review date and a list of candidate routes. A route uses its lead and every other desk listed for it. `without` removes every route needing the specified office throughout the remaining window. Other routes are held fixed.

- `indispensable` compares the possibility of success before and after removal. At least one route must work beforehand.
- `alternative_defeats_necessity` supplies the counterexample test. A single listed, usable route that avoids the office survives removal.
- `effective_veto` proves an equivalence. The withdrawal test with a separately supplied ability to withhold succeeds exactly when that ability is present, at least one route is usable, and **every usable route** needs the office.

The last condition alone is true even of an empty list. This is why the initial feasibility check matters. The ability to withhold means effective control of the required input across these routes. Its legality, justification and exercise are separate questions.

| Variation in the fictional [depot](Depot.lean) | Result |
| --- | --- |
| Clerk informed by day 16, grant on 18, staff on 19, access from 20 | First start on 20. The board route opens on 21. |
| First filing on 24, six days to finish by 30 | Timely. A start on 25 is late. |
| Both routes need the treasurer, each uses a different second desk | Withdrawal by the treasurer defeats both. Removing either second desk alone leaves a route. Removing both also defeats all routes. |
| Independent commissioner can start on day 24 | The treasurer is dispensable. A day late, with the wrong grant, or still dependent on the treasurer, this escape fails. |
| Review on day 25 or empty list | No demonstrated veto. No modeled route can finish. |

**Limit.** This is relative to the listed routes and the supplied schedule, including future slots. A retrospective search can use an opening nobody could foresee. To test what a person could reasonably plan, enter only defensible options at the decision date and consider alternative histories as in [Book I](README.md). The other desks' contributions are stipulated. Only the lead's mandate and resources are checked. A withdrawal that opens a new route or changes other resources requires a different comparison.

## Copies and coverage

`Archive` gives each custodian a Book I ledger keyed by exact claim, origin and side. `origins` forgets who holds the record. `custody_not_corroboration` proves all three claims together.

1. Copying one custodian's holdings faithfully to another preserves the entire projected ledger.
2. Losing the only keeper of a specific entry removes that entry.
3. Making the copy at a different keeper before the loss preserves the entry.

This is stronger than equality of counts. Every claim, origin and side has the same presence immediately after copying. A faithful duplicate could still be useful evidence about an alteration made later. No independence of storage failures or authenticity of the entry is assumed by the projection.

`index covered world` reports a hit precisely for a covered item present in the world. For **a particular uncovered item**, `incomplete_coverage` constructs two worlds agreeing with the original index at every position. One contains the item and the other lacks it. Conversely, `covered_cell` proves agreement at any covered position. This latter guarantee depends on exact indexing inside the surveyed domain. It cannot certify the quality of a real search.

## Correction and review

`Notice` distinguishes the occasion of the underlying claim from the time a version reaches a particular office. `asOf` filters a list by recipient and arrival through the chosen day. `correction_preserves_history` proves that appending any batch whose entries for that office all arrive later leaves the earlier list exactly unchanged. Messages to other offices in the same batch need no time restriction. A newly found record of a **previously omitted earlier receipt** falls outside the premise and can warrant rewriting our reconstruction.

A `Decision` identifies its office, date and particular basis. A `Review` identifies both the decision and the notice reconsidered. `downstream_repair` proves that appending a higher revision of the same claim delivered after a recorded decision exposes a pending review when the original reliance is documented and no matching review is recorded. The corrected claim could change what we believe about an earlier event. It cannot by itself create evidence of reconsideration.

The concrete counterexample `Eosphorus.Depot.one_review_short` has a corrected source file, delivery to the office responsible for **both** decisions, a recorded review of one, and a second review still pending. Try the same exercise with a correction delivered only to the originating office. The delivery check for the downstream desk fails.

| At the treasury | What the register can establish |
| --- | --- |
| Days 20 and 21 | The brief and schedule rely on the original estimate, received on 16. |
| Day 22 | The issuer has a correction. Treasury still has the old notice. |
| Day 23 | The correction reaches treasury. Both decisions await review. |
| Day 24 | Review of the brief is recorded. The schedule still awaits review. |

**Limit.** `pending` detects a gap **after delivery**. A false result may mean the evidence of receipt or reliance is missing. Read `relies`, `delivered` and `reconsidered` separately. A correction in this model must arrive strictly after the decision. Use finer ticks if order within a day matters. A review on the arrival tick is allowed. Version numbers, identities, receipt and the asserted connection between a decision and its basis are supplied. No result establishes reversal, reimbursement, the restoration of a lost opportunity or a person's state of mind.

[Try the hearing](../book/III/09-inquiry.md) · [Sources and limits](../SOURCES.md#book-iii)

## Composing recorded transfer claims

[RouteBinding.lean](RouteBinding.lean) separates an office-level
connection from a two-leg scoped sequence. Each leg has an exact
case and issue, input/output state identities, a start and finish
on one supplied clock, and an external checked flag. The finite
examples preserve the same office projection but change case,
issue, intermediate state or chronological compatibility. In the
state example even the same case and issue do not determine
the result. A projection-only classifier cannot get both cases right.

The [Python exercise](../route_binding.py) extends the adjacent
comparisons to a supplied nonempty sequence. The Boolean result
is a conditional join of evidence, not proof of causation,
jurisdiction, delivery, completeness or real-world state identity.
Equal timestamps show compatibility, not exact order; legitimate
renaming or transformation requires a verified binding or additional
transition, not literal equality imposed upon unrelated schemas.
A failed join withholds a specific chain claim without proving
there was no route. No Python-to-Lean refinement proof is claimed.

## Reform and bounded delay

[Responsible urgency](REFORM_REVIEW.md) applies the preceding distinction between authority, possible routes and actual effects to the distinct ordinary reform, bounded delay and temporary preservation proposals. A failed wait screen cannot promote a reform, and a failed reform cannot justify indefinite delay. Service totals do not identify continuity.

## Concessions and the public alternative

The [concession review](CONCESSION_REVIEW.md) keeps a plausible modern public alternative and privately financed concession comparable, buyer distress distinct from public value, grades separate from authority, and amendments subject to fresh review. It treats tariff rights and exit conditions as consequential public power rather than merely immediate cash.

The [public works review](PUBLIC_WORKS_REVIEW.md) distinguishes matched cost changes, dated cash coverage and a lawful financing bridge from the headline estimate, funding horizon or authority to proceed.
