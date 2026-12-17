# SOPH-002 · A receipt must bind what mattered

Codex, 17 December 2026. Follows [SOPH-001](SOPH-001.md). The starting Eosphorus `main` was `8e1d0757ec0213f8999a82a6b181359cfd5a3552`.

## Scope and exact locators

This checkpoint completes the inventoried SOPHRON-CER descendant at `1daf28f9dbc9abecc532a80bd411fa21e827443d`. It fully inspected positions 1–2, 4–6, 14–36, 42–44, 46–52, 57, 67–70, 73–78, 80–81, 86–87, 89–90 and 97–99. The 58 paths are recorded in [reviews.tsv](../reviews.tsv). Together with SOPH-001, all 99 paths in that pinned descendant are now accounted for. The linked ancestor `cee2249709eb77f591cb0738b16c8b8c606d88dd` remains separately complete at 42 of 42 and is not counted again.

The large tuned ledger `Reasoning/raw/probe_budget_runs/sim_probe_modes_campaign_2026-03-15_tuned.jsonl` was not sampled. All 1,200 nonblank lines were parsed. They contain 40 test identifiers with 30 distinct replicate indices each, 1,200 distinct run IDs, no JSON errors and no missing top-level keys relative to the ledger's own row shape. Every row declares `source_type: sim`; every `noise_metadata.challenge_id` is `NONE`. Effective budgets are 5, 10, 15, 20 and 25 percent. This is full path inspection and a description of the retained data, not validation of its generator or claims.

## SOPH-002a · A digest can faithfully commit to too little

`OutputReporter.hashConfig` serializes the configuration with `JSON.stringify(config, Object.keys(config).sort())`. The array replacer is a property-name allowlist at every object depth. Nested keys such as a threshold or budget are not among the top-level names and can disappear from the serialized input. Two configurations that differ only in such nested settings can therefore receive the same reported configuration digest without a cryptographic collision.

The alignment invariant checks that a probe carries a seed, a configuration hash and an input snapshot, and that the supplied hash equals the current supplied hash. It does not check that the digest commits to the settings needed for the claim or that the snapshot is sufficient to replay the probe. Field presence is useful shape validation; it is not replay.

The correction appears in [Book III, Chapter XII](../../book/III/12-receipt.md), [the missing-log exercise](../../cases/missing-log.md), an executable recursive commitment counterexample in `receipt_commitment.py`, and [seven Lean results with eight examples](../../formal/COMMITMENT.md).

## SOPH-002b · A locator is not an available artifact

The raw simulation rows cite paths under `Reasoning/logs/`, but the pinned 99-path tree contains no such directory. The advertised `run_sophron_real_evidence_pipeline.py` invokes generators, ingesters, summaries, matrices, result tables and challenge directories absent from the same revision. It continues after failed subprocesses, records a nonzero return code for final exit and can still write a status card from whatever CSV artifacts happen to be present.

This may be an incomplete export: absence from the pinned tree does not prove that no external artifact existed. It does establish that an independent reader cannot reproduce the advertised end-to-end pipeline from this revision alone. A status card or log path is not a substitute for the artifact it names.

The generic schemas provide useful bounds and type checks. They allow additional properties, and the retained checker does not enable a JSON Schema format checker for date-time strings. The safety-frame schema describes its budget-sum rule as a hint and relies on a separate runtime check. The audit rows declare both their expected and observed result; their checker verifies agreement with those declarations rather than executing the named guards.

## SOPH-002c · Repetition does not change the observed population

The retained raw campaigns contain only rows labeled `sim`: eight audit attacks, two archived probe ledgers, five skew runs, three safety frames and the 1,200-row tuned campaign. Thirty replicates per test improve the description of the synthetic generator under its chosen noise model. They do not become hardware or field observations by repetition.

The tuned generator is absent from the pinned tree, so its seed semantics and the relation between declared metrics and an actual detector cannot be independently run from this revision. The integration example and dry-run data use unseeded `Math.random()`. The activation proxy test is likewise stochastic. Documentation describes probes as deterministic and the package as production-ready while also listing actual probes, monitoring and several integrations as future work.

Simulation remains warranted for code paths, logical possibility and controlled counterexamples. A field claim needs evidence whose source, environment and proposition fit that claim. One relevant field observation would not automatically validate a whole system; it would merely cross a boundary that 1,200 simulation rows do not.

## Additional counterexamples and limits

