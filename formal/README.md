# What follows from the premises?

[Authority at the point of decision](GOVERNANCE.md) states the assumptions behind eight safeguards for governance handoffs.

[Book I](Eosphorus.lean) studies evidence, inquiry, authority and competing promises. [Book II · Continuity of responsibility](CONTINUITY.md) studies the transfer of open work and the power to decline contact. [Book III · The Anatomy of Power](POWER.md) examines the first opportunity to act, practical vetoes, custody, coverage, the reach of a correction, the boundary between measurement and assessment, what a replay receipt must retain and what a recovery point cannot say about events after its cut. All three books use Lean's standard library. From the repository root with Lean 4.19.0 and Python 3.11 or later, run the complete suite.

```sh
bash formal/check.sh
```

For Book I alone, run `lean -DwarningAsError=true formal/Eosphorus.lean`. Each proof module prints the axiom dependencies of its named results. The general existence arguments and some later proofs, including the reservation results, use classical choice. Some equality proofs use propositional extensionality and quotient soundness. The finite Python search constructs its answers by enumeration.

[Typed relational coherence](TYPED_COHERENCE.md) distinguishes relation semantics, finite joint feasibility and ordinary identity.

[Statutory change](STATUTORY_CHANGE.md) tests continuing responsibility, the limits of a vote and a renumbered repeal range.

[Frontier warrant](FrontierWarrant.lean) tests exact authority, scope, capacity coverage, incident freshness and independent oversight as necessary conditions; it is not an AI safety proof.

## The problem of the same record

[A receipt after the deadline](UNCERTAIN_EFFECT.md) asks who must continue the inquiry when the first office goes quiet. A new signature can authorize a person to act. What makes it safe to act twice?

Let **H** be a set of possible histories, **r(h)** the public record of a history and **y(h)** the fact we want to know. If two histories share a record and differ on that fact, a reader restricted to the record receives the same input twice. Its single answer cannot be right in both histories.

Action poses a different problem. Let **W(h,a)** mean that act **a** meets the defended requirements in history **h**. We can act using the record alone exactly when each record admits an act that works in every history that produces it. We need not work out which history occurred to find such an act.

| Lean declaration | What it establishes |
| --- | --- |
| `no_decoder` | A pair of indistinguishable histories with different target values rules out a perfectly accurate deterministic reader. Probabilistic estimates remain possible. |
| `act_from_record_iff` | A total plan exists exactly when there is a common act for each record. |
| `Room.privacy_with_access` | With the ground-floor room available, one venue works for both access requirements even though an empty record cannot identify the requirement. |
| `Room.lost_room` | With that room unavailable, neither listed venue works for both histories. Other buildings lie outside the example. |

## What does another question buy?

For one prior record let **Q(h)** be the possible replies in history **h**. Let **A(h,q)** be the acts that remain feasible and permissible after asking and receiving **q**. Asking can cost time or expose someone. Evaluate these acts after accounting for that cost.

A plan assigns one act to each reply. A guarantee exists precisely when every reachable reply has a common act for all histories that could have produced it.

$$
\exists f\;\forall h\;\forall q\in Q(h),\ f(q)\in A(h,q)
\quad\Longleftrightarrow\quad
\forall q\;\exists a\;\forall h,\ q\in Q(h)\Rightarrow a\in A(h,q).
$$

**Proof.** Read a proposed plan at each reply to get a witness for the right side. Conversely, choose one common act for each reply. Those choices give a plan. The difficult part of applying this result is defending the histories and the permitted acts entered into the table.

| Lean declaration | What it establishes |
| --- | --- |
| `inquiry_iff` | The equivalence above, allowing several possible replies per history. |
| `silence_bound` | If silence can arise in every history and the acts available after silence were already available before asking, any guaranteed plan yields a common act before asking. Take its response to silence. |
| `fewer_histories` | Holding feasibility fixed, a witness for a larger set works on a subset. The reverse can fail when a newly heard person supplies a missing possibility. |

**Scope.** For civic use require a nonempty set of histories, at least one candidate act, and a possible response in every history. The Lean equivalences quantify over all records or replies including unreachable ones, where a total function still needs some value. The premises of the equivalences allow empty types. The [Python exercise](../inquiry.py) rejects empty inputs, checks reachable replies only and returns all common offers. With a nonempty action set, an unreachable reply can be assigned any act. Python's feasibility table is a separate finite illustration. There is no machine-checked proof of correspondence between the programs.

