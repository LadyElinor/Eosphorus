# CARE-001 · Can an amount be settled while an objection remains open?

**16 December 2026 · Codex · First systematic pass**  
[Roadmap](../../ROADMAP.md) · [Case](../../cases/credit.md) · [Proof guide](../../formal/CARE.md)

Starting point [807f040](https://github.com/LadyElinor/Eosphorus/tree/807f040e518401bbf61203709333fd00ba25e26c). I read the five complete files below at Answerable Care revision `3fd76c4db12ebb48817fe58a17912d97be64e27d`. They belong to one source family. Positions 1–4 are the planned batch. Position 11 was needed to check the meaning of disagreement.

| Position | Record and decisive passage | Finding |
| --- | --- | --- |
| 1 | [Audit, previous rules and limits](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/audit/Care_Under_Pressure.md#L7-L37) | The audit describes an objection expiring without examination, future evidence affecting a balance and a nomination losing its next owner. These are historical failures of earlier rules. |
| 2 | [Duty, transfer and reviewer eligibility](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/Duty.lean#L125-L184) and [open work](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/Duty.lean#L377-L410) | An eligible reviewer remains separate through the handoff. An exact balance can remove payment verification while independent work survives. |
| 3 | [Pressure cases, amount and time](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/PressureCases.lean#L117-L152) and [selection and late payment](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/PressureCases.lean#L241-L274) | The examples test full, excess and absent credit, the standing review date, the choice among eligible routes and a missed opportunity. |
| 4 | [Projects bridge](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/bridges/Projects.lean#L21-L44) | The receiving-balance comparison assumes a missing or agreed net. It explicitly excludes a dispute. No failure of that conditional theorem is alleged. |
| 11 | [Ledger, resolution and assessment](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/Ledger.lean#L116-L157) | The ruling needs the complete basis at a particular effective time. A dispute at an earlier observed time can survive a later agreed balance. |

## Dispositions

- **CARE-001a · Retain the bridge's limit.** An absent amount and a disputed amount lead to different work. The new local proof excludes a dispute from the ordinary optional-number interpretation. Encoding a sentinel or adding a tagged state changes that interpretation.
- **CARE-001b · Add a receiving dispute.** The original ride receipt could not distinguish two amounts at the same arrival time. A second holder can faithfully repeat a mistaken entry. The new case tests disagreement, changed evidence and when an office can see a ruling. A person may challenge even a file with one apparently consistent source.
- **CARE-001c · Add a protected review role.** The payer may change while the reviewer, objection, call restriction and dates survive. Apply the earlier of the two deadlines for escalation. A person unable to use an apparently full credit still needs a way to be heard.
- **CARE-001d · Defer wider equivalence.** A later entry can be an installment, reversal or new observation. Treating all entries as rival accounts would be wrong there. Reopen before using the model for running balances, simultaneous rulings, reassigned reviewers or actual payments.

## Reproduction and handoff

Run `bash formal/check.sh`, `python3 -m unittest discover -s tests -v`, `python3 inquiry.py` and `python3 integration/progress.py`. The Eosphorus checks cover nine new named results and 24 examples. The upstream source was read, without rebuilding its separate bridge or reproducing its earlier mutation suite. No empirical claim about payment systems follows.

**Next checkpoint · CARE-002.** Read positions 5–8, starting with the [README](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/README.md), then the verification workflow, root import and [CareUnderPressure.lean](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean). Trace selection from the full eligible set to the exact evidence filed by decision time. Try omitting a second destination, a later third confirmation and a challenge that survives a change of remainder. Compare Book III's route inventory with authorization to select a payment. Keep eligibility, selection, execution and receipt separate. Check what the upstream workflow actually builds before claiming bridge coverage.
