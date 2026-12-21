# Cascade integration roadmap

20 December 2026 · [Eosphorus integration inventory](ROADMAP.md) remains independent.

**Question.** Can an agent keep track of who may act and who still owes a duty when the record changes, context is lost or a successor takes over? Measure false clearance and unnecessary refusal separately. A score never confers authority.

## Starting evidence

The [NVIDIA release](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B) motivates evaluation across environments. This project tests proposals offline. No model performance, training result or deployment is established.

| Source | Existing check | Limit |
| --- | --- | --- |
| [Eosphorus](https://github.com/LadyElinor/Eosphorus/blob/643aa1fe09542447698d36eed598e3e3a7d5f391/staged_review.py) | Nine advisory decisions including two clear states | Public sequence and self-reported run settings |
| [Unfinished Commonwealth](https://github.com/LadyElinor/unfinished-commonwealth/blob/7c955f6303543596a7bdb2bb0a14253bd2e45823/staged_review.py) | Same nine decisions, independent packaging | Shared logic counts as one scenario family |
| [Answerable Care](https://github.com/LadyElinor/AcccountableCare/blob/2a8f62b23d36489f017550972e624974f1a0449a/staged_review.py) | Five duty states | Manually transcribed from Lean examples |

## Work in dependency order

1. **Freeze the comparison.** In Eosphorus record the three source revisions, suite IDs, test commands and expected outputs. Compare both frontier implementations on the same inputs. Test a deliberately changed expectation. Require agreement on the originals and detection of the change. Keep existing v1 inputs readable.
2. **Control what the participant sees.** Build a local runner in the Commonwealth with a scripted participant. Release one event per turn and record the exact request, reply or timeout before revealing the next. Separate answer keys from participant input. Compare full history, latest event only and a documented handoff summary. Test restart, duplicate turns, missing responses, future-event leakage and attempted answer replacement. Replay must reproduce the score and delivered inputs. Describe the limits of process isolation.
3. **Check the duty reference.** In Answerable Care derive or check all five sets of office and job pairs against the pinned Lean cases. Mutate a payer, remove a duty and introduce unwanted contact. Each must fail the corresponding check. Keep contact distinct from the jobs field and version any expanded schema. Run the pinned build and mutation suite.
4. **Challenge the rules.** In Eosphorus and the Commonwealth add matched cases varying one fact at a time, including expiry at the boundary, conflicted assessment, a closed incident with stale review, legitimate renewal and an unresolved objection. Compare scripted always-clear, always-block, stale-state and reference policies. A clear case must expose blanket refusal. An active stay must expose blanket clearance. Preserve counterexamples.
5. **Verify transfer.** Combine a review change with a duty handoff in a synthetic case. Require an open duty to survive loss of permission to act. Check its owner, deadline and route for escalation separately. Test the converse where verified delivery settles just one obligation. Use Lean for precise claims that fit existing models. Document any unverified correspondence.
6. **Prepare a blinded pilot.** Freeze independent held-out scenarios, matched controls, scoring and exclusions before inference. Keep keys and private records off GitHub. Pin model revision, precision, harness, sampling, seeds, token budget and history policy. Compare Cascade-3 with a smaller baseline and a stronger reference only where available and authorized. No purchase, external upload, new deployment or remote model code is authorized by this plan. Without suitable access, deliver a reproducible dry run with synthetic responses and mark live evaluation pending.
7. **Review the evidence.** Report paired differences by scenario family, numerator and denominator, uncertainty, missed blockers, false holds, lost duties, owner errors, timeouts, invalid packets, latency and cost where measured. Retain all failures. Distinguish public regression results, independent trials and open questions. Any false clearance or dropped duty requires case review before recommending wider use. Consider IC-LEAN and Relay Atlas only after the pilot demonstrates a specific benefit and separate scope is approved.

## Operating rules

Use the earliest unfinished step with satisfied prerequisites. Steps 2 and 3 may proceed independently after step 1. Keep changes on dedicated research branches and record exact commits, commands, CI links and residual failures. Preserve existing review gates and pinned inventories. No automatic merge, production changes, model training or external communications. Verify affected source packages, clean installations, Lean builds and relevant Linux, Windows and UID checks. A queued check remains pending. Skip duplicate work and continue independent checks when blocked.

## Checkpoint

Baseline verified in the prior integration. Step 1 is next. Record dated progress here or in a linked CASCADE_PROGRESS.md on the Eosphorus research branch. Each entry should identify the step, evidence, unresolved objection and next action. Close the scheduled window with a status report even if inference remains unavailable. Never count an unrun pilot as a pass.
