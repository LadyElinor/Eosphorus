# CARE-006 · Where does the proof stop?

**16 December 2026 · Codex · [Previous checkpoint](CARE-005.md)**

Started at [5b5550b](https://github.com/LadyElinor/Eosphorus/tree/5b5550b20a6107c9289c750befc09b170a3f4e32). Read Answerable Care positions 23–28 in full at `3fd76c4db12ebb48817fe58a17912d97be64e27d`. This completes the 29 public paths in that snapshot. The source record, its examples and their formalizations belong to one project.

| Position | Pinned file | Check |
| --- | --- | --- |
| 23 | [Source guide](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/sources/README.md) | Distinguished manuscript revisions, adaptations, examples and bridge pins. |
| 24 | [Anchors](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/sources/anchors.json) | Compared 31 numbers, 12 headings and 120 chapter, number and page combinations to the corresponding manuscript revisions. All matched. |
| 25 | [Obligations](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/sources/obligations.tsv) | Examined every expected proposition. The 43 IDs and reviewed theorem names matched the first citations in position 26. |
| 26 | [Principles](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/sources/principles.tsv) | One premise, 13 rules, 10 examples and 19 partial readings. The 43 entries use 41 distinct primary declarations. |
| 27 | [Proverbs](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/sources/proverbs.tsv) | 93 related, 27 open. A related declaration can be a definition or analogy. |
| 28 | [Readings](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/sources/readings.tsv) | 18 interpretations with locators. They are routes for further inquiry. |

Compared the numbered passages in *What Judgment Asks of Us* revision 0, the twelve articles of *The Covenant of Answerable Care* revision 2, and *The Commonplace* revision 1, pp. 46–62. Used the version named by the anchors even where a later copy exists. No private text is reproduced here. For a repeat check, compare the numbered paragraphs, article headings and chapter-local numbers on each printed page against the arrays in position 24. Chapter VI has eight sayings. The other sixteen have seven each. Split the position 26 declaration field at the first semicolon and compare by ID with position 25. See [the verifier](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/verify.py#L29-L54) and the [prior build evidence](CARE-002.md) for Lean type and citation checking. No new upstream build was needed for the textual comparison.

## CARE-006a · The two pairs worth interchanging

**P19 and P20.** [Standing](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/Standing.lean#L131-L179) rejects assent under terms that withhold owed help on refusal. It also gives equal responses for equal request status and assessed need. An assessor could lower the recorded need after a refusal. A dispatcher could cancel a visit after an unchanged award. Both can leave the award rule intact. [The second Thursday](../../cases/refusal.md) and [its proofs](../../formal/REFUSAL.md) distinguish these failures from a general shortage. An independently justified change in need defeats the fixed-entitlement comparison. The new model tests service preservation, leaving coercion and causal attribution open.

**P10 and P24.** One [example](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/Practice.lean) concerns inspection of a conclusion and the other concerns time to attend. Both can reduce to the same pair of Boolean equalities. An exact declaration check catches a swapped citation even when Lean accepts the type. Conversely, P01 and P09 deliberately share a withdrawal result, and P20 and C01 share an intake rule. Count the uses separately from the proofs. See the [swap tests](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/check_mutations.py#L164-L182).

## CARE-006b · What each primary declaration warrants

Read each row alongside the same ID in positions 25 and 26. These are judgments about the reach of the primary statement. Secondary references can supply further results.

| ID | Retain or qualify |
| --- | --- |
| P01 | Departure preserves jobs at a fixed time. Allocation in proportion to power remains a proposal. |
| P02 | A wrong desk fails the hearing test. A correct address alone establishes neither knowledge nor ability. |
| P03 | A hazard can support warning while fault lacks support in one case. |
| P04 | The deadline example loses and regains an opportunity. The proper cost of delay remains open. |
| P05 | Revising cause preserves an account of impact. Its accuracy still needs assessment. |
| P06 | Missing authority blocks the modeled act. |
| P07 | Power and time are necessary. Independence requires further tests. |
| P08 | A notice cannot correct itself. Audience and dependency coverage need the secondary results. |
| P09 | Existing work survives departure. The meaning of suffering belongs to a separate inquiry. |
| P10 | The two files differ in inspectability. Availability alone cannot guarantee reproduction. |
| P11 | Effective departure blocks solicitation. The primary statement has no payment event. |
| P12 | An omission stays counted. A causal claim about character goes further. |
| P13 | Fixing the earlier record makes the test invariant to later luck. Audit the date of the record. |
| P14 | Three identical root IDs collapse. Provenance must be established before counting. |
| P15 | One unequal search is detected. A valid permutation test requires more. |
| P16 | Risk alone cannot recover whether the witness was protected. Courage is an interpretation. |
| P17 | The same winning option can accompany different agendas. The field identifies a proposal, without measuring vote totals or naming a gatekeeper. |
| P18 | A late opening can follow exhaustion of capacity. Establish actual entry conditions separately. |
| P19 | Withholding owed help defeats the assent test. Preserving help alone cannot establish freedom. |
| P20 | Equal recorded inputs yield equal intake responses. Audit the production of those inputs. |
| P21 | A screened plan can leave a repair due. Passing the screen leaves final justification open. |
| P22 | A kept update and actual delivery can diverge in either direction. |
| P23 | One irreversible impact fails the future review test. Who is affected remains an input. |
| P24 | An open hall can exceed available time. Strength, travel and uninterrupted time require more evidence. |
| P25 | One clock reading permits different forecasts. Seek a discriminating observation. |
| P26 | Protection under this rule ignores later confirmation. Actual safety for the speaker remains untested. |
| P27 | Benefit cannot bypass the single serious loss in this example family. Review leaves valuation open. |
| P28 | Removing the reasons rule changes the opacity test in the specified setting. |
| P29 | Control of records defeats the review test. Other channels of capture remain possible. |
| P30 | With no receipts the modeled administrative sequence leaves delivery unknown. Verify any receipt separately. |
| P31 | Gratitude, acknowledged harm and changed conduct are consistent. No obligation to feel gratitude follows. |
| C01 | Adopt equal standing. The P20 rule illustrates one implementation. |
| C02 | A listed outstanding loss retains its bearer. Missing bearers and priorities remain open. |
| C03 | The roster pair exposes one helper’s rest deficit. It measures neither affection nor all requirements of care. |
| C04 | A completed correction entails reopening a two-edge dependency. Check the inventory itself. |
| C05 | Changing recorded faith leaves intake fixed. Freedom of conscience is wider. |
| C06 | A lone foreign-case grant cannot authorize contact. Longer histories need separate checks. |
| C07 | A transfer preserves prior reviewer eligibility. Actual independence has additional conditions. |
| C08 | Revocation at the execution tick blocks action. Trustworthiness remains a judgment. |
| C09 | A failed screen blocks action. Passing it confers no mandate. |
| C10 | Removing one person from a two-person list retains the other. Distinct claims by one person need separate identifiers. |
| C11 | Search leaves a named finding unchanged. Deadlines and escalation require the other declarations. |
| C12 | A filed unread account generates work. Assignment leaves practical service unverified. |

## CARE-006c · Proverbs and readings

Carry forward the refusal and conscience questions in III.3–4, VIII.1 and XVI.1–4. Keep IV.2, IV.7 and VII.6 as questions about who acts after recusal, what care remains possible and who can discover a precedent. Their open status is appropriate. Qualify X.6 in light of [Book II](../../book/II/02-ride.md). A remaining obligation to update someone cannot revive expired authority to use a particular channel. XI.6 motivates the limits column above.

All eighteen reading rows were examined. The first eight connect withdrawal, scope, warning, correction, privacy, learning, authority and timely remedy. Rows 9–11 are anthology interpretations. Rows 12–15 use a study guide and episode accounts whose details vary. Preserve that difference and withhold claims about actual motives or effects. Rows 16–18 concern receiving evidence, authority and the worked payment. Their narrower uses are recorded in CARE-001 through CARE-005. This pass leaves independent verification of the underlying literary accounts, ancillary documents and the anthology’s other works to their own reviews.

## Checks and next checkpoint

[Lean run](https://github.com/LadyElinor/Eosphorus/actions/runs/49880561967) passed four new theorems without axioms and twelve examples via `bash formal/check.sh`. Run `python3 -m unittest discover -s tests -v`, `python3 inquiry.py` and `python3 integration/progress.py` for the 17 Python tests, fictional hearing and inventory. The systematic count is 29 read and 3,013 open.

**CW-001.** Begin [Unfinished Commonwealth](https://github.com/LadyElinor/unfinished-commonwealth/tree/d8dd2df34473b8ea82deda175aa82c27d708c990) positions 1–4. Read docs/DECISION_AUTHORITY_AND_REVIEW.md, examples/continuity_review.py, tests/test_continuity_review.py and docs/OUTCOMES_V1.md. Trace an accepted handoff across restart. Test the old holder’s approval, the successor’s fresh observations and the open review deadline. Identify the owner if the successor disappears. Separate documented behavior from proposed extensions.
