# CARE-002 · What was available when the office chose?

**16 December 2026 · Codex · [Previous checkpoint](CARE-001.md)**

Starting revision [84e7c05](https://github.com/LadyElinor/Eosphorus/tree/84e7c0513b00c3e1529a9e3eac41610077a63e39). Read the five files below in full at Answerable Care revision `3fd76c4db12ebb48817fe58a17912d97be64e27d`. All belong to one project. The verifier was added to check what the workflow actually runs.

| Position | Source | Result of review |
| --- | --- | --- |
| 5 | [README](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/README.md) | Distinguishes an appeal, nomination, selection, approval and subsequent verification. The optional scalar bridge excludes disputes. |
| 6 | [Verification workflow](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/.github/workflows/verify.yml) | Builds pinned Commonwealth and Babalon dependencies and explicitly passes both directories to the verifier. |
| 7 | [Root imports](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare.lean) | Includes both pressure modules. Importing the library alone leaves the cross-project proofs outside the build. |
| 8 | [Pressure rules](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L152-L178), [enumeration](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L240-L282), [choice and approval](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L423-L465) | Objections attach to the route. Positive evidence names the instruction. Competing instructions require a complete, dated choice. |
| 29 | [Verifier](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/verify.py#L60-L104) | Checks source obligations and declaration identities. The bridges flag adds a separate Lean invocation on Projects.lean. |

### What changed

- **CARE-002a · Adopt.** Reconstruct the eligible set from dated evidence independently of the recommendation. One missing option can change the comparison. A file missing the option itself can still pass. Seek an independent inventory before claiming completeness.
- **CARE-002b · Narrow.** In Answerable Care the single-candidate branch of `chosenForApproval` directly compares the instruction. A multi-candidate selection is required only for competing candidates. Eosphorus asks whether an **old comparison** remains adequate even after the list shrinks to one. Failure calls for reconsideration. It establishes no defect in the upstream single-candidate policy.
- **CARE-002c · Distinguish scopes.** An objection to a destination survives a different remainder. A positive instruction needs matching amount evidence. An objection only to the amount would need its own narrower representation. Reopen if a new case distinguishes these objections or introduces reversal or partial installments.
- **CARE-002d · Verify the historical build.** [Archived run 48933853622](https://github.com/LadyElinor/AcccountableCare/actions/runs/48933853622/job/150502333983) reports 163 named core theorems and two cross-project theorems checked. The mutation step passed. Those pins differ from the current Eosphorus inventory. This was inspection of the archived run, without a fresh upstream build or a run of the optional Python opportunity comparison.

### Reproduction and next checkpoint

[Reading](../../cases/choice.md) · [Proof guide](../../formal/SELECTION.md). Run `bash formal/check.sh`, `python3 -m unittest discover -s tests -v`, `python3 inquiry.py` and `python3 integration/progress.py`. Six named results and 30 examples cover omitted, late, renewed or disputed options, identity scope and handoff. No case establishes actual payment.

**CARE-003.** Read positions 9 and 10, [Cases.lean](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/Cases.lean) and [Judgment.lean](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/Judgment.lean). Position 11 is complete. Ask when a reason to warn supports an intervention and when it can support attribution. Test an unchanged warning with weak evidence of fit, a different revision and a reply after the last useful hour. Compare Book I's Article VI with Book III's upstream accountability test.
