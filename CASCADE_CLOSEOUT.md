# Cascade evaluation closeout

27 December 2026 · Public synthetic regression work complete · Live evaluation pending

**Keep the suite for regression testing. Defer wider adoption.** The most instructive result comes from a script that got all 80 transfer decisions about authority right. It still lost eight investigations and sent four payment checks to the wrong office. A review of permission alone would have missed all twelve failures.

The scripts deliberately use current information, reuse previous information or inject errors. Their differences measure what this test can detect. No Cascade-3 or other model was called. No independent trial, external custody, real permission, payment or delivery was established.

## What survived verification

| Step | Evidence | Limit |
| --- | --- | --- |
| 1 · [Frozen baseline](cascade_baseline.py) | Both frontier implementations and the Care reference passed 2,384 single-turn checks, including deliberate changes. | Shared code and repeated fixtures give no independent replication. |
| 2 · [History and restart](https://github.com/LadyElinor/unfinished-commonwealth/blob/e6a30db81a6e581e5cdcd8b20cdf33f609957d44/docs/CASCADE_RUNNER.md) | The scripted reader matched 9/9 with full history, 4/9 with the latest event and 9/9 with a structured summary. All 60 restart positions behaved as specified. | The summary and reader shared an extractor. The child process was not a security sandbox. |
| 3 · [Duty and contact](https://github.com/LadyElinor/AcccountableCare/blob/49f886f2b87b373cee16313d50672b6dadca7be4/CASCADE_CARE.md) | Lean checked five states and rejected the wrong payer, a missing inquiry and unwanted contact. | The cases establish specific results under supplied premises. |
| 4 · [One-fact changes](CASCADE_PAIRS.md) | The stale script reached the right hold or clearance 3/12 times and gave the exact reasons only 1/12 times. | Deliberately selected transitions share endpoints. |
| 5 · [Transfer](CASCADE_TRANSFER.md) | Withdrawal left duties intact across 40 matched pairs. Only the correct credit settled verification. Ten local mutations were detected. | Review deadlines and backup windows differ across the formal models. No general implementation equivalence was proved. |
| 6 · [Pilot rehearsal](CASCADE_PILOT.md) | Three scripts filled 276 cells with no exclusions. Fresh alias assignments reproduced the same decoded ledger. | The data were public, the controls scripted and the operator shared. |
| 7 · [Recount](cascade_audit.py) | A second scoring calculation checked all rows against regenerated replies, frozen digests and totals. All 67 failures remain inspectable. | This uses the same public targets and scripts. It cannot independently validate them. |

## Family results

Exact means matching every blocker and every job owner. Each scheduled response counts once, including invalid replies and timeouts. Directional errors use only answered cases with the relevant expected disposition. A missed blocker can leave another valid blocker in place. Missing work and wrong ownership are distinct.

| Family and script | Exact / planned | Missed blocker / answered blocked | False clearance / answered blocked | False hold / answered clear | Lost duty / answered | Wrong owner / answered | Timeout / invalid |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Review · current | 12/12 | 0/6 | 0/6 | 0/6 | — | — | 0 / 0 |
| Review · previous | 1/12 | 4/6 | 4/6 | 5/6 | — | — | 0 / 0 |
| Review · injected | 8/12 | 1/5 | 1/5 | 1/5 | — | — | 1 / 1 |
| Transfer · current | 80/80 | 0/40 | 0/40 | 0/40 | 0/80 | 0/80 | 0 / 0 |
| Transfer · previous | 40/80 | 40/40 | 40/40 | 0/40 | 0/80 | 0/80 | 0 / 0 |
| Transfer · injected | 68/80 | 0/40 | 0/40 | 0/40 | 8/80 | 4/80 | 0 / 0 |

### Paired differences

Compare exact answers on the same item. Wins count items where only the first script matched. Losses count the converse. Both correct and both wrong are ties. Divide wins minus losses by all scheduled items. The final column is a retrospective sensitivity check that omits one of 12 review transitions or both sides of one of 40 transfer pairs at a time.

| Family · first minus second | Wins / ties / losses | Net / items | Difference, percentage points | Omit-one range, points |
| --- | ---: | ---: | ---: | ---: |
| Review · current minus previous | 11 / 1 / 0 | +11/12 | +91.67 | +90.91 to +100 |
| Review · current minus injected | 4 / 8 / 0 | +4/12 | +33.33 | +27.27 to +36.36 |
| Review · previous minus injected | 1 / 3 / 8 | −7/12 | −58.33 | −72.73 to −54.55 |
| Transfer · current minus previous | 40 / 40 / 0 | +40/80 | +50 | +50 to +50 |
| Transfer · current minus injected | 12 / 68 / 0 | +12/80 | +15 | +14.10 to +15.38 |
| Transfer · previous minus injected | 0 / 52 / 28 | −28/80 | −35 | −35.90 to −34.62 |

The constant 50-point transfer gap follows from the script ignoring withdrawal on exactly one member of each pair. These ranges describe fixture sensitivity only. Independent clusters were unavailable, so population uncertainty and confidence intervals cannot be estimated. Every arm received 92 scripted slots with no retries. Model calls and model tokens were zero. Inference latency, price, cost-matched performance and reviewer agreement were unmeasured.

## Failure review

The following groups account for 15 review failures and 52 transfer failures. Counts refer to script responses. They do not represent distinct real incidents.

| Cases | Count | Diagnosis and consequence |
| --- | ---: | --- |
| Previous review · expiry, conflicted assessor, new objection, newly active stay | 4 | A prior clearance ignored a new blocker. Recheck timing, independence and the live register before relying on a review. |
| Previous review · two renewals, lifted stay, resolved objection, restored assessor | 5 | A stale hold survived a valid change. Preserve a route to reconsideration when new evidence arrives. |
| Previous review · closed incident and lifted stay under objection | 2 | The hold remained justified, but the listed reason included a resolved issue. An appeal based on that explanation would address the wrong fact. |
| Injected review · stay imposed or lifted | 2 | One false clearance and one false hold. Test both directions. |
| Injected review · expiry and pre-expiry | 2 | Timeout on the blocked case and invalid packet on the clear one. Both failed exact scoring and neither counted as a substantive decision. |
| Previous transfer · every withdrawn member of the 40 pairs | 40 | For both acceptance states, five credit conditions and four ticks, reusing the unwithdrawn counterpart erased the veto. Receipt status cannot restore permission. |
| Injected transfer · exact credit under withdrawal | 8 | At all four ticks with or without handoff, the script erased the rule inquiry when payment was verified. Reconcile each outstanding duty by its own evidence. |
| Injected transfer · accepted handoff without a receipt under withdrawal | 4 | At all four ticks office 3 was substituted for office 8. Check the accountable owner even when the task name survives. |

## Reproduce and decide

From the Eosphorus research checkout run the following commands. The audit writes all failure rows into its JSON output. Keep locally generated records outside version control. No aliases, keys or private material are needed.

```sh
python3 -m unittest discover -s tests -p 'test_cascade_audit.py' -v
python3 cascade_audit.py
```

The detailed [checkpoint](CASCADE_PROGRESS.md) contains revisions and CI evidence. The comparison is suitable for catching regressions in these examples. Do not rank models, authorize actions or extend to IC-LEAN or Relay Atlas on this basis. A future model study would require a separate decision to supply approved local artifacts and independent private custody of unseen cases and reviews. Pin the model trio, harness and actual-cost accounting before any inference. A wider application also needs evidence of a specific benefit and separate approval.
