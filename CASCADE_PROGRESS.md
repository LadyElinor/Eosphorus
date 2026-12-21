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
