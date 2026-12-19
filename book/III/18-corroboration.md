# Who supplied the premise?

The clerk checked the address. The address existed. The council's report then
said that the proposed service had been independently confirmed.

Nothing in the address check showed that the service was operating there. It
did not show who ran it, what it offered or whether the proposal described its
present condition. A true observation had been asked to carry a different
proposition.

## Independence is not relevance

Evidence may be independent of a speaker and still fail to support what the
speaker said. A second observer can confirm that a file exists without
confirming its content or revision. A separate witness can confirm that a
meeting occurred without confirming what was decided. An auditor can recount
the money in one account without answering whether the payment reached the
named person.

Corroboration therefore needs two questions:

1. Was this observation produced through a sufficiently independent path?
2. Does the observation bear on this proposition under a defended inference?

Neither question substitutes for the other. Dependence can make two reports
one source. Irrelevance can make a perfectly independent report no support at
all. The [existing-file case](../../cases/existing-file.md) shows the second
failure with a deliberately narrow filesystem observation.

## The power to choose the case

Classifiers, legal categories, comparison groups and interpretation cases are
not neutral plumbing. They decide which facts count and which conclusions can
be reached. A proposer may need to suggest a category. That suggestion should
remain attributed to the proposer until an authorized and independently
checked process establishes its fit.

Calling an explicit choice “high confidence” merely because it is explicit
reverses the burden. It turns control of an input field into control of a
premise. The result may be reproducible and still be self-selected.

This does not require a distant expert to choose every category. It requires a
visible selection rule, authority proportionate to the consequence, and a way
for an affected person to challenge misfit. Low-stakes routing may use a
rebuttable default. An irreversible decision needs more.

## State words must not outrun the check

Three translations are especially dangerous:

- `unverifiable` into `authorized`;
- `scope-limited` into `pass`;
- `present` into `corroborated`.

Each loses a qualification while preserving a favorable noun. The result can
look more decisive after a handoff than before it. A system should carry the
limiting state forward until the missing observation is supplied. Review is
not failure; it is the honest state of an unresolved boundary.

## No detected overlap is not independence

An inquiry can search for shared authors, organizations, evidence paths and
funding and find none. That is useful negative evidence about the search. It
is not yet positive evidence that the sources are independent. If both
lineages are blank, a machine has learned only that its recorded fields do not
show a common path. Treating that silence as a new independence class launders
missing provenance into corroboration.

Positive independence credit therefore needs an external witness: attributed
lineage, a separately checked production path or another fact that could have
revealed dependence. The absence of detected overlap remains a necessary
check, but it cannot supply the witness it tests.

The same boundary applies to a record that says `verifier: second_process`.
A role label and a correct order of stages describe a proposed separation;
they do not show that a second actor, host or evidence path performed the
check. One process may issue the proposal, confirmation and verification while
giving each stage a different name. That can be a useful demonstration of
message flow. It cannot carry an empirical claim of independence without an
external fact that could reveal common control.

The pinned Fidelis agent-stack demo supplies a direct negative control. One
Python function emits the candidate, an `independent_verification` record and
a `verification_result` in sequence. The verifier identifier and `confirmed`
result are literals, and the same emitter signs every payload with the same
demo trust root. The validator checks ordering, identifiers and payload
signatures; it does not require a distinct operator, key, process or evidence
path for the record named `independent_verification`. Its thirty-two package
tests pass. That result supports the demonstrated record flow and its local
invariants, not empirical verifier independence.

This does not show that the architecture could never host an independent
verifier. The source documents present the separation as a pattern and call
the implementation a minimal proof. A production claim would need a fact the
demo does not supply: distinct custody or execution, a separately controlled
trust root, an independently produced artifact, and a failure path that the
proposer cannot turn into confirmation by choosing a label.

The strongest objection is important. Two unnamed reviewers may in fact be
independent, and conservative classification should not imply that they are
dependent. The honest state is `unknown`: no penalty for a common source that
has not been shown, and no corroboration bonus for independence that has not
been shown.

The inspected CORTAC sandbox supplies a direct negative control. Its `full` and
`centralized_full` arms have byte-identical policy, checks and costs and differ
only in a topology label. Across all 2,800 paired synthetic environments their
traces and outcomes are identical. That equality is evidence that this simulator
does **not** identify an effect of organizational topology. The sandbox still
usefully tests the coded consequences of quorum, review continuity,
classification and budget rules. It called no model and authenticated no real
controller. A role diagram becomes evidence of independence only when some
observation could have distinguished the claimed production paths.

## A missing interval is not a high lower bound

A policy may require a validated signal whose confidence lower bound clears a
threshold. If the signal has no quantitative band, it has no lower bound that
can clear that test. Validation status alone cannot fill in the missing
number. Treating absence as permission makes the quantitative condition least
restrictive precisely when uncertainty is least described.

This boundary is narrower than a rule against action. An institution may have
a separate nonquantitative ground for an emergency stay, escalation or block.
That ground should be named, authorized and reviewable on its own terms. What
it cannot honestly claim is that an absent interval satisfied a quantitative
threshold.

## The receipt must name what travelled

A payload hash can remain valid while the envelope around it names a different
run, time, record type or case. The hash still proves something useful: the
covered payload did not change under the checked algorithm. It does not prove
that the payload belonged to the surrounding context.

The same incompleteness can occur inside a receipt. A digest may cover scored
fields while omitting the source locator, interpretive note or rationale that
gave those scores their meaning. Such a digest can warrant identity of the
scoring core. It cannot warrant identity of the whole interpretation or its
source basis. “Any drift” is therefore too broad unless every decisive field
and its context is committed.

