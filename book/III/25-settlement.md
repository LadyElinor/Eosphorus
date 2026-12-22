# XXV · One payment, two counts

An office pays a contractor once. The clerk returns the following morning
and reads the same payment notice again. The record still contains one
settled job; the reputation ledger now credits two payments.

The [pinned escrow demonstration](https://github.com/LadyElinor/agent-usdc-escrow/tree/2c68fef17eca2c871941ecc0a8249bcda113e76f)
separates a terminal contract flag from an event-derived dashboard. Replaying
a release event sets the same flag again but increments a separate counter
and volume again. A register of unique, authenticated events, updated in
the same durable transaction as its projection, can prevent that particular
error. It must also account for revisions, omitted intervals, interrupted
work and the scope of the source. The ledger is not the event.

The contract lets a third party finalize settlement under published guards,
reducing dependence on either party paying for that last step. That is an
interesting distribution of power. It also lets only the provider declare
completion, and an expired but unsettled, accepted job still admits both
completion and refund: whichever permissible transition happens first
closes the other door. The deadline is therefore not automatic return of
funds. A guarded action can be legitimate within an agreed protocol without
settling every issue of quality, reliance, recourse or actual delivery. A
mock receipt is not evidence of a real service.

One may genuinely want a narrowly defined, fast, inexpensive settlement
protocol, without a costly arbitration system. The price of that choice
should remain visible to both parties. A wider institution should not call
the ledger's closure the end of a duty when someone still has a warranted
claim. Nor should it infer consent to broader authority from acceptance
of this one agreement.

**A payment may close an account without closing a question.**

[Formal distinction](../../formal/SETTLEMENT_REPORTING.md) ·
[Source review and limitations](../../integration/notes/ESCROW-001.md)

## Which entry was wrong?

A ledger lists disbursements of 60 and 50 units against a declared
total of 100. The excess is 10. Even granting a very strong assumption
that exactly one of the three fields is wrong, the arithmetic does not
say which: either line could be reduced by 10, or the total could be
110. A balanced ledger can equally hide compensating errors.

A responsible reconciliation preserves the reported values and the
calculations, then requests the dated underlying account, payment
records and relevant delivery evidence. Reconciliation may require
different evidence from accounting correctness or lawful authorization.
If the total is independently authenticated, a total-only repair can be
eliminated, but two plausible row repairs may remain. If a legally
material decision depends on the amount, record the unresolved alternatives
and the person responsible for choosing among them on evidence.

See the [invented two-ledgers exercise](../../cases/two-ledgers.md).
The [small formal model](../../formal/REFERENCE_BINDING.md) makes
non-uniqueness explicit; it does not attribute an error to a person.

Suppose both an original award and a later amended award list the
same erroneous subtotal. Repeated printing does not independently
validate it. Compare each component, the sum calculated from those
components, the operative directions, and the actual change between
versions. Keep every discrepant reported value visible. An arithmetic
correction can improve our account without constituting authority to
change the obligation; if the instruction itself is ambiguous, refer
the unresolved question to the responsible decision-maker.

Likewise a single loss may be covered by a judgment against more than
one obligor. Two entries for the same jointly owed amount are not
necessarily two disjoint losses, and neither is a payment. The remedy's
terms and actual credited receipts determine the remaining obligation,
not the number of named obligors or the number of copies of the order.

## When zero means not yet known

Imagine a relief office whose summary table displays zero for all
awards not yet assessed. One claimant's amount has actually been
determined as zero; another has not been determined at all. The
numerical display is identical, but the second claimant still needs
an assessment. Keep the displayed amount and its determination status
separate. If the two disagree, preserve the conflict and seek the
applicable decision rather than choosing whichever number is convenient.

A zero on a complete, authenticated account can be meaningful; it is
not inherently suspect. Nor is an empty roster necessarily incomplete.
But a total made from an incomplete roster, or a roster containing
unresolved amounts, does not establish that all obligations were zero.
Even an agreed amount may be a budget, assessed loss, award or actual
receipt, and these quantities must not be conflated. Contradictory
form fields and later amendments require interpretation under the
applicable authority, not a general rule that one printed field
always prevails.

**A blank judgment is not a judgment of nothing.**

[Assessment exercise](../../assessment_amount.py) ·
[Conditional implications](../../formal/AssessmentAmount.lean)

## Two accurate reports, one unknown total

One office reports that it returned sixty units to claimants this quarter.
A second reports fifty. We have checked the two totals, but the offices
may have counted some of the same transactions. If they measure the same
kind of completed payment, in the same units and within the same period,
the distinct total may lie anywhere between sixty and one hundred and ten
in a model with unrestricted nonnegative overlap. The lower endpoint is
not the actual amount, nor is the upper endpoint an estimate. Neither
office need have made an arithmetic error.

A verified disjoint partition of the accounts permits addition without
reviewing every transaction twice. That is a strong objection to requiring
transaction-level reconciliation for every public summary. Where the
partition is unknown, state a bound if the measurements are comparable,
and seek a crosswalk or independently established common amount. Indivisible
payments may restrict the possible totals further.

An estimate of future spending prevented, the balance of a referred
portfolio, a repayment order and money delivered to an injured person are
different achievements. Do not put them on the same scale merely because
the figures carry the same currency symbol. A receipt of delivery belongs
beside the outstanding loss, not in its place. And a publication index
counts publications, unless another record establishes how many distinct
cases those publications cover.

[Invented case](../../cases/two-recovery-reports.md) ·
[Sharp bounds and limits](../../formal/OVERLAP_ACCOUNTING.md)

## What did the payment settle?

A foundation's adviser recommends thirty units of support. Its paying
vehicle later reports a grant of thirty. The two roles are worth recording,
but when they describe the same grant they do not describe sixty units
delivered. Nor does an announcement of a commitment establish a completed
payment. Keep the recommendation, actual payor, ultimate donor if known,
award, installment, recipient and confirmed receipt distinct. Where the
identity of the episode is unresolved, preserve that uncertainty instead
of assuming that equal amounts refer to the same transfer. A portfolio
total does not reveal the share that reached any particular recipient.

The same distinction has a moral consequence. Imagine an employer who
gives everyone a hundred units at the end of a difficult season. One
worker is also owed 140 units for work already performed. If her hundred
was a separate gift, the debt is not reduced to forty by the mere fact
that money reached her. If instead it was a warranted credit toward that
debt, the remaining amount in this simple model is forty. The receipt
alone does not decide. There can be lawful or voluntary allocations and
offsets; the applicable terms, grounds and evidence must decide them.
A missing allocation record by itself proves neither nonpayment nor
wrongdoing.

**Let generosity be a gift, and let justice be paid.** Do not turn a
beneficiary's gift into their contribution to an already owed remedy.
When one receipt is partitioned among genuinely disjoint economic
claims, its allocated credits must fit within that receipt; do not
spend the same units twice. Keep a
separate account of any independently established obligations, the
credits warranted against each, and what remains unreconciled.

[Allocation model and limits](../../formal/SETTLEMENT_REPORTING.md#allocation-to-a-duty)

## Equal relief may require unequal installments

Imagine two residents with recognized losses of a hundred units each.
The first received fifty units in an earlier round, the second none.
The reviewing office sets the next cumulative milestone at ninety
units for each. Giving both the same check now preserves the gap.
Under the stated target, the first needs forty more and the second
ninety. If the recognized losses differ, the cumulative targets may
also differ. The relevant comparison is what each has received
against the justified measure of their loss, not the equality of this
morning's checks.

A different rule might properly prioritize immediate need, compensate
delay or treat an earlier payment as a separate gift. A common
proportion is not the only theory of fair relief. Establish the
targets, the credited prior receipts and their time and scope before
comparing. If someone has already received more than their revised
target, the excess is a separate question; it is not permission to
take money back. A planned top-up also does not establish that the
fund has the money or that the claimant received it.

**Measure the repair from where the injured person stands today.**

## Two authorities may recognize one transfer

Suppose two reviewing offices agree in writing that payment of one
hundred units into the same specified account will satisfy the
monetary requirement of both orders. There are two dispositions,
but not two hundred units transferred. Conversely, two orders for
the same amount do not establish that either recognizes payment
under the other. The actual scope and terms of the instruments matter.

This qualifies the partition rule above: its no-double-allocation
bound concerns disjoint economic credits against one receipt.
Overlapping descriptions or expressly authorized cross-credit need
a separate ledger of which requirements the receipt satisfies. A
warrant for recognition does not duplicate resources, establish
actual payment, extend to other duties or settle an injured person's
independent claim.

[Finite accounting exercise](../../cumulative_relief.py) ·
[Conditional formal results](../../formal/CumulativeRelief.lean)

## The origin of money and the purpose of payment

A cooperative has a balance of eighty units received under a particular
grant and twenty units from other revenue. It withdraws fifty units.
Assume these are the complete, nonoverlapping balances immediately
before that withdrawal, and that either category can fund it. At least
thirty and at most fifty units can be attributed to the grant by a
possible allocation. Both endpoints are possible. If the grant legally
restricts how its funds may be spent, those restrictions require a
separate accounting and may rule out some or all of these allocations.

The arithmetic does not identify which money moved, in a physical or
legal sense. A partial ledger, an intervening deposit, an overdraft,
multiple withdrawals or a distinct legally earmarked balance defeats
the stipulated model. A tracing convention is an additional premise,
not something recovered from the amounts alone.

Nor does the origin answer why the payment was made. The fifty units
might discharge a genuine earlier debt; the origin of the funds might
still be disputed. A receipt, a contract, and a bank record answer
different questions. Examine both the asserted origin and the asserted
purpose, their contrary evidence, and what the recipient knew. Neither
an innocent purpose nor an identified origin alone warrants a judgment
of lawfulness, personal benefit, knowledge or liability.

**Follow the funds without pretending their path tells the whole story.**

[Accounting exercise](../../pooled_origin.py) ·
[Sharp conditional bounds](../../formal/PooledOrigin.lean)

## Exhaustion is not payment

Imagine a civic project with a stipulated repayment amount of one
hundred units. Its agreement limits repayment to a designated stream
of receipts and permits release of the remainder after a specified
date, provided all available collections have been applied, a
required written request has been made, and an effective release
has been verified. Sixty units have been credited.

Two accounts show the same collections and the same passage of time.
In one the required release has been verified. In the other it has
not. The two cases may warrant different dispositions under this
particular rule even though neither received the remaining forty
units. An empty designated account alone proves neither that all
available collections were properly credited nor that the remainder
was forgiven. A signed request is not an executed release.

Keep the original stipulated amount, the credited payment, the
conditions for recognition, the authority of the release and its
effective record distinct. Even a valid release does not turn the
unreceived cash into a receipt, or itself settle other people's
claims, the service owed, or the reason the original estimate failed.

An objection matters: an agreement might make expiry automatic;
law may discharge an obligation independently of a written request.
There may also be other remedies, partial releases or genuine
disputes over the accounts. Those are different rules and facts.
The invented rule illustrates a distinction, not a universal legal
test. Failure to verify this route is not proof that the balance
remains legally enforceable.

**The end of a duty is not evidence that its object was delivered.**

[Recognition exercise](../../conditional_release.py) ·
[Conditional implications](../../formal/ConditionalRelease.lean)

## When the balance stands still

Two invented grant ledgers finish the month with no net change. In
one, no amendment has been recorded. In the other, one neighborhood
receives an additional hundred units of commitment while another
loses a hundred. The net change is the same. The promise to each
neighborhood is not.

For an exact, comparable roster of signed changes, retain additions
and releases separately, along with the net and the sum of their
magnitudes. Increasing both magnitudes by the same amount leaves the
net unchanged. Even those two magnitudes together cannot establish
which recipients gained and lost. And a recorded amendment of zero
monetary value can change a deadline, an obligation or an authorized
use. Keep the operative terms and the identities of the decisions.

The strongest objection is that net change is precisely the right
answer to a question about the change in total commitments. Gross
movement can exaggerate new activity if corrections, duplicated
versions or circular reversals are mistaken for independent actions.
Neither total establishes actual cash delivery, opening or closing
balances, changed legal rights, legitimate authority or motive.
A complete current roster, comparable measures and units, effective
versions, action definitions, and relevant underlying records are
premises rather than discoveries of the arithmetic. Separate
unresolved amounts from known zeros.

**A balance can stand still while the burdens change hands.**

[Accounting exercise](../../net_movement.py) ·
[Conditional arithmetic](../../formal/NetMovement.lean)

## The sum of the worst cases (SCENARIO-EXPOSURE-001)

A council is asked to approve a long-lived service arrangement. In
an invented two-scenario account, continuing the agreement requires
sixty units of further rent and no exit payment; ending it requires
fifty units of exit compensation and no further rent. The sum of
the two individual peaks is one hundred and ten. Among these two
supplied scenarios, however, the highest total is sixty. In another
contract both payments can coexist; the same individual peaks can
then occur together. The arithmetic cannot choose between contracts.

A conservative reserve may properly use a sum of upper bounds.
Do not call that reserve the expected loss, a realized payment, a
proved joint worst case or a finding about the legal liability of a
party. An exposure measure may mix already committed amounts and
conditional amounts for a different purpose; it must state the
definition. Keep the obligations, triggers, horizon, valuation,
distinct payers, recoveries and enforcement terms in view. Compare
changes on a like-for-like basis, and do not add a later announcement
to a snapshot that already includes it. The power to transfer a
burden and its eventual incidence are different questions.

The serious objection to a narrower joint peak is omitted scenarios:
termination may still leave rent arrears, other liabilities, or a
new obligation that can coexist with the exit claim. An assumed
exclusion is not a legal finding, and a convenient scenario set is
not the universe of possible outcomes. If exact exhaustive joint
coverage cannot be justified, preserve the broader bound where its
premises hold and publish the narrower value only as the maximum
of the supplied table. Do not disguise missing components as zero,
and do not attach probabilities without evidence. A reserve
protects against an uncertain future; it does not itself authorize
the underlying action or decide whose losses are acceptable.

**Two dangers may each be possible without being possible together.**

[Finite scenario checker](../../scenario_exposure.py) ·
[Conditional Lean argument](../../formal/ScenarioExposure.lean) ·
[Scope and tests](../../formal/SCENARIO_EXPOSURE.md).

## What did the grant bring into being? (ADDITIONALITY-001)

A town spends ten units to support a workshop, and private sponsors
supply one hundred. It is accurate, on that accounting basis, to
report ten private units alongside each public unit. It is not yet
accurate to say the town caused a hundred private units to be spent.

Imagine three otherwise comparable accounts. Without the grant the
other sponsors would have spent nothing, one hundred, or one hundred
and thirty. The observed ratio is identical, but the difference in
private spending is respectively one hundred, zero, or minus thirty.
Even a grant that displaces other funding could improve the workshop,
change who participates, or secure its survival. The causal question
must specify which outcome is being compared.

An auditor who can warrant a baseline range of eighty to one hundred
and thirty can conditionally report an additional private amount
between minus thirty and twenty. An unknown baseline is not zero.
Earlier commitments, withdrawal conditions, alternative recipients,
selection of already attractive projects, timing, and comparable
unfunded proposals are worth examining. Before-and-after funding
alone does not establish what would have happened without the grant.

The serious objection is that a descriptive co-financing ratio can
answer a legitimate reporting question even if no credible
counterfactual can be constructed. A funding intervention may also
affect the comparison group, change the project or replace an
earlier commitment; a single comparable outcome may not exist.
Do not require a fictional precision. Report the observed ratio for
what it measures, disclose the missing or conditional baseline, and
ask whose opportunities and obligations changed. Neither ratio is
the financial return on the grant or a warrant to spend public money.

**Money present beside a decision is not necessarily money produced by it.**

[Conditional accounting](../../additionality.py) ·
[Lean argument](../../formal/Additionality.lean) ·
[Scope and tests](../../formal/ADDITIONALITY.md).

## What is demanded at the door? (BURDEN-TERMS-001)

In an invented permit system, an office first requires ten units
in advance against a stipulated face amount of one hundred, with
ongoing monitoring. A revised instrument requires ten units against
a face amount of ten and no monitoring. For a person who must raise
the immediate cash, that one threshold has not moved. Under the stated
credit rule, the original and revised conditional remainders differ by
ninety units. The continuing condition has changed as well.

Neither figure establishes what the person actually paid, will lose,
can recover or was legally obliged to bear. Ask what happened to the
refund terms, deadlines, enforcement and duration; which other person,
if any, supplies the cash; which authority imposes each condition; and
how each could be challenged. A different direction of change in
another dimension may prevent an overall ordering.

A serious objection: someone estimating the cash needed today should
use the immediate requirement, not a larger contingent amount. That
is precisely right for that question. Do not call the nominal face
amount the cash demanded. Equally, the immediate payment threshold
cannot determine the other terms. A monitor may protect someone else
as well as restrict the person monitored; the question of necessity
and proportionality requires its own evidence.

The [exercise](../../burden_terms.py) preserves unknown fields and
the [conditional formal results](../../formal/BURDEN_TERMS.md) show
that equal upfront requirements need not determine either the
conditional remainder or the monitoring condition. They model an
invented credit rule, not the law of any actual permit or release.

*Ask what the door costs to open, and what stays attached to the key.*

## How many debts are there? (SHARED-OBLIGATION-001)

Two contractors each appear in an invented ledger beside sixty units
owed to a household. In one agreement each answers for the same
sixty-unit obligation. In another each owes a separate sixty units.
The two figures and the two names are unchanged. The distinct
amounts due under the stated agreements are sixty and one hundred
and twenty, respectively.

Before adding rows, ask whose claim it is, which instrument created
it, what date and measure the amount refers to, and whether the
amounts are separate, shared in full, or partly overlapping. A
recovery fund can also receive money that is later distributed to
the same household. Its receipt and the household's receipt need
not represent two independent recoveries.

A serious objection is that an individual contractor's exposure
may be sixty even if the household can be made whole only once.
The sum of individually assessed exposures can answer a different
question. Do not erase either person's responsibility by counting
the common claim once. If shares are capped, credits disputed,
interest changing, or separate recovery channels partly overlap,
the present model is not sufficient. Nor does a shared debt imply
that the people committed the same wrong or that payment has
occurred.

The [checker](../../shared_obligation.py) and [conditional formal
results](../../formal/SHARED_OBLIGATION.md) distinguish a raw row
sum from the supplied distinct obligations without reconciling a
conflict in their amounts. They require checked obligation identity
and compatible scope; neither equal numbers nor matching labels
prove those premises.

**Count the claim once; account for every person who answers for it.**

## Who received the payment? (COUNTERPARTY-MARGINS-001)

Imagine a relief exchange with two suppliers and two households.
Each supplier sends ten units of the same kind of goods; each
household receives ten. The clerk knows these four totals with
certainty. They fit a history in which the first supplier serves
the first household and the second serves the second. They also
fit the crossed history, and every intermediate division.

Even a closed and balanced account with known gross totals for
each party does not necessarily identify a transaction between
two named parties. For this two-by-two case, if suppliers send
a and b and households receive c and d (with equal grand totals),
the possible amount from the first supplier to the first household
lies between the greater of zero and c minus b, and the lesser of
a and c. Every whole-unit amount in that interval is feasible.
When the endpoints coincide, the amount is determined under those
assumptions, even if the individual deliveries are not yet witnessed.

A serious objection is that a closed settlement system may actually
preserve matched transaction identifiers or independently witnessed
pairs, making inference from marginal totals unnecessary. Use that
evidence where available. Even a uniquely determined allocation in
the small model does not certify the particular dates, prices,
voluntary participation, knowledge, or lawful authority. A real
market may have other parties, internal turnover, issuance,
redemption, custody changes, reporting thresholds or missing
records. A disappearance from a reported position is not necessarily
a sale, and a simultaneous increase elsewhere does not identify its
counterparty. A suspected link must remain a question until the
appropriate evidence distinguishes the alternatives.

**Balance the account; do not invent the path of the payment.**

[Scope and proofs](../../formal/COUNTERPARTY_MARGINS.md) ·
[Executable exercise](../../counterparty_margins.py).

## When no discrepancy is not a complete audit (COMPARISON-COVERAGE-001)

Imagine a treasury that has matched forty payments to the detailed
register. Each matches its printed subtotal. The independent summary,
however, has only thirty-nine corresponding entries. It would be
accurate to report thirty-nine agreements and no detected disagreement
in that comparison; it would not be accurate to claim forty agreements.

Keep a separate count of required comparisons, compared entries,
disagreements and missing comparisons, bound to the actual account,
period, unit and amount kind. If a historic account does not belong in
the current summary's scope, record the justified exclusion; do not
call its blank reference an agreement or a zero. Ask who can supply
the missing reference, and who bears the cost of delaying a decision
that depends on it.

Even complete arithmetic agreement may reflect a shared erroneous
origin or an omission from both registers. Independent evidence of
the payments, their authority and their recipients remains necessary
when those questions matter. The point is not to prohibit decisions
under incomplete information, but to name the uncertainty and retain
responsibility for resolving it.

**No detected discrepancy is not the same as nothing left to check.**

[Formal distinction and counterexample](../../formal/COMPARISON_COVERAGE.md)

## A seal that has not been compared (MANIFEST-INTEGRITY-001)

A custodian presents an inventory of retained records. Each file
exists and each row carries a correctly sized digest. This establishes
neither that the file is the one described nor that the custodian
has examined its contents. A different file of the same length could
pass both of those tests. Compute the digest from the actual retained
bytes and compare it with the expectation bound to the specified
version. Account for missing files, missing or ambiguous declarations
and mismatches, rather than counting those rows as successful checks.

A source may reasonably withhold or omit some artifacts because of
access, privacy, copyright or storage constraints. That is not itself
evidence of misconduct. The retained excerpts may suffice for a
narrow question; they do not establish the integrity of the omitted
whole. Nor does a matching digest authenticate the origin or establish
the record's content as true. If the same person can change the
document and the expectation, the match may persist through
substitution. Independent version anchors and custody evidence answer
different questions, and reading remains a separate undertaking.

**Compare the seal with the thing sealed; then ask who may vouch for it.**

[Formal distinction and executable checks](../../formal/MANIFEST_INTEGRITY.md).

## A name received twice (ALIAS-CANDIDATES-001)

A registrar may retain one short label for two different keys, or
several labels for one key. When we reduce the register to a dictionary
that remembers only the last matching entry, we may erase the very
ambiguity the inquiry ought to confront. Keep the candidate keys, the
period and the scope of the comparison. Repeated entries for the same
key do not create a rival; a distinct key does. A sole visible match
in an incomplete register is not yet a unique match in a checked
scope.

Even two keys may refer to successive forms of one institution,
different classes of an instrument or inconsistent records. Do not
infer either independence or identity from the keys alone. In a
consequential decision ask who can distinguish the candidates, what
records would decide between them, and who would bear the cost of
a mistaken attribution. Preserve the ambiguity while seeking those
records; a justified provisional action must retain its limits.

**Do not let the order of a list decide whom you mean.**

[Conditional results and counterexamples](../../formal/ALIAS_CANDIDATES.md).

## The address and the record (RETRIEVAL-ROUTE-001)

An investigator asks for a particular decision and receives a response
under a promising address. The body may instead contain a different
decision, a cover page, an incomplete extract or a later version. The
address is evidence of a route, not of the destination achieved. Keep
the request, returned record and revision, route, identity check and
reading scope distinct. A verified alternate copy can answer the request;
a genuinely related record can illuminate it without answering it.

Do not insist on one host when a verified equivalent is available.
Neither should the person controlling access be allowed to turn an
unread record into a completed inquiry by presenting a successful
response. A mirror is not thereby an independent witness. A later
retrieval failure does not erase a witnessed earlier review; it limits
what we can claim to have checked anew.

**A found address is not the requested record.**

[Conditional model and counterexamples](../../formal/RETRIEVAL_RECEIPT.md).

## The closed question and the closed file (DISPOSITION-HISTORY-001)

Suppose a review of a disputed grant stops because its lawful period
has expired. A second review stops after a determination that the
grant was correctly made. A third ends after an adverse finding.
The same administrative label, "closed," cannot describe what each
review established. Keep the procedural disposition, the specific
question answered, its merits history and any continuing legal
effect separate. A finding that is later set aside is still part of
the history of the institution; setting it aside need not establish
the opposite finding. A reopened file does not automatically restore
a superseded determination.

The objection is serious: a termination can carry binding consequences,
and some closure instruments expressly decide the merits. Our
distinction neither denies those consequences nor empowers anyone to
circumvent a lawful finality rule. Read the actual instrument, authority,
scope, reasons and subsequent disposition. Do not continue to impose
a penalty merely because a historical finding remains in an archive.
The record of a decision and the authority to act on it are distinct.

**Closing the file does not, by itself, answer the question.**

[Conditional state model and counterexamples](../../formal/DISPOSITION_HISTORY.md).

## The map and the territory examined (SCOPED-DISPLAY-001)

Imagine a register in which one district has no recorded matching
complaints, a second has not supplied its return, and a third was never
included in the inquiry. Giving all three the same zero conceals three
different states of knowledge. A map can accurately render its entire
chosen index without representing all places, events or affected people.
A complaint counted in two districts may still be one complaint.

The objection matters: a properly exhaustive and independently checked
census can support an absence claim inside its declared domain. Do not
undermine its warranted result merely because all knowledge is limited.
But make clear what was counted, the period, how cases were assigned,
who was left outside and which returns were missing. A map of evidence
is not a measure of innocence, guilt, need or the reach of an office.
Present-day reference boundaries do not decide historical jurisdiction.

**What you left outside the map must not become a zero within it.**

[Conditional model and counterexamples](../../formal/SCOPED_DISPLAY.md).

## The obligations behind the obligation (DEPENDENCY-CLOSURE-001)

A commission receives proof that a contractor holds the necessary
approval and that its immediate supplier meets a requirement. But
suppose the supplier's own mandatory obligation remains unmet.
Checking the two nearest parties does not establish that every
condition necessary for delivery is satisfied. Name the dependencies,
distinguish an expressly documented end from an unknown continuation,
and preserve the missing receipts. A complete list of declared
dependencies is not yet a complete account of what delivery requires.

The objection is that institutions often have legitimate alternative
suppliers or substitute safeguards. Do not convert a permitted
alternative into another compulsory barrier. The proposed distinction
applies to mutually required conditions under the selected warrant;
an independently justified substituted route may change that scope.
Even a complete circle of paper approvals is not evidence that work
can proceed in time. Verify feasibility and responsibility separately.

**A checked doorway does not certify the rooms behind it.**

[Conditional model and counterexamples](../../formal/DEPENDENCY_CLOSURE.md).

## The question within the case (LEAD-DISPOSITION-001)

A report can advance a case by discovering a valuable record while
leaving its questions about motive, authority or consequence unanswered.
A finding associated with the case does not thereby answer each question
within it. Keep the exact question and revision beside the checked
disposition; mark missing, open and conflicting judgments separately.

The objection is that one finding can answer several questions, and that
a case can lawfully end while some questions remain. Both are true.
Require a reason for each claimed answer, not a different document for
each question. Respect bounded jurisdiction and reasonable closure;
preserve unanswered questions without implying an endless duty to inquire.
The checked receipt is not itself evidence of truth or authority.

**Progress in the inquiry is not an answer to every question.**

[Conditional model and counterexample](../../formal/LEAD_DISPOSITION.md).

## Position and magnitude (RANK-CHANGE-001)

Suppose an emergency commission falls from eight units of measured
capacity to seven, while the commission ahead of it falls from nine
to six. It has moved into first place without gaining capacity. If the
other commission disappears from the comparison, position may improve
without even a change in the first commission's measurement.

The objection is that rank can be the relevant question: a reserve
provider may become more important relative to other available
providers, even as everyone's capacity declines. Report that relative
position honestly. Show the scores, the method and the comparison
rosters. When the scenario both removes capacities and activates
backstops, separate the interventions before crediting either with
the observed change. A graph ranking alone does not establish that
an institution can deliver relief, that it controls another institution
or that it ought to receive greater authority.

**A higher place in a diminished company need not be a greater power.**

[Conditional model and counterexamples](../../formal/RANK_CHANGE.md).

## The deed and the roster (COLLECTIVE-ATTRIBUTION-001)

A report tells us that the water commission visited the damaged works.
It gives the names of its three members. We have a report of the
commission's action, but not yet a report that each of the three
visited. The commission might have acted through a representative.
A prosecution against a company is not a judgment against its staff;
a firm's engagement report need not identify each person's contact.

The objection is that this distinction might allow an institution's
members to hide behind an anonymous collective. Do not erase the
collective finding or the duty of an officeholder to account for it.
A member may owe explanation, prevention or repair without having
personally performed the act. Conversely, genuine evidence of a
particular member's action must not be lost in the institution's name.
A checked record may itself identify every actual performer, and
exclusion of all but one can sometimes suffice if personal performance
by a listed member was independently necessary. Mere absence from
an incomplete record excludes nobody.

**Name the deed before distributing it among the people.**

[Conditional model and counterexamples](../../formal/COLLECTIVE_ATTRIBUTION.md).

## The carrier and its contents (ARTIFACT-FORM-001)

The title of a record may speak of an order that the record only
requests, or of a receipt that acknowledges a handbook rather than
money. A cover letter can carry an order, or merely refer to one.
Conversely, a packet classified as correspondence may contain a legal
instrument. Inspect the component to which the claimed form belongs;
do not let a word used for discovery supply the legal weight of a deed.

The objection is that a trustworthy official index may itself warrant
a finding about a packet's contents, and a packet may combine several
forms. Preserve checked index evidence at its actual scope, allow
multiple component forms, and distinguish confirmed containment from
authenticity, legal force and execution. An incomplete inspection
does not establish absence.

**Do not mistake the name on the envelope for the deed within.**

[Conditional model and counterexamples](../../formal/ARTIFACT_FORM.md).

## The shrinking company (CONNECTIVITY-WITHDRAWAL-001)

Four offices appear on a map. Three are connected by two recorded
relationships; the fourth stands alone. After two offices and a link
are removed from the view, the two survivors occupy the whole remaining
component. The share has risen from three quarters to the whole, while
the largest component and the number of connected pairs have fallen.

The objection is that the surviving community is a real subject of
inquiry. Report its fraction, but also the original roster and the
absolute extent of the remaining ties. Mere deletion cannot create a
path that was not available before; a reconstructed relationship or
changed capacity requires a different comparison. Even a connected
network does not establish a common intention or the authority to act.

**When the circle shrinks, measure what was lost as well as what remains.**

[Conditional model and counterexamples](../../formal/CONNECTIVITY_WITHDRAWAL.md).

## The directory and the dated record (ROLE-FILTER-001)

A commission publishes a directory of people found in its released
records. One person is placed under staff because a separate dated
directory identifies her role. Another who appears as staff in the
release is placed under partner because a different record identifies
a partnership. The categories can be entirely appropriate for
navigation. Neither category answers which role appears in the release.

The objection is that independently checked supplementary records may
be precisely what makes a directory useful. Preserve those records and
their contributions, but mark the boundaries between them. A question
about a given release, effective date or appointment must be answered
from evidence within that scope. Counts of persons, recorded roles and
display categories are distinct. None is a finding of personal conduct
or a current payroll.

**A place in the directory is not a deed in the record.**

[Conditional model and counterexamples](../../formal/ROLE_FILTER.md).

## The policy and its operation (CONTROL-OPERATION-001)

Two institutions declare a written conflict policy, annual disclosures
and a financial audit. One reports that it regularly monitors its
policy; the other reports that it does not. The three shared answers do
not settle the fourth. Even a positive answer to the monitoring
question is a reported statement rather than demonstrated performance.

The strongest objection is that an audit can test whether a safeguard
operates. It can, if its remit, period, tests and results actually bear
on that safeguard. Read those findings; do not mistake the existence
of the audit for them. Keep an unanswered question distinct from a
recorded negative and a recorded negative distinct from an accusation.

**Ask not only whether the rule was written, but how its use was tested.**

[Conditional model and counterexamples](../../formal/CONTROL_OPERATION.md).

## The district and the appointment (REPORTING-APPOINTMENT-001)

A court's reporting register names a visiting officer in the district
where work is recorded. Another office publishes a directory of staff
whose reported service belongs to an earlier period. A place in either
register may be entirely accurate without establishing where a person
was appointed or whether the appointment is in effect today. Repeated
names may describe multiple assignments; they are not a count of
independently resolved persons.

The objection is that an official report may itself give explicit
appointment dates and territorial authority. Preserve that evidence,
then test its scope, provenance and later changes. Neither missing
appointment detail nor an expired stated interval establishes absence.
A publication date is also distinct from the time at which a record
was available to a particular decision-maker.

**The date of the report is not the term of the office.**

[Conditional model and counterexamples](../../formal/REPORTING_APPOINTMENT.md).
