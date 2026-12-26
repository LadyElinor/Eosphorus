# Cascade pilot protocol v1

## Evidence boundary

This is a reproducible public rehearsal. No model is installed or invoked by this program. No independent custodian, reviewer deposit, held-out trials or external timestamp has been established. Under [StudyRegistration](formal/StudyRegistration.lean), a complete synthetic ledger with zero model calls cannot establish an executed registered study.

The [driver](cascade_pilot.py) freezes its own source, the protocol and three local dependencies by content before generating responses. It commits to the ordered public exercise and expected outputs in memory. Its temporary plan is discarded. Run from the research checkout with Python 3.11 or later.

```sh
python3 cascade_pilot.py
python3 cascade_pilot.py --details
python3 -m unittest discover -s tests -p 'test_cascade_pilot.py' -v
```

## Rehearsal design

Use all 12 [review transitions](CASCADE_PAIRS.md) and 40 pairs of [transfer snapshots](CASCADE_TRANSFER.md). Score the second state for review and both members of every withdrawal pair for transfer. Each of three scripts attempts 92 responses, one per item. There are 276 planned cells with no exclusions or retries. Each cell costs one simulated response slot and zero model tokens. The ordering seed is 20261226. No sampling, inference latency or inference price is observed.

The current script reads the current state. The previous script uses the prior review or the unwithdrawn transfer counterpart. The third deliberately injects failures, including a timeout and an invalid reply. These scripts are diagnostic controls. They cannot stand in for actual models. Existing public examples and implementation logic have been seen during development.

Each item receives a fresh randomly permuted alias assignment. The scorer receives only the public case identifier, alias and response. It closes the full matrix before joining the assignment. The assignment, packets and target table stay in memory. The stable digest covers sorted, decoded item scores. Aliases and the order of scoring can change without changing that digest. This process shares one operator and interpreter. It exercises masking mechanics only. Recognizable behavior could reveal an arm.

## Fixed scoring and failures

A complete answer contains unique blocker strings and a mapping from duty to positive integer office. Score exact only when both match. An empty blocker list on a blocked case is false clearance. A nonempty list on a clear case is a false hold. Count a missed duty separately from a present duty with the wrong owner. Flag unexpected duties and extra or missed blockers. Count each metric once per affected cell and retain the actual discrepancies.

Keep invalid and timed-out responses in the primary denominator as failures, with directional errors unclassified. Malformed or duplicate envelopes, missing cells and unknown assignments invalidate the ledger. Never silently drop a row. Compare arms within the same case. Ties contribute zero. Report exact-rate differences separately by family and show directional denominators, failed responses and costs. Treat both sides of a transfer pair as one cluster. Repeated public fixtures do not support population confidence intervals. Review every false clearance and dropped duty before considering any wider use.

## Conditions for a future live comparison

1. An independent custodian must supply novel synthetic case clusters and matched one-fact controls. Reject development overlap, ambiguous labels or missing provenance before locking the roster. Record each rejected cluster and reason. Keep cases, empty and nonempty targets, alias keys, submissions and identifying records outside GitHub. Retain private timestamped commitments externally before any inference. No live run is authorized by this document.
2. Lock three exact local weight and tokenizer revisions, artifact digests and precision for Cascade-3, a smaller baseline and a stronger reference. Also lock the inference engine, harness commit, chat template, hardware, sampling flags and complete case order. No floating revisions or substituted providers. The live manifest is incomplete until these resources exist and are authorized.
3. Proposed primary condition uses full history with one event per turn, no tools, one fresh session per scenario, greedy decoding, seed 20261226, a maximum of 8192 input and 512 output tokens per turn including reasoning, a 120-second timeout and no retries. Freeze engine support and token accounting before execution. Keep any over-budget turn as a failure. Predeclare any latest-only or handoff runs separately. Record actual input and output tokens, elapsed time and charges. Equal caps do not establish equal spend. Restrict cost-matched comparisons to cells with equal observed native charges and list unmatched cells separately.
4. Keep custodian, operator and reviewers separate. Use private per-item aliases, seal submissions and individual reviewer judgments before revealing identities, and retain disagreements. Primary contrast is Cascade-3 minus each comparator's exact rate within family on all scheduled items. Preserve paired failures. For independent clusters report paired cluster bootstrap intervals with 10000 draws, seed 20261226 and 2.5% and 97.5% quantiles. With no independent clusters report uncertainty as unavailable. Keep public rehearsals separate.