The test says nothing by itself about whether asking is permissible, how likely silence is or which risk to take if no guarantee exists. Failure of a guarantee need not justify refusing service.

## Minimum message vocabulary

For a fixed set of admissible acts, a menu covers the possible histories
when each history has at least one workable act in the menu. Assume a
nonempty set of histories, a finite menu, a respondent who knows a workable
act, a freely chosen reliable message vocabulary, and no delay, refusal,
capacity competition or other cost caused by the message. A message is
decoded to one act.

`message_image_covers` proves that a successful vocabulary's decoded
image covers the histories, and conversely. `message_budget_lower_bound`
shows that a lower bound on cover-list length is also a lower bound on
vocabulary-list length (use distinct labels for the latter). Since
`cover_is_own_vocabulary` realizes any menu using its acts as labels,
an attained minimum cover size is exactly the minimum vocabulary size
under these assumptions. For a fixed finite catalogue, restrict acts
to that catalogue. Coverage is of supplied histories, not discovered ones.

The Python `minimum_message_menu` enumerates subsets of named acts in
increasing size, returns one minimum cover or `None` if a history has
no workable act, and rejects vacuous or non-Boolean inputs. Exhaustive
three-by-three tests compare it with decoder enumeration. No efficiency
or refinement theorem is asserted.

Message count is not entropy, sensitivity, practical privacy, question
count, or admissibility of collecting a response. Silence, delay,
respondent uncertainty, changing feasibility and shared resources can
invalidate the construction. The more general inquiry test above
remains appropriate when replies may be uncertain or unavailable.

## From a report to public power

A claim fixes subject, verb, object and occasion. The ledger is a relation between that claim, an origin and a side. A clear claim has at least one supporting origin and no opposing origin in this ledger. This deliberately simple rule does not check the truth of any witness. Neither repeated spelling nor a new document ID establishes an independent source.

| Lean declaration in `Relations` | What it establishes |
| --- | --- |
| `repeat_changes_nothing` | Entering an already recorded triple leaves the ledger unchanged. A second publication could still matter for exposure or repair. |
| `one_origin_is_insufficient` | If all support traces to one origin, there cannot be two distinct supporting origins. Distinct origins can still be dependent. |
| `objection_blocks_clearance` | An opposing entry defeats clearance under this rule. It need not disprove the claim. Deciding the objection lies outside the model. |
| `evidence_does_not_transfer` | For any two distinct claims there is a ledger that clears the first and fails to clear the second. A substantive inference rule would need additional justification. |
| `clear_record_does_not_decide_authority` | Hold a clear file fixed. A current and a revoked mandate give opposite results for the same act at the same instant. |

An act in the office model names an officer, matter and revision. Assume the matter and revision uniquely identify the proposed action. Dates are inclusive and revocation takes effect at its recorded instant. An unresolved work item keeps its due date, objections and losses. Here acceptance is supplied as a Boolean. [Book II](CONTINUITY.md) checks the assignment, authority, resources and remaining time before using this update. These fields cannot authenticate a signature, assess competence or confer legitimacy.

| Lean declaration in `Office` | What it establishes |
| --- | --- |
| `refusal_keeps_owner` | A refused handoff leaves the entire work item unchanged. |
| `continuity` | Passing work leaves the deadline, objections and losses intact whether or not it is accepted. |
| `successor_needs_authority` | A mandate specific to the old officer cannot authorize a different successor by transfer of work alone. The successor could hold a separate valid grant. |
| `revoked_blocks` | A mandate fails from the instant of its recorded revocation. |

## The order of the promises

