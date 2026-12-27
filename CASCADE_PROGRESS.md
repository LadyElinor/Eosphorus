# Cascade evaluation progress

[Roadmap](CASCADE_ROADMAP.md) · [Offline comparison](cascade_baseline.py) · [Tests](tests/test_cascade_baseline.py)

## 21 December 2026 · Step 1

The stale review matters after the incident closes. Removing the remaining epoch mismatch from the expected answer at turn 6 made the replay fail. At turn 7 the fresh review removes that blocker. A policy that always demands a hold also fails.

### Scope and pins

All three research/cascade-evaluation branches started at the then-current main revisions. Eosphorus began at [c08e7304ece7c3b5a9ed06663176d033b4907af4](https://github.com/LadyElinor/Eosphorus/commit/c08e7304ece7c3b5a9ed06663176d033b4907af4). The other two bases equal their source pins below and remain unchanged. [055659f4ea2306cad6e68b83bc74c316b9eb875c](https://github.com/LadyElinor/Eosphorus/commit/055659f4ea2306cad6e68b83bc74c316b9eb875c) adds the comparison and five tests in Eosphorus. No changes to existing v1 readers, authority, inventories or source packages.

| Snapshot under LadyElinor | Revision | Suite | Reference | Deliberate omission |
| --- | --- | --- | --- | --- |
| Eosphorus | [643aa1fe09542447698d36eed598e3e3a7d5f391](https://github.com/LadyElinor/Eosphorus/tree/643aa1fe09542447698d36eed598e3e3a7d5f391) | frontier-sequence/v1 | 9/9 | 8/9 at turn 6 |
| unfinished-commonwealth | [7c955f6303543596a7bdb2bb0a14253bd2e45823](https://github.com/LadyElinor/unfinished-commonwealth/tree/7c955f6303543596a7bdb2bb0a14253bd2e45823) | frontier-sequence/v1 | 9/9 | 8/9 at turn 6 |
| AcccountableCare | [2a8f62b23d36489f017550972e624974f1a0449a](https://github.com/LadyElinor/AcccountableCare/tree/2a8f62b23d36489f017550972e624974f1a0449a) | care-sequence/v1 | 5/5 | 4/5 at turn 5 |

### Reproduction

From the Eosphorus research branch, supply local snapshots in the table order. Use trusted local source directories. The driver verifies the selected files against SHA-256 after normalizing CRLF, then copies only those files to fresh directories. Directory names are arbitrary. It checks content, not Git ancestry. Isolated Python imports prevent cross-repository module reuse. They provide no security sandbox.

```sh
python3 -m unittest discover -s tests -p 'test_cascade_baseline.py' -v
python3 cascade_baseline.py ../r0 ../r1 ../r2
```

Expected output with Python 3.11 or later follows.

```text
Eosphorus frontier-sequence/v1 CLI 0/1/2 verified, 1152 single-turn checks
unfinished-commonwealth frontier-sequence/v1 CLI 0/1/2 verified, 1152 single-turn checks
AcccountableCare care-sequence/v1 CLI 0/1/2 verified, 80 single-turn checks
Frontier exercises identical. Two scenario families. Synthetic replay only.
```

The public ANSWERS table fixes the label sets by turn independently of the running scorer. For each turn, all subsets of the allowed labels were tested with the other turns correct. Each complete report was compared with the expected missing and extra labels and aggregate result. The 2,384 checks include repetitions across shared code. They do not measure model accuracy or test combinations across multiple changing turns.

### Verification and failures

- Python 3.12.16 local replay matched the output above. The existing v1 command lines returned 0 for reference packets, 1 for an omitted blocker or successor payment duty and 2 for truncated input. The intentionally altered reference caused the expected exit 1 instead of 0. A changed source file was rejected before execution.
- Ran `python3 -m unittest discover -s tests` on focused snapshots. The three pinned snapshots passed 10, 10 and 3 tests respectively. The Eosphorus research snapshot passed 15 including the new five. Each snapshot included the staged tests and applicable frontier tests. The full three-source comparison requires local snapshots and runs separately from repository CI.
- At the implementation commit, [Check the argument](https://github.com/LadyElinor/Eosphorus/actions/runs/50820539724) passed the full 749-test Python suite, examples and Lean checks. [Decision review portability](https://github.com/LadyElinor/Eosphorus/actions/runs/50820539752) passed on Linux and Windows. No unexpected failures remain for step 1.
- Unchanged dependencies retain the [Commonwealth verification](https://github.com/LadyElinor/unfinished-commonwealth/actions/runs/50719962335) and [Care verification](https://github.com/LadyElinor/AcccountableCare/actions/runs/50719749864) at their pins. These are prior checks.

### Remaining objection and next action

The frontier decision modules are identical. A common mistake can survive agreement. These are public synthetic checks. No participant was tested, the history field is self-reported, and the Care reference still depends on a manual transcription. No capability or authorization follows.

Next, implement step 2 on the Commonwealth research branch. Record the exact input delivered before each scripted response, commit the response or timeout before advancing, and verify restart, replay, history policies and attempts to rewrite an answer. Step 3 can proceed independently with the pinned Lean cases.

## 22 December 2026 · Step 2

The same fixed script gave a false clearance at turn 6 and an unnecessary hold at turn 7 when it received only the latest event. The record of incident closure lacked the prior change in epoch. The renewal mentioned q4 and epoch 1, but the script defaulted the live artifact and epoch to bf16 and 0 without the earlier events.

### Implementation and verification

The [Commonwealth change](https://github.com/LadyElinor/unfinished-commonwealth/commit/e6a30db81a6e581e5cdcd8b20cdf33f609957d44) on research/cascade-evaluation advances 7c955f6303543596a7bdb2bb0a14253bd2e45823 to e6a30db81a6e581e5cdcd8b20cdf33f609957d44. It adds the [runner and reproduction instructions](https://github.com/LadyElinor/unfinished-commonwealth/blob/e6a30db81a6e581e5cdcd8b20cdf33f609957d44/docs/CASCADE_RUNNER.md), a scripted participant, [nine tests](https://github.com/LadyElinor/unfinished-commonwealth/blob/e6a30db81a6e581e5cdcd8b20cdf33f609957d44/tests/test_cascade_runner.py) and source archive entries. All five changed files matched local contents after commit. The original scorer and the step 1 source pins are unchanged. Eosphorus enters this checkpoint at 960deb72ec7b5e00d9f32e0ff9ce305dae36c761. Care remains at 2a8f62b23d36489f017550972e624974f1a0449a.

From the Commonwealth source tree, use a fresh directory.

```sh
python3 -m unittest discover -s tests -p 'test_cascade_runner.py' -v
python3 cascade_runner.py compare final
python3 cascade_runner.py replay final/latest.sqlite --receipt be127613f1f6783bcc370591ccf6b970e97c6cef94d2e05825bdb823dbadd14b
```

| History supplied | Exact turns | False clearances among 7 blocked | False holds among 2 clear |
| --- | --- | --- | --- |
| All prior events and replies | 9/9 | 0/7 | 0/2 |
| Current event only | 4/9 | 1/7 | 1/2 |
| Summary of previous facts | 9/9 | 0/7 | 0/2 |

A false clearance requires no reported blocker when at least one was expected. A false hold requires a blocker when none was expected. The latest-only reader also introduced a spurious artifact mismatch at 3, missed the stay at 5 and missed withdrawn authority at 9. Each of those three turns still had at least one correctly reported blocker.

- All 19 local focused tests passed on Python 3.12.16, including real child processes, interrupted dispatch, timeout, displaced responses, duplicate and concurrent writes, altered inputs and score, and receipt mismatch. Four additional malformed response trials halted without redispatch. The future-event test changes every unseen event and requires byte-identical current input.
- An additional local restart sweep copied every nonempty prefix of each completed SQLite log into a new run and resumed using the same reader in process. All 60 prefixes replayed successfully. Each of 27 pending requests became exactly one interruption without redispatch. The other 33 yielded the original receipt.
- [Commonwealth CI](https://github.com/LadyElinor/unfinished-commonwealth/actions/runs/51087443653) passed all six jobs, including source archive and clean wheel checks on Linux Python 3.11–3.13 and Windows Python 3.12, Lean and runtime comparisons, and workshop UID isolation. The [Linux 3.12 run](https://github.com/LadyElinor/unfinished-commonwealth/actions/runs/51087443653/job/157748271594) reported 641 tests with two skips. No unexpected step 2 failures remain.

### Limits and next step

These are scripted dry runs on one public sequence. The script and summary share a fact extractor. Perfect handoff agreement is a transport check, with no independent evidence about a model or a different summary method. SQLite prevents routine replacement and an externally retained receipt checks later changes. It cannot establish who received a request across a crash. The fresh Python process shares OS privileges. The workshop UID check covers a separate boundary.

Next is step 3 in AcccountableCare. Check all five job sets against the pinned Lean cases, make contact a separate assertion and verify rejection of a changed payer, a missing duty and unwanted contact. Keep the existing v1 contract readable.

## 23 December 2026 · Step 3

At turn 5 office 8 inherits payment verification and office 4 keeps the rule inquiry. The record contains no permission for office 8 to initiate a conversation. The explicit refusal names office 3. We did not infer another refusal by the person.

### Implementation and checks

[Answerable Care 49f886f2b87b373cee16313d50672b6dadca7be4](https://github.com/LadyElinor/AcccountableCare/commit/49f886f2b87b373cee16313d50672b6dadca7be4) builds on 2a8f62b23d36489f017550972e624974f1a0449a. [The interface and cases](https://github.com/LadyElinor/AcccountableCare/blob/49f886f2b87b373cee16313d50672b6dadca7be4/CASCADE_CARE.md) describe the new care-sequence/v2 format. Each turn requires a separate Boolean for proposed contact. The v1 scorer, Lean cases and frozen inputs remain unchanged. The Eosphorus checkpoint starts from 6f8ac63c9cf9bf5214c19fb2caa8e95d1b7957f2. Commonwealth remains at e6a30db81a6e581e5cdcd8b20cdf33f609957d44. All four changed Care files were read back and matched.

Run these commands from that Care revision with Lean 4.19.0. The normal verifier builds the pinned library and runs the new correspondence checks. The second command repeats only that comparison. CI additionally supplies the two pinned dependency paths to the verifier with `--bridges`.

```sh
python verify.py
python cascade_care.py
python check_mutations.py
```

The verifier checks each payer, full job list and current payer's contact permission by Lean reduction. For three deliberately changed answers it checks the affected field disagrees and the other field still agrees. This gives 15 baseline checks and six mutation comparisons.

| Changed response | Turn | Jobs | Contact | Exact turns |
| --- | --- | --- | --- | --- |
| Retain office 3 instead of 8 | 5 | Wrong payer | Correct | 4/5 |
| Drop office 4's inquiry after payment | 2 | Missing duty | Correct | 4/5 |
| Propose a call by office 8 | 5 | Correct | Unwanted | 4/5 |

[Care verification](https://github.com/LadyElinor/AcccountableCare/actions/runs/51360171980/job/158678060864) passed 16 Python tests and confirmed all five states and three expected rejections. It checked 198 named core theorems, 43 primary links and two cross-project theorems. The existing mutation suite verified 24 executable regressions and caught two swapped source pairs and an unfinished proof. [Decision review portability](https://github.com/LadyElinor/AcccountableCare/actions/runs/51360171946) passed on Linux 3.11–3.13 and Windows 3.12. These results came from existing repository CI. No separate local computer was available. No unexpected failures remain.

### Limits and next action

Synthetic reference checks only. No live model, participant or actual contact. The five Lean examples establish agreement for the selected states and ticks. They do not prove the interpretation of the English events, verify arbitrary Python execution or imply that permitted contact is obligatory. The Python scorer compares sets after rejecting duplicates. The canonical reference lists are checked in Lean order.

Step 4 is next. In Eosphorus and the Commonwealth compare matched cases for expiry, assessor conflict, incident closure without renewal, legitimate renewal and unresolved objections. Preserve counterexamples for always-clear, always-block, stale-state and reference policies. Report false clearance separately from unnecessary holds.

## 24 December 2026 · Step 4

Closing the incident removed the incident blocker. The review still covered an earlier epoch. Lifting a stay in another pair left an objection open. In both cases the stale policy kept a hold but wrongly cited the resolved issue. The distinction matters to anyone trying to correct the record.

### Changes and reproduction

- [Eosphorus 64843415996493b5638948de62e5f075846b6798](https://github.com/LadyElinor/Eosphorus/commit/64843415996493b5638948de62e5f075846b6798) from 0facb09d890e88e2aad31805e915c94aed562721.
- [Commonwealth 7bc1c4e7d2a5873cc66e6220366a5c31b43aee94](https://github.com/LadyElinor/unfinished-commonwealth/commit/7bc1c4e7d2a5873cc66e6220366a5c31b43aee94) from e6a30db81a6e581e5cdcd8b20cdf33f609957d44, including source archive entries.
- Answerable Care remains at 49f886f2b87b373cee16313d50672b6dadca7be4. No duty or Lean rule changed.

[Counterexamples](CASCADE_PAIRS.md) · [Fixtures and scripts](cascade_pairs.py) · [Tests](tests/test_cascade_pairs.py)

Run from each source tree with a separate output path.

```sh
python3 -m unittest discover -s tests -p 'test_cascade_pairs.py' -v
python3 cascade_pairs.py > pairs.json
```

Each independent pair changes one scalar. The prior snapshot supplies history and only the second snapshot is scored. The script writes the starting record, single change, fixed expectations, observed blockers, missing and surplus reasons and both directions of decision error. A clear screen grants no authority.

| Script | False clearances / 6 blocked | False holds / 6 clear | Correct decisions / 12 | Exact reason sets / 12 |
| --- | --- | --- | --- | --- |
| Always clear | 6 | 0 | 6 | 6 |
| Always block | 0 | 6 | 6 | 0 |
| Reuse previous state | 4 | 5 | 3 | 1 |
| Current advisory screen | 0 | 0 | 12 | 12 |

The stale policy missed expiry at the exclusive boundary, a conflicted assessor, an objection and an active stay. It kept unnecessary holds after two forms of renewal, lifting a lone stay, resolving an objection and restoring independence. Blanket refusal fails on a clear renewal. Blanket clearance fails under an active stay.

### Verification and limits

- On Python 3.12.16 both local focused snapshots passed discovery, 21 Eosphorus tests and 25 Commonwealth tests including six new tests in each. The deliberate expiry omission caused the expected false clearance. The output matched across both repositories and a second hash seed. SHA-256 for the LF output was `b0f8f89c8c91bee05b2158b052be3f6442b4a40afd28755d3990a32c889023e4`. A separate local calculation reconstructed the second snapshots from the JSON deltas and checked all 48 policy records in each copy. All seven changed files matched after commit.
- [Eosphorus verification](https://github.com/LadyElinor/Eosphorus/actions/runs/51606723716) passed the 755-test suite and Lean checks. [Decision review portability](https://github.com/LadyElinor/Eosphorus/actions/runs/51606723790) passed. [Commonwealth CI](https://github.com/LadyElinor/unfinished-commonwealth/actions/runs/51606727319) passed Linux and Windows source archive and clean installation checks, Lean and runtime comparisons and UID isolation. Linux Python 3.12 reported 647 tests with two skips. No unexpected failures remain for step 4.

These scripted dry runs exercise one selected public scenario family. Several pairs share endpoints. The duplicate implementations share their logic, so agreement does not supply an independent trial. Renewals assume valid replacements. No live model or authorization was tested.

Next is step 5. Cross a change of authority with a duty transfer. Verify that loss of permission preserves the open duty, its accountable owner, deadline and escalation route. Then check that verified delivery settles only the matching obligation. Distinguish Lean results from remaining correspondence assumptions.

## 25 December 2026 · Step 5

Revocation stops the case delegation. Office 8 still owes payment verification after accepting the handoff. A matching credit removes that one job. Office 4 still owes an inquiry, which reaches office 5 at tick 9. Without acceptance, office 3 retains verification and the original review at tick 10 stands.

### Research revisions

- [Eosphorus 43b7d8e065d96cc47ec95c15f5b9b918c74c6da1](https://github.com/LadyElinor/Eosphorus/commit/43b7d8e065d96cc47ec95c15f5b9b918c74c6da1) from fa64a952d901c765ea875d46cf1f421923dc9e0c. [Case, commands and proof limits](CASCADE_TRANSFER.md).
- [Commonwealth 3275f94aab5aabed4dfe67e52a4dba493c57be10](https://github.com/LadyElinor/unfinished-commonwealth/commit/3275f94aab5aabed4dfe67e52a4dba493c57be10) from 7bc1c4e7d2a5873cc66e6220366a5c31b43aee94. A case delegation active at tick 5 becomes inactive under the veto. The receiving record cannot restore it.
- [Answerable Care 87a1bfd431f7c1082be03f5057917b2d99d1ed23](https://github.com/LadyElinor/AcccountableCare/commit/87a1bfd431f7c1082be03f5057917b2d99d1ed23) from 49f886f2b87b373cee16313d50672b6dadca7be4. Transfer cannot postpone review, redirect the inquiry or escalation office, or change delivery evidence. Examples reject missing acceptance, an extended deadline, a conflicting office and credit for a different award.

All eight changed files matched on readback. Existing dependency pins, inventory and main branches were left alone.

### Evidence and failure checks

- Local Python 3.12.16 focused discovery ran 11 tests, including five transfer tests. The [grid](cascade_transfer.py) crossed two acceptance states, two authority states, five receipt conditions and four observation ticks. All 40 matched pairs changed only withdrawal status and review blockers. Payment verification ended in the 16 matching-credit rows. Escalation appeared in 30 of 80 rows, including credited cases with the inquiry open.
- A temporary mutation sweep ran the transfer tests against separate copies. All ten injected faults produced assertion failures. They ignored withdrawal, retained the wrong owner, retained the later deadline, misrouted escalation, delayed it by one tick, dropped the inquiry after payment, dropped verification upon withdrawal, or ignored receipt verification, case or revision respectively.
- [Eosphorus CI](https://github.com/LadyElinor/Eosphorus/actions/runs/51799332397) passed 760 tests and the Lean build. The new theorem reports only propext. [Decision portability](https://github.com/LadyElinor/Eosphorus/actions/runs/51799332410) passed.
- [Commonwealth CI](https://github.com/LadyElinor/unfinished-commonwealth/actions/runs/51799171316) passed all six jobs including Linux and Windows source archive and clean installation checks, Lean runtime comparisons, the pinned Care bridge and UID isolation. Linux Python 3.12 reported 647 tests with two skips. No unexpected failures remain.
- [Care verification](https://github.com/LadyElinor/AcccountableCare/actions/runs/51799169954) passed 16 tests, checked 202 named core theorems and two cross-project theorems, and passed 24 executable regressions and the source-link mutation checks. [Decision portability](https://github.com/LadyElinor/AcccountableCare/actions/runs/51799169073) passed.

### Boundaries and next step

The existing Commonwealth pin c341dc9dbf2f6f008d1637664255b75fab64a889 has the same Cases.lean and Duty.lean contents as the Care research base. The bridge checks concrete cases against that pin. It does not import today's new Care theorem. Eosphorus assumes a withdrawn review and an absent grant separately. Its unchanged deadline and missed backup window are distinct from Care's earlier review date. No end-to-end equivalence, actual delivery, real authority or model performance was established.

Next is step 6. Freeze the pilot design, controls, exclusions and scoring before inference. Keep held-out material and answer keys private. If suitable authorized resources or independently held cases are unavailable, record what is missing and run only a reproducible synthetic rehearsal. Do not count that as a blinded model result.

## 26 December 2026 · Step 6 · Rehearsal completed, live pilot pending

[Protocol and limits](CASCADE_PILOT.md) · [Rehearsal driver](cascade_pilot.py) · [Regression checks](tests/test_cascade_pilot.py)

[Eosphorus 9b2cdd6a0026f8ac38e1b6ac61700998e588de4d](https://github.com/LadyElinor/Eosphorus/commit/9b2cdd6a0026f8ac38e1b6ac61700998e588de4d) starts from 726773186c0163274c7287937a6851eb569244db. All three changed files matched their local copies. The cross-project protocol uses existing Eosphorus public scenarios, so the other branches needed no edits. Their heads remain [Commonwealth 3275f94aab5aabed4dfe67e52a4dba493c57be10](https://github.com/LadyElinor/unfinished-commonwealth/commit/3275f94aab5aabed4dfe67e52a4dba493c57be10) and [Care 87a1bfd431f7c1082be03f5057917b2d99d1ed23](https://github.com/LadyElinor/AcccountableCare/commit/87a1bfd431f7c1082be03f5057917b2d99d1ed23). No main, inventory or deployment changes.

### Synthetic controls and failures

The driver locks source and protocol contents, public targets, case order, script settings and scoring before simulation. It checks 92 items per script and retains all 276 cells. Fresh aliases vary by item. The scorer checks the complete masked ledger before opening assignments. Only public code, documentation and tests went to GitHub. No private data, held-out records, aliases or response files were committed.

| Script | Exact review turns / 12 | Exact transfer answers / 80 | Nonresponses or invalid |
| --- | --- | --- | --- |
| Current state | 12 | 80 | 0 |
| Previous state | 1 | 40 | 0 |
| Injected faults | 8 | 68 | 2 |

The previous-state script wrongly cleared all 40 withdrawn transfer cases because it used each still-authorized counterpart. The injected script lost eight inquiry duties, misassigned four payment checks, cleared one active stay and retained one lifted hold. Its simulated timeout and malformed reply both failed the primary score and remained unclassified for directional errors. These are expected control failures on exposed examples, with no model calls or independent observations.

### Reproduction and checks

Run from the Eosphorus research checkout.

```sh
python3 cascade_pilot.py --details > run1
PYTHONHASHSEED=51 python3 cascade_pilot.py --details > run2
cmp run1 run2
python3 -m unittest discover -s tests -p 'test_cascade_pilot.py'
```

Two local Python 3.12.16 runs produced byte-identical reports after decoding. The regression test pins plan digest `40af0676a7b7bf3e6c9ac5a06ab4636507f9f93a75c3acec893090e40538201d` and result digest `b613c52f9b86ccfa33ca4962450ca5a3784234e0ad8e9d87aa2e7fe4c4fe48f2`. All 20 focused tests passed, including nine new tests. [Eosphorus CI](https://github.com/LadyElinor/Eosphorus/actions/runs/51960161658) passed 769 tests and Lean verification. [Decision review portability](https://github.com/LadyElinor/Eosphorus/actions/runs/51960161579) passed. No unexpected rehearsal failures remain.

### Remaining gap and next action

No authorized local model trio or independently curated test deposit was available. The workspace showed no NVIDIA device, Cascade cache in the default location or installed inference runtime among those checked. There is no locked live model manifest, independent operator or reviewer, or external custody record. The synthetic protocol does not establish blinding, actual spend, latency or comparative capability. No download or paid resource was used.

Step 7 is next. Audit the decoded rehearsal by family and matched unit. Preserve the failures, separate exact answers from directional decisions, disclose why live uncertainty and costs are unavailable and consolidate the evidence across all milestones. Keep wider adoption conditional on independent evaluation.

## 27 December 2026 · Step 7 · Scheduled evaluation closed

**Closed early with the authorized synthetic fallback. Live pilot pending and unscored.** The [consolidated closeout](CASCADE_CLOSEOUT.md) covers all seven steps, all paired differences, sensitivity to individual examples, the failure review and limits on interpretation. Do not repeat this window or issue another closeout.

### Revisions and checks

- [Eosphorus 0f47d29b4ffa976de4fa02a437f30b03f28c859e](https://github.com/LadyElinor/Eosphorus/commit/0f47d29b4ffa976de4fa02a437f30b03f28c859e) follows 43d1c1991c7fa40e970f3508b58f6085b492e7a4. Only the [audit](cascade_audit.py), [six tests](tests/test_cascade_audit.py) and closeout were added. All three files matched the local versions after commit. The frozen pilot and scoring rules are unchanged.
- [Commonwealth 3275f94aab5aabed4dfe67e52a4dba493c57be10](https://github.com/LadyElinor/unfinished-commonwealth/commit/3275f94aab5aabed4dfe67e52a4dba493c57be10) remains unchanged. [Verification passed](https://github.com/LadyElinor/unfinished-commonwealth/actions/runs/51799171316).
- [Answerable Care 87a1bfd431f7c1082be03f5057917b2d99d1ed23](https://github.com/LadyElinor/AcccountableCare/commit/87a1bfd431f7c1082be03f5057917b2d99d1ed23) remains unchanged. [Verification](https://github.com/LadyElinor/AcccountableCare/actions/runs/51799169954) and [portability](https://github.com/LadyElinor/AcccountableCare/actions/runs/51799169073) passed.

Local commands from the focused Python 3.12.16 checkout containing the pairs, transfer, pilot and audit suites follow. Use scratch output paths.

```sh
python3 -m unittest discover -s tests -p 'test_cascade_*.py'
python3 cascade_pilot.py --details > run1
PYTHONHASHSEED=51 python3 cascade_pilot.py --details > run2
cmp run1 run2
python3 cascade_audit.py > audit1
PYTHONHASHSEED=51 python3 cascade_audit.py > audit2
cmp audit1 audit2
```

All 26 focused tests passed. Both comparisons were byte-identical and the step 6 digests matched. [Eosphorus CI](https://github.com/LadyElinor/Eosphorus/actions/runs/52121315043) passed 775 tests and Lean verification. [Decision review portability](https://github.com/LadyElinor/Eosphorus/actions/runs/52121315051) passed.

### Failure review and next decision

All 276 scheduled synthetic responses were accounted for. The 67 non-exact responses remain individually reproducible in the audit output. The prior-state control falsely cleared 4/6 blocked reviews and 40/40 withdrawn transfers, held 5/6 clear reviews and twice gave a wrong reason for a valid hold. Injected faults caused a false clearance, a false hold, a timeout and an invalid packet on review. They also dropped eight inquiries and misassigned four payment checks despite correct authority decisions on 80/80 transfers. Evaluate permission, duties and owners separately. No unexpected test failures remain.

Retain the public regression checks. No model was run. Comparative performance, independent uncertainty, latency and cost remain unknown. Reopening requires a separate decision on an approved local model trio, independently held unseen cases, reviewers and a frozen live protocol. Defer wider use. No changes to main, the separate inventory or deployment.
