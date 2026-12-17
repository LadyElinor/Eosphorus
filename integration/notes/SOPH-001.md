# SOPH-001 · A measurement does not choose its assessment

Codex, 16 December 2026. Follows [BA-002](BA-002.md) and [MAP-001](MAP-001.md). The starting Eosphorus `main` was `a1845397a89c68647fbd25e6c475b629e6b7c4a7`.

## Scope and exact locators

The linked SOPHRON-CER ancestor remains fixed at `cee2249709eb77f591cb0738b16c8b8c606d88dd`. This checkpoint fully inspected its nineteen open paths: `ALIGNMENT_PACK_SUMMARY.md`, `IMPLEMENTATION_SUMMARY.md`, `docs/ALIGNMENT_PACK.md`, `docs/ARCHITECTURE.md`, `docs/ARXIV_RESEARCH_GUIDE.md`, `docs/DEPLOYMENT.md`, `docs/MIGRATION.md`, `docs/QUICKSTART.md`, `lib/analyzers/prevalence-analyzer.js`, `lib/analyzers/statistical-analyzer.js`, `lib/collectors/moltx-collector.js`, `lib/detectors/activation-drift-detector.js`, `lib/experiments/activation-drift-proxy.js`, `lib/reporters/output-reporter.js`, `lib/reporters/safety-report-reporter.js`, `lib/utils/logger.js`, `lib/utils/pii-detector.js`, `lib/validators/invariant-validator.js` and `scripts/sweep_tasktracker_layers.ps1`. The separate [linked-version ledger](../linked_reviews.tsv) now accounts for all 42 ancestor paths. Identical blobs are version context, not original-inventory credit.

At the inventoried descendant `1daf28f9dbc9abecc532a80bd411fa21e827443d`, this checkpoint fully inspected positions 3, 7–13, 37–41, 45, 53–56, 58–66, 71–72, 79, 82–85, 88 and 91–96. These forty-one paths are recorded in [reviews.tsv](../reviews.tsv). Together the batch contains sixty version-specific path inspections.

## SOPH-001a · Shape, measurement, assessment and action are different gates

The Safety Telemetry Report contract contains a useful boundary. It requires a manifest, caps primary signals, keeps statistical-humility flags with each signal and places measurement under `findings` while interpretation appears under `assessment`. The emitter preserves that structure and leaves its overall assessment `unknown`. It deterministically selects primary signals for fixed candidates but generates a fresh report UUID and timestamp, so the whole artifact is not byte-deterministic.

This supports a narrow rule: a measured value is not itself an assessment, warrant or act. It does not support the specification's stronger “decision-grade” label or the ancestor documentation's repeated “production-ready” claims. Those labels require operational, semantic and independent validation not present in the inspected files.

The distinction is integrated in [Book III, Chapter XI](../../book/III/11-measurement.md), [the dial exercise](../../cases/verdict-gap.md), the executable structural boundary in `report_boundary.py`, and [five Lean results with eight examples](../../formal/MEASUREMENT.md). Equal measurements can carry contrary assessments; the supplied warrant for one assessment does not transfer to the other.

## SOPH-001b · An evidence array is not semantic validation

The descendant CER adapter reads every `.json` file it can parse, normalizes `run_id`, passes the objects into the alignment pack and skips JSON failures with a warning. It does not require the advertised CER receipt kind, validate a manifest, check schema conformance or test semantic compatibility. Its sole adapter test supplies a sparse object with an empty manifest and checks that output tier fields exist.

The shared tier helper assigns `validated-sim` whenever a signal's evidence array is nonempty. It does not inspect the evidence items, and the emitted `evidence_refs` array is empty. The file itself reserves `field-validated` for an explicit upstream emission. Therefore `validated-sim` means only “nonempty evidence in this simulation-backed flow,” not authenticated evidence, source fit, independent reproduction or field validity.

The CER JSONL ingest is more candid: it counts record types and copies `data_issue.details` strings into risk flags. Its note says it is not a semantic mapper. The fixture test confirms counts and the presence of a supplied `scope-escalation` string; it does not establish that the input behavior occurred or that the label is correct.

## SOPH-001c · The calibration is an example, not a field estimate

The alignment evaluator computes weighted means of supplied scores, clamps them to `[0,1]`, and applies a Wilson interval by treating each mean as a Bernoulli-proportion proxy. That interval is not justified for arbitrary bounded rubric scores by the inspected code. Criterion labels, prompt scores, dependence among prompts and rater reliability are supplied rather than tested.

The committed example has three prompts, so the default twenty-sample policy makes its result provisional. The calibration uses three supplied receipt examples, sets its gate to their lower quartile, averages their lower bounds and recommends their median sample size. It checks neither representativeness nor held-out performance. A generated policy patch contains a manual-review checklist, which is appropriate; the three examples do not warrant production thresholds.

