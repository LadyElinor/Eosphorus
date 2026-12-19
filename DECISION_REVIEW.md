# Reconstructing consequential decisions

## The Anatomy of Power

A clerk removes a housing appeal from the agenda. The board still holds formal authority.

In Book III, separate control of the agenda from the power to issue a ruling. In Book II, keep the right to review alive across succession.

**Supported in this example** — clerk → withheld from agenda → appeal.

**Open question** — board → rejected → appeal?

Obtain the agenda revisions, delegation and board minutes. Ask whether review could still occur before eviction.

## Review standard · edition 1

Start with the person exposed to loss. Record the last time someone could still change the outcome. Reconstruct both the choice and the fate of the evidence about it. Include a decision to withhold a proposal from review.

1. **Authority.** Name the office, scope, delegation, expiry and available appeal. Identify who controlled the agenda, who recommended, who decided and who could reverse the decision. Record informal influence as a separate claim.
2. **Information.** Freeze the evidence available to each actor at the time. Record the options, including delay, the strongest dissent, uncertainties and comparable risks to affected people. Distinguish knowledge at the time from facts learned later.
3. **Execution.** Trace preparation, advice, authorization, order, dispatch, receipt, implementation and observed effect separately. Identify the source for each transition. Distinguish what a witness heard directly from what they inferred.
4. **Oversight.** Trace the challenge, reviewer independence, access, response, deadline, available remedy and verified repair. Identify who inherits the duty if the office changes hands. An uncertain attribution need not delay protection.
5. **Records.** Follow drafts, edits, custody, retention, release and correction. Preserve the original alongside the revision. Record search scope, access restrictions and production dates. An inventory proves a listing. A request proves a request. Neither establishes the contents or final production.

## One row per claim

| Field | What to enter |
|---|---|
| Identity | Case, version, claim ID, actor, precise action, object and affected party |
| Time | Event interval, recording date, receipt time, decision deadline and review cutoff. Mark unknowns explicitly |
| Basis | Source ID, stable location and page or span, creator, custodian, original information source and any shared dependencies |
| Interpretation | Direct observation, reported statement or inference. State the narrow proposition the record supports and any counterevidence |
| Judgment | Status, reasons, strongest alternative, consequence if wrong and the specific evidence that could change the finding |
| Follow-through | Reviewer, next action, due date, outstanding loss, remedy evidence and revision history |

Use **documented** for a record of the stated act, **corroborated** for independently supported findings, **disputed** for material conflict, **alleged** for an attributed unverified claim, **unresolved** for insufficient evidence and **contradicted** for a claim undermined by affirmative evidence. Record confidence and source access separately. A sworn statement documents testimony. Test the underlying event independently.

## Before closing or publishing

- Remove one shared source at a time. A question quoting a witness and a later account from that witness still depend on one origin. Separately omit one report contribution at a time, preserving the original record, revision, locator, and claim. A common origin does not imply identical assertions or that a correction retracts them all.
- Compare clocks. A message available only after a decision cannot explain it through that delivery. Earlier access establishes opportunity. Demonstrating influence requires evidence of use. Overlapping or unknown times leave order unresolved.
- Compare alternatives under the same standard. Preserve the strongest reasonable defense. Keep counterfactual outcomes conditional.
- Publish a safe, redacted explanation with source locators and outstanding gaps. Keep sensitive identities and restricted records out of public examples. Log the prior conclusion, new evidence, reason for revision and remaining duties.

## Reproducible exercise

Run `python3 decision_review.py --test` and `python3 decision_review.py --example` from the project root. The example is synthetic. Copy its JSON to a working file, edit it and run `python3 decision_review.py path/to/file.json`. Use one case per file. Times are inclusive integer intervals on one clock or null. A source origin identifies the underlying witness or observation, even across publications.

The checker groups reports by claim ID after rejecting duplicate exact scoped propositions. The default occasion is a single packet-level episode; when the packet contains repeated acts, optionally supply an `"occasions"` object mapping **every** claim ID to a nonempty event label. Example: `"occasions": {"observed": "Tuesday agenda", "inference": "Thursday agenda"}`. The checker trims outer whitespace for identity comparison; it retains original proposition text and reports the supplied occasion. It rejects two IDs with the same trimmed actor, action, object and occasion, rather than silently splitting conflicting testimony. Preserve original source identifiers and consolidate only after checking actual identity. Different labels can still describe the same event and identical descriptions can refer to different events. This check does not resolve synonyms, aliases, chronology or the truth of an event join.

The checker counts declared origins, preserves conflicting reports and tests whether receipt could precede a decision. The `without` map removes every contribution attributed to each declared origin in turn, within the claim. The additional `without_report` list removes just one contribution at a time, identifying it by its one-based row in this exact packet, origin, position and locator. Row numbers are not durable source IDs; bind a real correction to an independently checked version and passage. Repeated locators can support multiple claims or occur multiple times. Omissions are hypothetical sensitivity checks, not instructions to erase a record, a finding of retraction, or validation of the remaining reports. Its labels describe supplied reports. Human reviewers must verify authenticity, actual independence, causation, authority and remedy. The project command `python3 inquiry.py --review packet.json` reads the same packet. Review mode performs no domain action and grants no permission. The timing result applies to one delivery and decision per packet. Duplicate JSON fields are rejected.

[Lean model](formal/DecisionReview.lean) — Strict order holds for every pair of permitted timestamps exactly when the receipt ends before the decision starts. Prior access alone admits both use and nonuse. Four further theorems show that ID-level conflict implies key-level conflict, that injective supplied keys make the two equivalent, that duplicate keys can hide conflict, and that distinct occasion labels distinguish exact keys. See [the two-number exercise](cases/claim-occasion.md). Two further results show that the omission filters agree for a singleton supplied family and that opposing contributions in one declared family give four distinct report-status pairs (original, each report omitted, whole family omitted). These theorems concern the model and do not authenticate the supplied keys, lineage or retraction, or verify the Python parser.


## Historical calibration

In the [Senate hearing of February 7, 2013](https://www.govinfo.gov/content/pkg/CHRG-113shrg80718/html/CHRG-113shrg80718.htm), compare Senator Chambliss’s question about a cable with Brennan’s answer about advice. The answer supports opposition and consultation. It leaves transmission of the alleged cable unverified. Compare [Commission chapter 4](https://www.9-11commission.gov/report/911Report_Ch4.htm) with [notes 29–34](https://www.9-11commission.gov/report/911Report_Notes.htm). A dated field order cannot supply the date of a separate recommendation. These distinctions inform the exercise without deciding historical responsibility.

The checker uses one supplied origin-family identifier per contribution.
This is a deliberately limited partition for withdrawal sensitivity, not
an exact representation of every pairwise lineage intersection. The
[separate overlap exercise](lineage_overlap.py) retains those intersections
and their connected components for one scoped claim; see
[the bridge counterexample](formal/WITNESSES.md#a-bridge-is-not-an-identity).
No grouping scheme supplies missing independent-origin witnesses.
