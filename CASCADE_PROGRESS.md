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