The [two-resident case](../cases/hearing.md#the-promise-made-twice) exposes a change in quantifiers. Each resident needs one slot. The two possible schedules exchange which resident needs the early one. Let **B** range over exclusive advance reservation books, **p** over residents and **h** over schedules. Write **S(B,p,h)** when the book protects that resident's required slot.

| Declaration in `Shared` | Claim | Result |
| --- | --- | --- |
| `each_resident_alone` | For each p there exists B such that for every h, S(B,p,h). | True |
| `each_schedule_separately` | For each h there exists B such that for every p, S(B,p,h). | True |
| `no_single_advance_book` | There exists B such that for every h and p, S(B,p,h). | False |

The first two witnesses may depend on a person or a schedule. The third would need one book fixed before the schedule is known. An open sitting or reserve capacity would change the action space. This counterexample says nothing against those alternatives.

## Ways to challenge the formalization

Propose a case where the right to act attaches to an office and persists across a change of holder. Model that commission separately and say how a successor proves incumbency. Or show that asking a question creates a new entitlement even if the respondent declines. In the latter case, check exactly which hypothesis of `silence_bound` has changed.

For a stronger challenge, find a result that remains true and a defensible interpretation under which following it still harms someone. That would locate a missing premise rather than a proof error.

[Disputed credit](CARE.md) extends the Book II handoff with an independent reviewer and dated, competing reports.

[Payment selection](SELECTION.md) tests which instructions were eligible when the office chose and which still qualify.

[Warning, protection and fault](WARRANTS.md) checks the scope of a proposal and the time left to act after an objection.

[Correction and access](CORRECTION.md) checks permission to contact, evidence of timely access and the status of each decision that used an old version.

[Reservation](RESERVATION.md) tests one shared hold against simultaneous claims to the same remainder. The suite includes two executable mutation probes.

[Refusal and service](REFUSAL.md) asks when a common award rule preserves what a household was owed on either answer.

[Succession](SUCCESSION.md) examines a restart, retirement of an old approval and the limited role of an accepted coordinator.

[Recovery](RECOVERY.md) separates a durable archive from an audience's live grant and a stored prefix from events after its cut. Revocation can preserve the observation, objection and receipt without allowing restart to revive the old permission; it does not decide whether a post-cut effect occurred.

[After refusal](AFTER_REFUSAL.md) keeps contact permission, an open duty and act-specific authority separate. It proves neither that a duty exists nor that an office may settle, publish or renew contact.

[Question fit](QUESTION_FIT.md) keeps a receipt's basis and value attached to the claim it supports. Numerical agreement alone cannot substitute for the requested source basis.

[Measurement and assessment](MEASUREMENT.md) keeps an observed value separate from a neutral, permissive or blocking interpretation. Matching measurements do not transfer a warrant.

[Public criteria and hidden scores](PUBLIC_CRITERION.md) tests whether publicly indistinguishable candidates can receive opposite hidden outcomes. It does not require publication of test cases; it requires the claimed public criterion to determine the score.

[Research promotion](RESEARCH_PROMOTION.md) binds an internal gate to its
revision, scope, metric and comparator. It shows why passing that gate does not
establish even a deliberately spare physical-support predicate, and why a
failed required gate or a scope mismatch blocks the local promotion.

[Bounded claims](BOUNDED_CLAIM.md) bind an interval result to its revision,
range, continuum check, replay and recorded assumptions. They preserve the
difference between endpoint checks, complete finite coverage and recurrence
beyond every finite cutoff.

[Input and observation binding](OBSERVATION_BINDING.md) separates the input
named in a request from the input actually applied, and a last recorded sample
from a target-time value. It supplies fallback and stale-sample countermodels
without claiming that either occurred in an uninspected system.

[Score boundary](SCORE_BOUNDARY.md) distinguishes weak-order agreement, pointwise
score agreement and threshold agreement. A common translation preserves ranks
but can change eligibility at a fixed threshold; translating the threshold too
preserves that mathematical test, not its legitimacy.

[Parameter binding](PARAMETER_BINDING.md) separates an applied value from a
scale printed in a report. It shows why a display-only change cannot constitute
a matched parameter contrast, even when both records are internally coherent.

[Failure accounting](FAILURE_ACCOUNTING.md) keeps a failed-gate union,
instability and numerical-guard contact as distinct supplied counts. A
well-formed tally need not make the categories equal, and equal totals would
still not identify the same underlying rows.

[Artifact admission](ARTIFACT_ADMISSION.md) keeps a declared identifier
separate from an available payload, a retained record separate from admission
under a supplied contract, and an empty failure list separate from a direct
failure-path test.

[Artifact identity](ARTIFACT_BINDING.md) keeps presence and non-emptiness
separate from matching payload, format and source-revision observations. It
also refuses to treat equal blank fields as bindings.

[Study registration](STUDY_REGISTRATION.md) keeps a prepared protocol,
external registration, an executed real-model matrix and a finalized analysis
as separate supplied states. It counts retained non-completions in the ledger
while refusing to promote a dry run with zero real-model calls.

[Council scores and action](COUNCIL.md) keeps an aggregate finding separate from checked case evidence, detector lineage, unanswered objections and current authority. Equal scores do not transfer readiness for action, and different grouping keys need not denote different source families.

[Hazard screens](HAZARD_SCREEN.md) keep a conservative matching trigger
separate from the conditions named by later findings. Equal triggers can
accompany opposite consent, correction-loop and depletion findings.

[Regression gates](REGRESSION.md) keep successful process completion separate from clean comparisons. A zero exit code can coexist with a reported mismatch; the proposed narrow gate requires both supplied conditions and does not validate the baseline.

[Validation warrants](VALIDATION_WARRANT.md) keep internal rubric conformance
separate from evidence binding, independent review and scope fit. Equal
conformance states can accompany opposite local warrant states.

[Verification scope](VERIFICATION_SCOPE.md) keeps receipts indexed by revision,
target, inputs and artifact; separates public fixture integrity from withheld
evaluation and executed observations; allows a failed larger run to preserve a
supplied completed target; and exhibits a workload-dependent performance
reversal.

[Attested state](ATTESTED_STATE.md) keeps status labels separate from artifact, revision, actor, authority, dependency and workload bindings. It also separates performed observations from values exported into receipts.

[Corroboration scope](CORROBORATION_SCOPE.md) requires independence and proposition fit separately, constrains proposer-controlled selectors and prevents unverifiable or scope-limited states from being promoted to authorization.

[Execution boundary](EXECUTION_BOUNDARY.md) separates an approved proposal from the exact operation and observed effect, requires a durable authoritative state for modeled replay freshness, and prevents persistence from silently upgrading provenance.

[Telemetry bounds](TELEMETRY_BOUNDS.md) require an expected receipt population and checked fields, and widen a violation upper bound when candidate actions remain unresolved.

[Review agreement and coverage](REVIEW.md) shows that matching labels can share an error and that a strong occurrence total can leave a person represented once entirely uncovered.

[Receipt commitments](COMMITMENT.md) distinguish a digest label from an adequate commitment to decisive settings, an evidence locator from a resolvable reference, simulation repetition from field observation, and declared structural closure from semantic adequacy or an exact inventory.

[Contract lineage](CONTRACT_LINEAGE.md) separates exact acceptance under the
current contract from retained review under an older decoder. Equal payloads
need not identify equal archive bytes, and a new label cannot promote an old
verification.

[Historical authority](AUTHORITY_HISTORY.md) selects supplied grants at the
query time. Retaining a future replacement cannot erase an older active
candidate, and overlapping candidates must be surfaced rather than decided by
global sort order.

[Budget continuity](BUDGET_CONTINUITY.md) keeps a grant's issue time and
cumulative use outside the individual request. Reissuing a TTL at every query
cannot demonstrate expiry, and per-request checks from zero do not enforce an
aggregate operation cap.

[Respite](RESPITE.md) derives a bound for uninterrupted time and tests the limits of summary figures for fixed appointments and changes in work.

[Shared time](TOGETHER.md) tests individual access, pairwise compatibility and a common appointment under a return deadline.

[Two appeals](URGENCY.md) gives necessary and sufficient conditions for one reviewer to finish two ready cases before their respective cutoffs.

[Method choice](METHOD.md) characterizes when two averages coincide and bounds the earliest dispatch under a two-slot response rule.

[Before dispatch](DISPATCH.md) tests whether a delayed authorization or a lifted stay can revive an outdated clearance after new evidence arrives.

[Timing at the reporting cutoff](HORIZON.md) distinguishes timely, missed and undecided obligations and bounds what a later observation could change.

[Distribution of delay](DELAY.md) shows why equal total lateness with fewer misses forces a tradeoff across matched jobs.

[Checked names](NAMES.md) gives sufficient conditions for transferring a verified identity and constructs an alternative assignment when a whole group goes unchecked.

[What a record can establish](INTAKE.md) characterizes answerable questions, exhibits a lost objection at every finite intake limit and connects a delivered hold to the dispatch proofs.

[Which two witnesses?](WITNESSES.md) distinguishes a separate pair of accounts from a comparison of all their origins at once.

[Relational care](RELATIONAL_CARE.md) separates gifts and actual deliveries from independent capacity, exact undertakings from third-party reliance, and common opportunities from attendance. The formal predicates do not decide whether love or communion exists.

[Hindrance](Hindrance.lean) · [Book III example and limits](../book/III/hindrance.md) · pointwise burden, mandate and receipt.

[Settlement reporting](SETTLEMENT_REPORTING.md) separates the repeatable
job flag from the non-idempotent aggregate and models competing late
completion and refund guards.

[Reference binding and reconciliation](REFERENCE_BINDING.md) distinguish a record from its supplied referents and arithmetic balance from a uniquely identified repair.

[Affiliation projection](AFFILIATION_PROJECTION.md) distinguishes weighted pair counts from joint group membership and touched links from links with no surviving support.

[Passage accounting](PASSAGE_ACCOUNTING.md) separates charged visits from supplied unit costs and demonstrates partition-dependent target-hit rankings.

[Inquiry coverage](INQUIRY_COVERAGE.md) distinguishes an assignment label and an empty return from a bounded negative finding, with a countermodel for identical partial observations.

[Request origin](REQUEST_ORIGIN.md) separates an authentic endpoint from an independently warranted initiation claim.

[Evidence alternatives](EVIDENCE_ALTERNATIVES.md) separates designated retrieval hits from supplied complete evidence routes.

[Phase receipts](PHASE_RECEIPTS.md) distinguish matching a later projected
digest from preserving and checking each phase-specific commitment.

[Comparison cells](COMPARISON_CELLS.md) separate changes in method from changes in editorial aid, and retain missing contrasts.

[Temporal overlap](TEMPORAL_OVERLAP.md) distinguishes impossible, possible
and guaranteed overlap under supplied bounds on effective endpoints.

[Package vote](PACKAGE_VOTE.md) distinguishes a roll call on a bargain
from a preference profile on an individual component.

[Overlap accounting](OVERLAP_ACCOUNTING.md) gives sharp conditional bounds
for the union of two additive totals with an unknown common amount.

[Notice coverage](NOTICE_COVERAGE.md) distinguishes reported deliveries from coverage of specified duty, content and time windows.

[Retention scope](RETENTION_SCOPE.md) distinguishes an inspected residual-copy inventory from satisfaction of both disposal and restricted-preservation duties.

[Recusal scope](RECUSAL_SCOPE.md) separates replacement signatures from coverage of checked decisive stages and the absence of supplied barred controllers.

[Deliberation assent](DELIBERATION_ASSENT.md) distinguishes initial readings and a recorder's conclusion from checked documented unanimity on the final revision.

[Evidence-class coverage](EvidenceClassCoverage.lean) distinguishes
each entity having some qualifying record from there being one class
qualifying for every entity. Equal represented identities and equal
distinct cell counts cannot certify uniform coverage. The
[Python exercise](../evidence_class_coverage.py) preserves missing cells
by predeclared class and rejects empty rosters. Its qualification
labels are externally supplied; neither source comparability nor
the Python-to-Lean refinement is established. Empty quantified
rosters are logically vacuous in Lean, not a positive audit in Python.

[Rework accounting](ReworkAccounting.lean) shows that an aggregate count
and roster size do not determine whether all case counts meet a cap.
The per-entry bound implies the aggregate bound but not conversely.
The [Python exercise](../rework_accounting.py) rejects empty rosters
and duplicate or out-of-roster event identifiers and preserves zero
counts. Case identity, rework necessity, window, record completeness
and the justification of any cap are external questions. Neither
the fairness of equal counts nor a Python-to-Lean refinement is proved.

[Representation scope](RepresentationScope.lean) separates a presented
claim of representation from a supplied independently checked grant or
denial for its exact actor, principal, role, act and occasion. Neither a
duplicate confirmation nor an unchecked or different-scope receipt
resolves contrary evidence. The [Python exercise](../representation_scope.py)
preserves unresolved and conflicting cases. The authority, check,
evidence completeness and applicable law remain external; the model
does not establish a real-world relationship or prove a refinement.

[Non-objection](NonObjection.lean) distinguishes affirmative grants
from a checked reviewer non-objection and from silence under a chosen
two-office rule. The same reviewer message can accompany readiness or
lack of readiness. Verified standing authority can replace a new grant,
but does not replace explicit clearance in this particular rule. The
[Python exercise](../nonobjection.py) checks scope, office and receipt
kind, preserving the effect of outstanding checked objections. Other
authorization regimes, grant validity, withdrawals, evidence
authentication and execution duties remain external; no refinement
or real-world clearance is proved.


[Question agreement](QuestionAgreement.lean) compares two supplied
readings only at the specified assignment and reader pair. The same
old agreement is consistent with agreement or disagreement on a
revised question; a missing pair is distinct from two unresolved
answers. The [Python exercise](../question_agreement.py) retains
missing pairs in a frozen nonempty roster and rejects duplicate target
returns. Correct question identity, semantic equivalence, actual
packet and rubric binding, independence and label validity remain
external. The model does not establish accuracy or a Python-to-Lean
refinement.


[Option menus](OptionMenu.lean) fix one occasion and condition supplied
feasible-outcome menus on a witnessed outcome. Identical observations
can coexist with necessary or excluded alternatives; a mixed family
leaves the alternative merely possible. An inconsistent family is
separate from exclusion. The [Python exercise](../option_menu.py)
checks all sixteen families over two outcomes. Menu completeness,
semantic and occasion alignment, practical feasibility, lawfulness,
responsibility and probability are not established, and no refinement
is asserted.


[Availability windows](AvailabilityWindow.lean) count distinct supplied
units by inclusive activation dates (distinctness is a roster
assumption, not encoded in the list of dates). The count is monotone
in the cutoff; identical horizon counts can conceal different present
counts. The [Python exercise](../availability_window.py) rejects
duplicate unit identifiers and partitions a fixed roster by cutoff.
Neither establishes activation, expiry, cancellation, legal power,
liquidity or a Python-to-Lean refinement.


[Cumulative relief](CumulativeRelief.lean) separates the current
installment from the supplied cumulative target and earlier credits,
and one transfer from multiple warranted recognitions of the whole
receipt. The [Python exercise](../cumulative_relief.py) preserves an
excess rather than inventing a negative payment, and rejects repeated
identifiers. Targets, recognition warrants, receipt authenticity,
rounding, resource availability, lawfulness and refinement remain
external.


[Restriction duration](RestrictionDuration.lean) counts covered ticks in a
supplied window with no duplicate ticks. Five finite examples distinguish
a per-order limit from a cumulative one, splitting from interruption,
overlap from addition, and clipping from whole-order duration; the empty
window has zero burden. The [Python exercise](../restriction_duration.py)
merges clipped intervals without enumerating ticks, rejects duplicated
order identifiers and mismatched subject/scope, and reports both union
and uninterrupted duration. The applicable cap, scope equivalence,
complete intervals, effectiveness, time units, legality and proportionality
remain external. No Python-to-Lean refinement is asserted.


[Pooled origin](PooledOrigin.lean) characterizes every possible
two-category allocation of one withdrawal, proves the endpoints attainable
for a sufficient balance, rules out overdraw, and exhibits non-unique and
unique cases. The [Python exercise](../pooled_origin.py) returns the
inclusive interval and rejects invalid or insufficient balances. The
supplied categories must be exact, disjoint and exhaustive immediately
before the withdrawal; restrictions, other transactions, legal tracing
rules, source authenticity, purpose and recipient knowledge are external.
No Python-to-Lean refinement is asserted.


[Correction stability](CorrectionStability.lean) restricts any claim
of invariance to a nonempty supplied scenario list, rejects missing
or changed required replays, and proves that stability of a full
specified value entails stability of a projection (not conversely).
An elementary disjunctive rule is stable under either individual
ground's loss, not their joint loss. The [Python exercise](../correction_stability.py)
tracks supplied disposition, amount and delay separately, withholds
stability credit for incomplete scenario coverage, and retains observed
differences. Scenario validity, independence, complete material fields,
units, real counterfactuals and correction or review duties remain
external. No Python-to-Lean refinement is asserted.

### Two-trigger stop clauses

[StopConditions.lean](StopConditions.lean) compares two stipulated Boolean
rules: stop when either predicate holds versus stop only when both hold.
The latter implies the former; their differences occur precisely on mixed
inputs, despite agreement at the two uniform endpoints. With an unknown
observation, each completion is admitted; the remaining known input can
force a result in some cases, but not in others. The
[Python truth-table exercise](../stop_conditions.py) keeps compatible
differences and unresolved observations visible. It does not interpret
an actual instrument, justify its scope, establish predicate truth or
independence, confer authority, or prove implementation refinement.

### Permission and uniqueness

[PermittedChoice.lean](PermittedChoice.lean) distinguishes a supplied
permission judgment from being the only permitted option in a checked
scope. A known distinct permitted alternative defeats uniqueness
regardless of completeness; the positive uniqueness result requires
checked scope and all supplied alternatives barred. An empty list is
not proof of complete scope. The [Python exercise](../permitted_choice.py)
uses a finite list with explicit unresolved verdicts. The criteria, their
authority, the distinction and feasibility of options, completeness,
assessment correctness and duties of comparative judgment are external.
Neither permission nor uniqueness proves optimality or authorizes action.
No Python-to-Lean refinement is asserted.

### Resource floor and individual consequences

[HardshipScope.lean](HardshipScope.lean) proves a crossing criterion
for a supplied nonnegative balance, floor and loss, with no debt or
other concurrent resource change. An already unmet floor is not a
new crossing; a loss leaving the balance exactly at the floor is not
a crossing either. Two fixed balances can incur equal aggregate loss
but different numbers of new shortfalls under distinct allocations.
The [Python exercise](../hardship_scope.py) separates preexisting,
new, retained and unresolved cases; it reports a conservative count
interval for unresolved cases, not a distribution or joint feasibility
claim. A stipulated floor is not a universal measure of human need.
Choice of resource, units, time, identities, floor, other constraints,
indirect harms and access to private evidence need independent warrant.
No legal test or Python-to-Lean refinement is asserted.

### Conditional release and receipt

[ConditionalRelease.lean](ConditionalRelease.lean) proves that recognition
under the stipulated residual-release rule requires each of four
observations and a positive original payment gap. Full payment and
residual-release recognition are distinct; an identical pair of cash
amounts can have different recognition outcomes. The
[Python exercise](../conditional_release.py) distinguishes verified false
from missing observations, records credited cash separately, and never
makes a release into a payment. It models neither legal enforceability
nor every possible route to discharge: automatic expiry, other authority,
partial releases, disputes, other remedies and duties require separate
judgment. No formal refinement from Python to Lean is asserted.

### Joint review capacity

[ReviewCapacity.lean](ReviewCapacity.lean) proves total and shared-worker
capacity bounds for two duties and two workers in a fixed window; it
constructs allocations for a shared eligible worker with sufficient
budget or two separately eligible workers. Both duties may fit
separately while no joint allocation fits; identical budgets and
demands can admit different allocations under different eligibility.
[The Python exercise](../review_capacity.py) checks the two individual
bounds and the union bound (allocate exclusive resources first and
then draw remaining requirements from shared resources). Its tests
compare with exhaustive allocation on small integer instances. The
Lean results are narrower than the Python criterion; no general
refinement or scheduling theorem is asserted. Real capacity needs
verified people, qualifications, units, availability and costs,
including other workload, interruptions, independence and time for
appeal. Feasible assigned work does not establish adequate review.

### Broad and narrowed negative claims

[ScopedDenial.lean](ScopedDenial.lean) combines the occurrence statuses
of a retained category and its complementary category in a stipulated
bounded scope. Broad absence requires both to be established absent;
a verified counterexample in either suffices for broad presence.
The same retained absence is compatible with each broad outcome,
so a classifier from only the narrow assessment cannot settle the
broad question. [The Python exercise](../scoped_denial.py) retains
both assessments, distinguishes unresolved from established absence,
and rejects untyped implicit statuses. All nine combinations are
regression-tested. Scope, membership, evidentiary completeness and
conflict resolution are externally supplied; this is neither a test
of honesty nor a rule for construing testimony or legal denials.
It does not infer occurrence from a label, a lack of search hits,
or the fact of a later clarification. No Python-to-Lean refinement
is claimed.

[AssessmentAmount.lean](AssessmentAmount.lean) distinguishes the displayed
natural number from a supplied determination. Pending and determined-zero
can display the same number; a discrepant row is not silently repaired.
An exact total requires a stipulated complete roster and every row to
resolve. An empty complete roster differs from an empty incomplete one.
The [Python exercise](../assessment_amount.py) keeps the original fields
and an explicit completeness flag. Both require externally warranted
determinations, matching units and scope, and disjoint comparable items.
Neither determines the applicable instrument, verifies its amounts,
or proves receipt or liability.

[NetMovement.lean](NetMovement.lean) separates additions, releases, net
and gross. A common offset preserves net while increasing gross;
zero net admits arbitrarily large gross movement. Swapping named
recipients leaves the combined magnitudes unchanged. The [Python
exercise](../net_movement.py) also rejects repeated row identities,
withholds unresolved totals and retains zero-valued row counts.
Unique identities alone do not establish a valid version roster.
These statements concern same-measure signed changes, not cash,
legal disposition or authority; the two implementations are not
claimed to refine one another.

## Responsible urgency

[ReformReview.lean](ReformReview.lean) and [ReformReviewCases.lean](ReformReviewCases.lean) keep ordinary reform, bounded delay and a separately justified preservation measure independent. Equal aggregate service does not imply continuity across two windows. [Scope and tests](REFORM_REVIEW.md).

## Long-duration concession review

[ConcessionReview.lean](ConcessionReview.lean) and [ConcessionReviewCases.lean](ConcessionReviewCases.lean) separate the eight-dimensional ordinal band from positive comparative value, independent safeguards, current authority and revision-specific audit. Cash received, promised payments, gross tolls, tariff floors and funding allocation have distinct meanings. [Rubric, scope and amendment tests](CONCESSION_REVIEW.md).

## Public works review

[PublicWorksReview.lean](PublicWorksReview.lean) separates the headline cost change from a checked common-scope bridge and horizon funding from payment-cutoff coverage. [Scope, counterexamples and tests](PUBLIC_WORKS_REVIEW.md).

## Phase-specific readiness

[StageReadiness.lean](StageReadiness.lean) shows why equal aggregate land readiness, forecast and funding deadline do not identify an immediate workfront's readiness. It distinguishes negative from unresolved findings, verifies the stipulated three conditions and roster, and binds receipts to condition, revision and decision-time availability. [Scope and tests](STAGE_READINESS.md).

## Loss allocation and incentives

[LossAllocation.lean](LossAllocation.lean) proves a strict preference-reversal threshold under a stipulated risk-neutral two-state comparison. Equal or zero good-state receipts can conceal different contingent incentives. Common fees preserve the supported ranking, while a differentiated fee can remove the illustrative reversal. [Model, scope and tests](LOSS_ALLOCATION.md).


## Essential-service reform and residual duties

[ServiceReform.lean](ServiceReform.lean) and [ServiceReformCases.lean](ServiceReformCases.lean) check cohort/window coverage, symmetric audits, human review, non-delegation and closure distinct from operational recovery. [Scope and tests](SERVICE_REFORM.md).

## Forecast scope and commitment review

[ForecastWarrant.lean](ForecastWarrant.lean) and [ForecastWarrantCases.lean](ForecastWarrantCases.lean) distinguish appropriation and lifecycle claims, current revision and evidence window, independent adverse-scenario review and an exposure limit. [Scope and tests](FORECAST_WARRANT.md).

## Effective answerability

[EffectiveAnswerability.lean](EffectiveAnswerability.lean) studies review load, priority, continuing concerns, exact mandate and provenance. [Scope, adversarial exercise and comparison](EFFECTIVE_ANSWERABILITY.md).

## Effective exit and entrusted privilege

[EffectiveExit.lean](EffectiveExit.lean) tests dated prefix coverage, scenario completeness, protected dissent and scoped entrusted use; [scope and limitations](../book/III/34-the-door-that-must-remain-open.md).

[Forgiveness and independent responsibility](FORGIVENESS.md) distinguishes voluntary personal statements, independent dispositions, authority and continued assistance.

[Verification and accountability for risk](RISK_VERIFICATION.md) distinguishes corrected credentials, exact receipt coverage, expected-loss accounting and noncompensatory exposure limits.

## Material changes and continuing refusal

[TermsChange.lean](TermsChange.lean) separates exact-revision notice and consent, feasible continuity, portability, protected challenge, accountable ownership, time-limited emergency eligibility and independently observed remedy. [Scope and limits](TERMS_CHANGE.md).

### Correction reach and functional continuity

[CorrectionReach.lean](CorrectionReach.lean) models transitive **verified material reliance**, revision-bound receipts, independent review, observed disposition and unresolved objection. A separate reform gate requires mapped function, usable replacement, independent follow-up, protected dissent and observed outcome. Unknown inputs cannot certify either gate. The theorems are conditional on the supplied reliance relation and classified receipts; graph completeness, reviewer independence and real-world compliance are not proved. No automatic revocation follows.