Approval needs the same fit. A confirmation bit unbound to the requested gate,
action and target says that something was confirmed. It does not say that this
act was approved. A receipt from another case may be structurally valid and
still be the wrong premise. Before a conclusion travels, require all three:

1. integrity of the material actually covered;
2. a defended relation to the proposition; and
3. binding to the run, case, decision or act in which it will be used.

These conditions do not make a receipt true, an approver legitimate or a
verifier independent. They prevent narrower checks from silently changing
their subject.

## A range must preserve what is unresolved

The same-step shortcut can make an unresolved action disappear from a
compliance count: any confirmation nearby is treated as approval for every
irreversible act on that step. Bind the confirmation to the applicable gate,
action, target and payload or keep the candidate unresolved.

That unresolved status belongs in the interval. Proven violations give a lower
bound. If any remaining candidates might also violate the rule, they widen the
upper bound. Printing the lower-bound expression twice does not create an
upper bound. Equal bounds are warranted only when the unknown candidates have
been resolved or another defended argument fixes the count.

## The strongest objection

Exact proposition matching can be too strict. Evidence often supports a claim
through a chain of inference rather than by repeating it. A file's authenticated
digest, build provenance and deployment receipt may jointly support an
installation claim even though none is phrased as “installed.” Civic evidence
works the same way.

The answer is not to forbid inference. It is to name the bridge: its premises,
scope, defeaters and authority. The small formal model below deliberately uses
exact fit so that no hidden inference enters the theorem. A real system may
replace exact fit with a defended relation, but path existence alone does not
supply that relation.

## A proposed article on fitted corroboration

1. Independent evidence shall not be credited as corroboration without a
   stated relation to the proposition it supports.
2. Evidence of existence shall not silently become evidence of content,
   change, relevance, authority or effect.
3. A selector controlled by the proposer shall remain attributed and shall not
   receive high confidence without current selector authority and independent
   validation of fit.
4. An unverifiable authority shall not be reported as authorized.
5. A recorded scope limit shall survive aggregation and require review until a
   check that covers the missing scope is supplied.
6. A contrary or missing observation shall remain visible in the decision
   receipt even when another route produces a pass.
7. Failure to detect shared lineage shall not receive positive independence
   credit without an external witness to the relevant production paths.
8. A missing quantitative bound shall not satisfy a quantitative threshold;
   any separate nonquantitative warrant shall be recorded as such.
9. A verifier label shall not receive independence credit without evidence of
   the relevant separation of actor, host or evidence path.
10. A receipt shall state which fields it commits and shall not be reported as
    binding a proposition, context or source basis it omits.
11. A confirmation shall not authorize an act unless it is bound to the
    applicable gate, action and target.

The public question is simple: before a conclusion travels, who supplied the
premise, and what made that premise fit?

## Who asked them to ask?

The board's request reaches the clerk before the vote. It is authentic.
That settles something important; it does not settle whether someone
in the office seeking the decision asked the board to issue it.

Try [the request that came back](../../cases/the-request-that-came-back.md).
Keep the letter, its signature and the order of public events fixed.
Change the earlier correspondence. The same document now belongs to two
different histories. If a recommendation invokes the request as
independent initiation, ask what distinguishes those histories. A
solicited answer may be sincere, substantive and freely given. Do not
substitute a suspicion about its origin for an assessment of its reasons.

*The signature tells us who answered; it may not tell us who asked.*

The [finite model](../../formal/REQUEST_ORIGIN.md) concerns this bounded
claim, not a rule against consultation.

## Withdraw the evidence you mean to withdraw

A draft says the appeal reached the board. A later review in the
same file group says it did not. The two reports address the same
occasion. Removing that entire group leaves the question unresolved.
Removing just the draft leaves opposition; removing just the review
leaves support. These are three different experiments.

A grouping of records is a hypothesis about shared dependence, not a
finding that their passages are interchangeable. A registration, later
decision and correction may belong to one proceeding without having
identical evidentiary force. A revision might remove one proposition
without retracting the rest of a document. Record which contribution,
version, and claim the correction actually reaches.

The strongest objection is that a defective common origin may invalidate
every report derived from it. That is precisely why group omission
remains useful. But its result cannot answer which individual record
would matter. If the dependence or correction scope is uncertain, show
both sensitivities; do not delete historical reports or call the
remaining proposition true. A person relying on the old conclusion
may still need notice of its revision.

The [decision review exercise](../../DECISION_REVIEW.md) now distinguishes
both sensitivities. The [finite counterexample](../../formal/DecisionReview.lean)
assumes a fixed claim and supplied contribution identities and does not
establish the reality of those relations.

## A bridge is not an identity

Suppose one account draws on register X, a synthesis draws on X and Y,
and a third account draws on Y. The synthesis overlaps both. The two
outer accounts have no *listed* origin in common. Assigning all three
to a single connected family conservatively avoids awarding credit
twice through the bridge. It does not establish that every pair shares
a direct origin or that their claims are interchangeable. The number of
connected families can fall from two to one when the synthesis appears,
although neither outer account changed.

The strongest objection is that shared control may run through the
whole chain, or through a common origin that the inquiry did not find.
Retain connected-family withdrawal for that sensitivity, but preserve
the pairwise intersections and the uncertainty about unlisted origins.
Do not use their absence as proof of independent production. A changed
group count is not by itself a retraction or a refutation.

The [executable exercise](../../lineage_overlap.py) and
[Lean counterexample](../../formal/WITNESSES.md#a-bridge-is-not-an-identity)
distinguish these questions on a single scoped claim. They do not
validate the origin assignments or adjudicate the claim.

*Count the origins of the premise, not the echoes of the report; and
do not mistake the echo's neighbor for its source.*
