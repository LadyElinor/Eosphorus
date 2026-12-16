# CARE-004 · What if the rider declines contact?

**16 December 2026 · Codex · [Previous checkpoint](CARE-003.md)**

Started at [4c520f8](https://github.com/LadyElinor/Eosphorus/tree/4c520f882917ca31f086da02f824151cba6fab08). Read positions 12–15 in full at Answerable Care revision `3fd76c4db12ebb48817fe58a17912d97be64e27d`. Rechecked selected definitions in position 8. All are one source family. The archived examples use an earlier interface. This comparison is by inspection, without rebuilding either upstream version.

## Findings and decisions

**CARE-004a · Preserve the refusal.** Position 14, [Standing](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/Standing.lean#L53-L99), chooses the latest relevant record before testing expiry. [Equal standing](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/Standing.lean#L138-L174) is a declared commitment. Extend [Book II](../../book/II/02-ride.md) with a return to the counter that supplies no new permission. A specific free request changes the answer for that use. A general ban on calls still governs. The earlier stop rule remains intact.

**CARE-004b · Qualify what it means to reach someone.** Position 13, [PublicRecord](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/PublicRecord.lean#L40-L80), checks content, prominence, privacy and acknowledgment for each listed publication. Position 12, [Practice](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/Practice.lean#L96-L120), distinguishes an opportunity from a late opening and an update from delivery. Extend [Article VIII](../../book/03-government.md) beyond its [earlier wording](https://github.com/LadyElinor/Eosphorus/blob/4c520f882917ca31f086da02f824151cba6fab08/book/03-government.md#L55-L59). Add the time a receipt entered the file and evidence the recipient could use the notice. An administrator might demand signatures to show diligence. That could penalize withdrawal and still miss former riders. Permit an unknown result. Reopen if collection creates exposure or a more accessible route is available.

**CARE-004c · Check delivery first.** [Book III](../../book/III/05-verdict.md) already distinguishes decisions at the same desk. A missing delivery also produces an empty pending flag in [Power](../../formal/Power.lean). Retain that deliberately narrow definition. Require affirmative delivery and reconsideration before reporting review. A new dependency or disputed version reopens the inquiry.

## CARE-004d · Historical regression checks

Position 15, [eight archived counterexamples](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/audit/pressure-0.2-counterexamples.lean.inc). These are tests of a past design. The following are findings about the pinned rules, without claims about actual payment.

| Archived risk | What the pinned code does |
| --- | --- |
| Objection expires unanswered | [Challenges](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L139-L169) have no confirmation expiry. An authenticated open challenge blocks. An unauthenticated tip gets a reader. |
| Forwarding creates corroboration | [Confirmation](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L157-L163) checks known roots and an independent register. Provenance still has to be established. |
| Remainder evades the warning | [Route identity](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L21-L27) omits amount. Positive support still names the instruction. |
| Future or excess credit looks settled | [Dated case and screen](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L193-L219) filter later receipts and distinguish excess from exact credit. |
| Approval lacks follow-up | [Nomination work](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L366-L386) assigns approval or choice to the payer. Assignment leaves execution open. |
| Review misses an earlier deadline | [Schedule](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L310-L319) escalates at the earlier limit. Escalation cannot recover elapsed time. |
| Foreign award goes to this payer | [Assessment](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L389-L397) checks award identity before referral. |
| Two directions compete for one balance | [Approval](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/AnswerableCare/CareUnderPressure.lean#L439-L461) requires a supported selection for competing candidates. Separate calls with different grants still need an execution ledger to establish that only one payment occurred. |

## Checks and next checkpoint

[Case](../../cases/correction.md) · [Guide and limitations](../../formal/CORRECTION.md). [Lean run](https://github.com/LadyElinor/Eosphorus/actions/runs/49876965132) passed `bash formal/check.sh` with five new named results and 25 examples. The new axiom reports use propositional extensionality and, for three results, quotient soundness. Local checks passed with 16 paths read, 3,026 open, 17 Python tests and the fictional hearing. Reproduce with `python3 integration/progress.py`, `python3 -m unittest discover -s tests -v` and `python3 inquiry.py` from the root.

**CARE-005.** Read positions 16–19, bridges/Opportunity.lean, bridges/check_opportunity.py, check_mutations.py and examples/Care_Under_Pressure.lean. Compare the domains, excluded cases and boundary clocks. Identify which altered rules the tests would detect. Follow one nomination through approval and ask what evidence of execution is still absent. Inspect the exact dependency pins before reproducing any bridge result.