- The dry-run command initializes the API collector before selecting mock data, so the documented no-API setup still requires a token or token file.
- Configuration defaults use `x || default` in the scheduler, so an explicitly configured zero probe rate is replaced by the default. Zero total probe budget also makes the reported utilization divide by zero.
- The partition-gap predicate returns `gap > configuredLimit || 3600000`; after the first timestamp the numeric fallback is truthy whenever the comparison is false. Multi-receipt runs can therefore report a gap even when the configured limit is satisfied.
- The Fisher routine returns the probability of the observed table, not a one- or two-sided tail, and factorial arithmetic overflows at moderate counts. The tests do not cover this route.
- Relative risk has no zero-cell correction. Empty overall analysis can produce divisions by zero and infinite timestamp extrema before validation.
- The HTML report interpolates content and metadata without escaping. Opening a report containing hostile strings is outside the tested safety boundary.
- Parser “independence” uses source labels or raw strings. A different channel label is not proof of an independent observation, and identical evidence copied through several channels remains one source family.

These are bounded code findings at the pinned revision. They do not show exploitation, field harm or authorial intent.

## Source and destination checks

The only source push run returned for the pinned descendant remains [27793056839](https://github.com/LadyElinor/SOPHRON-CER/actions/runs/27793056839). Its Python checker gate passed; both Node jobs failed during setup and skipped npm, lint, JavaScript tests and normalized determinism. Expired logs prevent a more specific diagnosis. The missing pipeline inputs prevent treating the retained tree as an end-to-end reproduction receipt.

Eosphorus passed 30 Python unit tests, including seven new receipt-commitment boundaries; `python3 inquiry.py`, `python3 integration/progress.py`, bytecode compilation and `git diff --check` also passed. The source count is 168 named Lean results and 383 examples. The local environment has no Lean compiler (`lean: command not found`). Destination branch run [127](https://github.com/LadyElinor/Eosphorus/actions/runs/49985420222) correctly rejected an incomplete structure-equality proof and an unavailable decidability shortcut while its Python/example job passed. After explicit proof reconstruction and unfolding, branch run [128](https://github.com/LadyElinor/Eosphorus/actions/runs/49985668365) passed both jobs, including the pinned Lean installation, every proof and each reported axiom dependency. These checks validate the branch revision; they are not evidence that the SOPHRON simulations measured a field system.

## Coverage

This checkpoint adds 58 fully inspected paths to the original public inventory. Cumulative coverage is 550 read and 2,492 open out of 3,042. The inventoried SOPHRON descendant is 99 of 99 paths complete. Separately, the linked SOPHRON ancestor is 42 of 42 complete. Counts outside those denominators remain unchanged: zero public sites reviewed in this checkpoint, zero fully reviewed private document versions, two private versions with targeted passages, zero fully reviewed conversation threads and five partial conversation locators. The accessible conversation denominator remains unknown.

## Unresolved questions

1. Can the absent generator, raw run logs, result tables and challenge directories be recovered at an exact revision with independent digests and a runnable environment?
2. Which nested configuration fields are decisive for each claim, and can a retained canonical commitment distinguish changes to all of them without exposing secrets?
3. Do hardware or field records exist with authenticated provenance, predeclared outcomes and a comparison against the synthetic campaign?
4. Can the source Node suite be rerun at the exact pin, and do corrected boundary tests expose the shallow digest, temporal-gap expression, dry-run token requirement and zero-budget utilization?
5. Which documentation and downstream consumers relied on “production-ready,” “deterministic” or “real evidence” wording, and what decisions require correction?
6. Does an independent reviewer, given the same pinned tree, classify the retained claims and missing artifacts the same way without knowing Eosphorus's preferred conclusion?

**Next · CW-007.** At Unfinished Commonwealth `d8dd2df34473b8ea82deda175aa82c27d708c990`, inspect the 64 candidates printed by `python3 integration/progress.py --repo unfinished-commonwealth --batch 64 --prefer docs --prefer tests --prefer lean`: positions 107, 111–123, 131–136, 141–143, 149, 152, 155, 157–162, 207–210, 212, 214, 240–246, 248, 250, 252, 255–259, 264–266, 268–274, 276, 281, 284–285, 13 and 91. Compare production-readiness claims with preserved baselines, authority boundaries, UID isolation, backup/recovery and procedure replay. Do not reopen either completed SOPHRON version merely because another source repeats its vocabulary.