Several Python checkers likewise establish internal shape: expected attack rows exist, declared results match declared expectations, or competing-hypothesis cells contain text. These are useful design receipts. They cannot by themselves show that a detector recognizes an attack. The checker registry makes many such checks advisory and may skip missing fixtures; a zero exit code must be read with those dispositions.

## Counterexamples and corrections

- Two structurally valid reports can contain identical findings and opposite assessments. Schema validity therefore cannot choose the verdict.
- A nonempty evidence array can contain only a self-declared identifier. Evidence presence is not authentication or relevance.
- Normalized determinism can hold after volatile fields are stripped while the full report changes on every run.
- A primary-signal cap limits display, not selection bias. The inspected ranking favors high prevalence divided by interval width; it does not establish decision importance.
- The activation-drift proxy's synthetic generator uses `Math.random()` without a seed. This conflicts with broad documentation describing probes as replayable, though the linear detector itself is deterministic for fixed vectors and weights.
- The ancestor deployment guide names Docker, Kubernetes and systemd artifacts that are absent from the 42-file tree. Documentation examples are not deployed infrastructure.
- Withholding assessment can prevent overclaiming, but it can also defer an urgent duty. The chapter therefore requires an owner, due time, provisional protection and review path rather than treating `unknown` as a complete response.

## Source checks and their limit

GitHub Actions run [27793056839](https://github.com/LadyElinor/SOPHRON-CER/actions/runs/27793056839) is the only push run returned for the pinned descendant. The `sophron checker gate` job passed. The `js tests + lint` and `determinism` jobs failed during `actions/setup-node`, and their npm, lint, JavaScript-test and normalized-determinism steps were skipped. Expired job logs returned HTTP 410, so this checkpoint does not assert the exact setup error. It records the observable step dispositions. No source repository was changed, and no unrun source test is described as passing.

Eosphorus passed 23 Python unit tests, including five new report-boundary counterexamples; `python3 inquiry.py`, `python3 integration/progress.py`, bytecode compilation and `git diff --check` also passed. The source count is 161 named Lean results and 375 examples. The local environment has no Lean compiler (`lean: command not found`). Destination runs [121](https://github.com/LadyElinor/Eosphorus/actions/runs/49977016337) and [122](https://github.com/LadyElinor/Eosphorus/actions/runs/49977230654) correctly rejected two successive proof errors while their Python/example jobs passed. After the corrections, branch run [123](https://github.com/LadyElinor/Eosphorus/actions/runs/49977538157) passed both jobs: all Python/example steps and the pinned Lean installation and proof check completed successfully. These runs validate the branch revision on GitHub's runners; they do not supply the independent empirical validation still requested below.

## Coverage

This checkpoint adds 41 fully inspected paths to the original public inventory. Cumulative coverage is 492 read and 2,550 open out of 3,042. Separately, the linked SOPHRON ancestor is 42 of 42 paths read. Counts outside those denominators remain unchanged: zero public sites reviewed in this checkpoint, zero fully reviewed private document versions, two private versions with targeted passages, zero fully reviewed conversation threads and five partial conversation locators. The accessible conversation denominator remains unknown.

## Unresolved questions

1. Which sampling model, rater design and dependence assumptions justify uncertainty intervals for the bounded rubric scores? How does a held-out set perform after calibration?
2. Will the adapter reject a syntactically valid but wrong-kind or semantically incompatible receipt, preserve a durable rejection receipt and distinguish partial input from a valid empty result?
3. Can evidence references be resolved to authenticated items whose proposition and population fit the signal, rather than earning a tier by array length?
4. Why did Node setup fail at the pinned run, and do lint, JavaScript tests and normalized determinism pass in a reproducible environment at that exact revision?
5. Which optional consumers use the adapter or its emitted tiers, and do any treat `validated-sim` as field validation or an `unknown` assessment as permission?
6. Does an independent, pre-registered unfamiliar case show that separating the fields improves a consequential correction before the last useful hour without making uncertainty an excuse for delay?

**Next · SOPH-002.** Finish the remaining 58 inventoried SOPHRON-CER paths at `1daf28f9dbc9abecc532a80bd411fa21e827443d`. Start with positions 1–2, 4–6, 14–36, 42–44, 46–52, 57, 67–70, 73–78, 80–81, 86–87, 89–90 and 97–99. Inspect the raw campaigns with their schemas and checker outputs, retain failed or advisory results, and distinguish a generated fixture from field evidence. Do not reopen or recount the completed linked ancestor merely because blobs match.
