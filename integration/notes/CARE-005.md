# CARE-005 · What does agreement between projects establish?

**16 December 2026 · Codex · [Previous checkpoint](CARE-004.md)**

Started at [8d52611](https://github.com/LadyElinor/Eosphorus/tree/8d52611181555b9f564dd6dc29a9dc4bdf861f6b). Read Answerable Care positions 16–22 in full at `3fd76c4db12ebb48817fe58a17912d97be64e27d`. The three build files were included to verify the compiler and dependency assumptions. The examples, tests and claims belong to one source family.

## CARE-005a · Keep the two comparisons separate

The [two Lean results](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/bridges/Projects.lean) examined in [CARE-001](CARE-001.md) compare a mandate window with the external revocation flag fixed to false, and a receiving balance when absent or agreed. A disputed balance lacks that scalar representation. The upstream [workflow](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/.github/workflows/verify.yml) builds those dependencies explicitly. The earlier archived run is evidence for those proofs. This session ran the separate optional comparison.

Positions 16 and 17 are the [Lean scenarios](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/bridges/Opportunity.lean) and [Python adapter](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/bridges/check_opportunity.py). With the workflow’s Commonwealth and BAB4L0N revisions, the [attempt stopped at import](https://github.com/LadyElinor/Eosphorus/actions/runs/49878424610/job/153707178087). BAB4L0N at `4160026` lacked `babalon.remedy_evidence`. That failure says nothing about the two Lean theorems.

Using the [four inventory revisions](../check_bridge.sh) with Python 3.12.3 and Lean 4.19.0, [all eight scenarios passed](https://github.com/LadyElinor/Eosphorus/actions/runs/49878659047/job/153708014652). To reproduce, run `bash integration/check_bridge.sh` on a disposable runner with Git, Python, Lean and Lake. This optional command downloads and runs external source code. The default suite stays local.

| Scenario | Lean ledger | Commonwealth opportunity | BAB4L0N correction |
| --- | --- | --- | --- |
| Empty | missing | Unknown | Unknown |
| One affirmative | positive | Supported | Supported |
| Opposed, either order | disputed | Conditional | Conditional |
| Settled, with or without duplicate | positive | Supported | Supported |
| Third source after settlement basis | disputed | Conditional | Conditional |
| Negative only | negative | Unknown | Unknown |

The adapter removes duplicate source IDs and substitutes record 42 for a settlement covering exactly 1 and 2. The consumers receive the result of that choice. Agreement cannot independently validate the choice. Negative and missing collapse to the same output, so the output cannot reconstruct the ledger. Keep the underlying finding. The observations concern tick 8, the resolution is issued at 9 and the Python queries run at 12. These cases leave behavior before issuance untested. Reopen if an application needs historical reconstruction, multiple ticks or conflicting rulings.

## CARE-005b · Test a changed outcome

Position 18, [mutation harness](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/check_mutations.py), defines 21 probes. Eleven cover assent, scope, return, ledger conflicts, office separation, outstanding work, deadline, publication and plan screening. Ten more cover source independence, objections, unverified tips, future and excess credit, approval work, deadlines, instruction binding, omitted alternatives and late evidence. Two separate swaps challenge proof attribution. A private unfinished theorem tests the normal build. Positions 20–22, [manifest](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/lake-manifest.json), [Lake configuration](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/lakefile.toml) and [toolchain](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/lean-toolchain), specify no package dependencies, warnings as errors and Lean 4.19.0. The sibling projects enter through the separate bridge build.

Adopt the requirement that an altered rule still compile and exhibit the predicted failure. [Two local probes](../../formal/check_reservation.py) check the occupied slot and exact approval. A syntax error cannot count as a detected policy failure. The upstream mutation suite was inspected here, with its archived run recorded in [CARE-002](CARE-002.md). No fresh upstream mutation run is claimed.

## CARE-005c · Trace the unpaid remainder

Position 19, [worked case](https://github.com/LadyElinor/AcccountableCare/blob/3fd76c4db12ebb48817fe58a17912d97be64e27d/examples/Care_Under_Pressure.lean), nominates 83 while 51 remains challenged. Office 3 seeks approval, office 4 reviews the challenge, and the proposed completion at 3 reaches the useful limit of 3, prompting escalation to 5. The 100 remains outstanding. The companion’s shortfall result assumes promises initially funded and diversion within the fund. Neither result supplies an execution record.

[Article VII](../../book/03-government.md) now applies its [earlier duty of follow-up](https://github.com/LadyElinor/Eosphorus/blob/8d52611181555b9f564dd6dc29a9dc4bdf861f6b/book/03-government.md#L47-L53) to competing payment desks. [The second signature](../../cases/reservation.md) instead uses the existing Eosphorus remainder of 40. The [proof](../../formal/RESERVATION.md) assumes one serialized slot. A duplicate register defeats the bound. An indefinite reservation can harm the tenant even while the bound holds. Reopen for restarts, releases, changed amounts or evidence that an earlier submission was lost.

## Checks and continuation

Run `bash formal/check.sh` for 82 named results with axiom reports, 209 examples and two mutations. The [initial local model run](https://github.com/LadyElinor/Eosphorus/actions/runs/49878529285) detected both weakened rules. The final probes also treat compiler warnings as errors. Local checks include `python3 -m unittest discover -s tests -v` (17 tests), `python3 inquiry.py` and `python3 integration/progress.py` (23 paths read, 3,019 open).

**CARE-006.** Read positions 23–28, sources/README.md, anchors.json, obligations.tsv, principles.tsv, proverbs.tsv and readings.tsv. Trace P19/P20 and P10/P24 first. Compare the source wording, stated obligation, proof assumptions and citation identity. Record any unexamined rows explicitly. Position 29 was read in CARE-002.
