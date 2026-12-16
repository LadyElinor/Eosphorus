# What can the office certify?

[The rider who stopped coming](../cases/correction.md) · [Rules and proofs](Correction.lean) · [25 examples](CorrectionCases.lean) · [Review record](../integration/notes/CARE-004.md)

Run `bash formal/check.sh` with Lean 4.19.0 from the repository root. The cases reuse the two decisions in [Depot](Depot.lean).

## Three separate checks

| Question | Evidence required | What can still be missing |
| --- | --- | --- |
| May this office send this correction directly? | `permits` asks for current free assent for the same person, office, event and channel. | Authority, confidentiality, safety and any broader stop on contact. |
| Is timely access documented for the listed audience? | `coverage` checks each person against a dated receipt of the checked posting with a positive usability assessment at receipt. | Unlisted people, comprehension, ability to act and actual remedy. |
| Has a particular decision been reviewed? | `reviewed` checks the claim and revision against the office notice and uses Book III’s reliance, delivery and reconsideration tests. | Other dependent decisions, a sound review, implementation and repair. |

These checks must be reported separately. An agency can review its own decision without contacting the rider. A receipt supplies no consent. An individual access audit is appropriate only where collecting the evidence is warranted.

### Choice

The history contains the records available for this inquiry. A current assent must match every same-scope entry at its date or later through the inquiry date. Duplicates agree. Ties with conflicting terms fail. Even an expired later entry prevents fallback. `newer_assent_required` proves that a recorded refusal effective by the inquiry forces any successful check to have a strictly later assent. Visiting the counter adds no such entry.

The upstream choice vocabulary is richer. Here `freeAssent` is an external judgment covering informed choice and preservation of owed help. Check general restrictions such as [Book II’s stop on calls](Continuity.lean) separately. No specific grant overrides a standing general stop. A change in participation that cancels permission must be represented in the history. Missing or late records may change the answer.

### Access

A receipt must identify the event and recipient. Issue ≤ receipt ≤ recording ≤ inquiry, with receipt strictly before the cutoff. The cutoff here is the first unusable instant. A date for starting a filing can still be inclusive. A receipt dated 23 and recorded on 24 can support a retrospective finding on 24 while remaining unavailable at 23.

`coverage_witness` extracts that evidence for any listed person. `missing_recipient` excludes substitution by an equal head count. An unknown inventory yields `none`. A certified empty inventory passes vacuously and says nothing about publication. A negative result means evidence is insufficient. The model assumes stable event identifiers, a prior content and privacy check, and reconciled evidence. It accepts any qualifying receipt, so disputed records must first be examined outside this model.

### Reliance

`pending_blocks_review` excludes a delivered correction awaiting review. `undelivered_is_unfinished` explains a tempting mistake. With no delivery, both `pending` and `reviewed` are false. Never count completed reviews by subtracting pending cases from all decisions. Start with the decisions that relied on the old version and check delivery for each. An internal revision may precede public posting. Each clock uses its own record.
