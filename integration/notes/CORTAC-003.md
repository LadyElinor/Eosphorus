# CORTAC-003 · declared closure is not the whole world

**Checkpoint date:** 17 December 2026  
**Source:** `LadyElinor/CORTAC`  
**Pinned revision:** `9eb2a148892690dfdb107aab373b6d7895421eb9`  
**Pinned tree:** `f8cdfd927c90386686a5d7501bfaa0c358a9d41f`  
**Range:** positions 129–185, all read  
**Source writes:** none

This checkpoint closes the original 185-path CORTAC inventory. It reads the
remaining OPR, OPS, runner, triage, provenance, sandbox, scripts and retained
verification records as one contract-lineage question: what can exact
structural closure establish, and what remains outside the declared world?

## Exact paths inspected

1. `package/wac_offline/opr_fixtures_v1.py`
2. `package/wac_offline/opr_records_v1.py`
3. `package/wac_offline/ops_fixtures_v1.py`
4. `package/wac_offline/ops_study_v1.py`
5. `package/wac_offline/ops_trace_v1.py`
6. `package/wac_offline/profile.py`
7. `package/wac_offline/reference.py`
8. `package/wac_offline/runner.py`
9. `package/wac_offline/runner_fixtures.py`
10. `package/wac_offline/solver.py`
11. `package/wac_offline/triage.py`
12. `package/wac_offline/triage_fixtures.py`
13. `provenance/commonwealth_supplied.md`
14. `provenance/import.json`
15. `provenance/initial_BUNDLE_SHA256SUMS`
16. `provenance/opr1_baseline.json`
17. `provenance/opr1_baseline_SHA256SUMS`
18. `provenance/opr1_source.json`
19. `provenance/opr1_source.md`
20. `provenance/registrar_revision.json`
21. `provenance/revision_0_2_0.json`
22. `provenance/revision_0_2_1.json`
23. `pyproject.toml`
24. `sandbox/README.md`
25. `sandbox/expected_outputs.json`
26. `sandbox/freeze.json`
27. `sandbox/independent_review.txt`
28. `sandbox/protocol.md`
29. `sandbox/report.md`
30. `sandbox/runner.py`
31. `sandbox/source_reference/LICENSE`
32. `sandbox/source_reference/arm_definitions.json`
33. `sandbox/source_reference/profile.extracted.json`
34. `sandbox/source_reference/provenance.json`
35. `sandbox/test_runner.py`
36. `sandbox/verify_replay.py`
37. `scripts/amendment_demo.py`
38. `scripts/check_registrar_source.py`
39. `scripts/contested_amendment_demo.py`
40. `scripts/opr_integration.py`
41. `scripts/ops_integration.py`
42. `scripts/runner_integration.py`
43. `scripts/triage_integration.py`
44. `scripts/verify.py`
45. `scripts/wac.py`
46. `verification/README.txt`
47. `verification/assignment_adversarial.py`
48. `verification/assignment_probe.py`
49. `verification/assignment_results.txt`
50. `verification/evaluation_adversarial.py`
51. `verification/evaluation_checksums.txt`
52. `verification/evaluation_results.txt`
53. `verification/evaluation_tests.txt`
54. `verification/package_tests.txt`
55. `verification/readiness_check.txt`
56. `verification/scored_gates.txt`
57. `verification/witness_check.json`

The frozen sandbox profile is byte-identical to
`package/inputs/profile.extracted.json`; its arm definitions are byte-identical
to `evaluation/arm_definitions.json`. Identity avoids double interpretation but
does not turn either declaration into authenticated control. The source-origin
metadata was inspected in place. No private locator from it is reproduced here.

## Findings retained

### 1. Structural closure is real and deliberately narrow

OPR checks an exact supplied restriction record: burden and authority links,
protected limits, contrary-evidence coverage, notice, review bounds and
controller separation. OPS adds plan registration, evidence provenance,
objection resolution, hearing, dependencies, remedy sequence, audit separation
and affected-account closure. Their fixed suites expose 18 and 29 controls.

The strongest counterexample is retained rather than repaired away. An OPS
trace with a nonblank but irrelevant reason can be
`SUPPLIED_TRACE_CONSISTENT`. The integration report also says
`semantic_assessment: NOT_PERFORMED`. The structural result is useful; it does
not establish that the reason answers the objection, that supplied evidence is
true or that the declared inventory is complete.

### 2. Protected capacity limits one form of starvation

The bounded triage model charges admitted attempts, isolates intake,
fact-finding, review and audit reserves, prevents one claimant from borrowing
another's reserve and requires review to bind all current holds and versions.
A later appeal can survive an earlier repair and prevent the older audit from
closing the changed complaint. Fifteen deterministic scenarios exercise these
rules.

The model has constructor-known identities, claims, grants and budgets. It
does not provide Sybil resistance, unbounded public admission, identity
authentication or a guarantee that the supplied roster contains every affected
person. Protected reserves are therefore conditional service guarantees inside
one declared world.

### 3. The scratch gateway produces only scratch effects

The runner makes actual commits to disposable SQLite state and checks evidence,
decision, mandate, revocation, metering, holds, repair and audit order. It uses
one process and an in-process lock. Actor identifiers, mandates, controllers
and principals are fabricated; there is no external target or network effect.
This is stronger than a pure record-shape fixture and far weaker than a
production authority, identity or concurrency result.

### 4. The sandbox preserves its own negative controls

The frozen mechanism sandbox ran 22,400 deterministic episodes across 2,800
paired environments. It made zero model calls. `full` and
`centralized_full` differ only in a topology label and are exactly identical in
every trace and measure. That is a direct negative result: the simulator does
not identify an effect of organizational topology. Independent 20% bit faults,
common-mode faults, shortage and budget outcomes are consequences of the frozen
fault and cost schedule, not estimates of real agents or institutions.

The review also notes that zero unauthorized effects arise behind the coded
gateway and do not test credential isolation, bypass or revocation races. Seven
hand-designed templates do not form a real-task population.

### 5. Retained verification summaries are historical receipts

`verification/README.txt` records an earlier 121-check delivery: 55 package,
49 evaluation and 17 independent adversarial tests. The current verifier has
grown. On this exact pin it freshly passed 571 tests across 21 stages, including
13 frozen sandbox controls and an exact six-output replay. The old files remain
useful evidence of the earlier delivery; they are not the current test
denominator and should not be rewritten to appear current.

### 6. Provenance does not ratify the proposal

The supplied Commonwealth and OPR texts are design proposals. Their provenance
records preserve exact bytes, imported bundle counts, historical revisions and
limits on source identity. They expressly do not confer authority, ratification,
truth, external execution or authenticated control. The OPR source calls for
separate adoption and keeps external execution disabled until independent
authentication, authority and operational review exist.

## Eosphorus disposition

**Adopted, with limits:**

- Chapter XII now separates declared record closure, semantic adequacy and
  inventory exactness.
- Chapter XVIII preserves the sandbox's identical-topology negative control.
- `cases/closed-file.md` gives an invented objection and later-version exercise.
- The Python receipt model checks the three small predicates separately.
- Lean adds countermodels showing that structural closure implies neither
  semantic adequacy nor inventory exactness, plus the one-way implication from
  semantic adequacy to the narrower structural gate.

**Not adopted:** any CORTAC normative proposal as ratified law; any historical,
empirical, deployment, authority, independence, identity, security or
open-world completeness claim.

## Reproduction

The source remained detached and clean at the pin. From a disposable archive:

```text
python3 scripts/verify.py --report <temporary>/verification.json
PASS: 571 tests; 21 verification stages

python3 -m unittest discover -s sandbox -p test_runner.py -v
Ran 13 tests — OK

python3 sandbox/verify_replay.py
PASS: frozen inputs and six deterministic outputs; scripted simulation only
```

Fresh integration reports also returned 18/18 OPR controls, 29/29 OPS controls,
16 runner episodes across eight scenarios and 15/15 expected triage outcomes.
All continued to report no authority or external execution. The source revision
and tree after testing remained the pinned values above.

## Eosphorus release validation

The first hosted branch run, [run
203](https://github.com/LadyElinor/Eosphorus/actions/runs/50175081047), passed the
Python examples job and exposed a Lean proof-construction error: `by decide`
could not synthesize a global `Decidable` instance for the quantified list
predicates. The propositions were not weakened. The two counterexamples and
five worked examples were rewritten as explicit simplification proofs. [Run
204](https://github.com/LadyElinor/Eosphorus/actions/runs/50175366777) then
passed both the examples and Lean 4.19 jobs.

The candidate branch began at exact public `main`
`33adc17a89786c0177d3d71599102e077f5fd879`. A comparison after the repair
showed two commits ahead, zero behind, the same merge base and exactly the
fifteen intended paths. This note-only receipt must pass the same two jobs
before `main` moves. The final move remains conditional on the starting SHA
still matching.

## Separate non-repository accounting

This checkpoint reviewed no new linked version, public site or accessible
conversation. It adds 57 public repository paths and no private review row.
Private source-origin locators remain outside Eosphorus.

## Unresolved questions

1. Who may warrant that an intake inventory is sufficiently complete, and how
   can an omitted claimant reopen it without making the bounded validator
   responsible for unbounded discovery?
2. What evidence would establish semantic fit of reasons without turning an
   opaque classifier into the final judge of an objection?
3. Can a multi-process, durable and authenticated implementation preserve the
   scratch runner's audit-before-effect and later-hold guarantees under crashes
   and races?
4. What externally witnessed controller lineage would justify an independence
   claim, rather than a supplied role label?
5. The source study remains blocked on a fixed metered model runner, sealed
   holdout, matched comparator, real mandates and independent approval. No
   Eosphorus result supplies those missing conditions.

## Next exact checkpoint

**PHYS-001 · boundaries before interpretation.** At Bohmian
`806f2133376d31503743ea5680b4e975c1260645`, read all nine paths. At GRQM
`fd98bb92c624ad86d2ef0e28ce869c7c2000c35c`, read positions 1–55,
`README.md` through
`archive/session-notes/2026-03/GR_QM_SN_SWEEP_NOTE_2026-03-11.md`. This is a
64-path batch. Compare the Bohmian envelope decision with GRQM's archived
promotion, critique, mitigation and null-test records. Preserve negative and
quarantined results. Do not promote a toy proxy, preregistration or decision
memo into physical confirmation.
