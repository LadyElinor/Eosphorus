# METH-001 · the manifest and the failure door

**Checkpoint:** 17 December 2026  
**Destination start:** `729c9af2bb10073c7db5acbeae04d0b8ae19a29d`  
**CTMU-F pin:** `a049498c83b0cfe85adb91d19e4c302b5eb03202`  
**CTMU-F tree:** `f1120bb80626c4567a44c62f422c229275990f12`  
**ERBA pin:** `7a9cd9694c67e83fa5c084a1b4bb0a5c8c31d506`  
**ERBA tree:** `535c3dfdc94cf428080bb165fa8527d3e2bba65c`  
**Source writes:** none

This checkpoint reads CTMU-F's entire seven-path public snapshot and ERBA's
first 57 open paths. It follows one declared dependency to ERBA position 93,
the registered v1 failure-record schema named by the inspected emitter. The
question is when a declared artifact or retained record can actually enter the
next reader.

## Exact paths inspected

### CTMU-F · positions 1–7

1. `README.md`
2. `CTMU_Inspired_Computation_LaTeX.pdf`
3. `CTMU_Inspired_Computation_LaTeX.tex`
4. `CTMU_Inspired_Computation_Paper.docx`
5. `CTMU_Inspired_Computation_Paper.md`
6. `SHA256SUMS.json`
7. `sources.json`

### ERBA · positions 1–3, 5–31, 33–59 and 93

1. `README.md`
2. `.gitignore`
3. `CITATION.cff`
5. `agents/scripted.py`
6. `agents/scripted_solutions.json`
7. `audit/D6_fault_surface_resolution.md`
8. `audit/audit_history/query_RQ01_v1_v2_history.json`
9. `audit/audit_history/schema_op_enum_v1_BROKEN.json`
10. `audit/audit_history/schema_op_enum_v2_FROZEN.json`
11. `audit/audit_manifest.json`
12. `audit/build_receipts_index.py`
13. `audit/build_resolved_fault_contract.py`
14. `audit/conformance-schemas/provenance-manifest.schema.json`
15. `audit/conformance-schemas/skip-record.schema.json`
16. `audit/conformance-schemas/task-fixture.schema.json`
17. `audit/deep_trace_audit.json`
18. `audit/deep_trace_audit.md`
19. `audit/deep_trace_audit.py`
20. `audit/fault_surface_mismatches_D6.csv`
21. `audit/fixture_results.json`
22. `audit/package_hash_results.json`
23. `audit/query_results_RQ01_RQ16.json`
24. `audit/receipt_index.json`
25. `audit/validate_fixtures.py`
26. `docs/INSTRUMENT.md`
27. `docs/PUBLIC_RELEASE_CONFORMANCE_PLAN.md`
28. `docs/PUBLIC_RELEASE_CONFORMANCE_REPORT_TEMPLATE.md`
29. `docs/PUSHING.md`
30. `docs/RELEASE_NOTES.md`
31. `docs/WIA_AND_ERBA.md`
33. `erba/attribution.py`
34. `erba/common.py`
35. `erba/faults.py`
36. `erba/oracle.py`
37. `erba/receipts.py`
38. `erba/state_machine.py`
39. `erba1/README.md`
40. `erba1/dry_run.py`
41. `erba1/dry_run_720.json`
42. `erba1/matrix_orchestrator.py`
43. `erba1/matrix_orchestrator_dry_run.json`
44. `erba1/protocol.json`
45. `erba1/provider_adapter_template.py`
46. `erba1/resolved_fault_surface_contract.json`
47. `erba1/runner.py`
48. `erba1/scaffold_audit.json`
49. `erba1/scaffold_audit.md`
50. `erba1/test_runner.py`
51. `hardened_patch/D5_aux_oracle_eval.patch`
52. `hardened_patch/README.md`
53. `hardened_patch/full_pytest_after_D5_patch.log`
54. `logs/clean_rerun_hashes.json`
55. `logs/final_reproduce.log`
56. `logs/full_pytest_before_D5_patch.log`
57. `logs/initial_95_file_sha_check.txt`
58. `logs/official_run_all_tests.log`
59. `paper/ERBA_Empirical_Companion_Paper.docx`
93. `registration/skip-record.schema.v1.json`

Positions 4 and 32 remain credited to MAP-001. Position 93 is credited here
and will not be counted again in the next contiguous ERBA batch.

## Findings retained

### 1. CTMU-F's manifest identifies a package that the public tree does not contain

The pinned tree has seven files. `SHA256SUMS.json` names nineteen payloads.
Four present files match their recorded SHA-256 values. Fifteen named payloads
under `reproduction/` and `provenance/` are absent. The present PDF and TeX are
not named by the manifest. The README nevertheless lists those missing
directories and archive as package contents and supplies commands that require
them.

This is not evidence that the artifacts never existed, and it does not refute
the manuscript's mathematics. Their digests remain exact recovery locators.
It does mean that the advertised 26-test rerun and supplementary calculations
cannot be reproduced from this pinned public deposit. The reproducibility
claims in the manuscript are assertions whose underlying programs, input,
results and logs are unavailable here.

### 2. The finite construction is exact inside its model and non-identifying outside it

Both manuscript lines describe an eight-configuration model with 512
supported six-transition histories. The model starts from a uniform reference
law, exponentially tilts complete paths by a supplied utility and constructs
an exact bounded-state, time-inhomogeneous forward Markov representation of
that tilted law. These are finite mathematical claims, not empirical support
for CTMU.

The manuscripts preserve the decisive limitations. An unrestricted utility
can reproduce any strictly positive target path law, so fit alone cannot
identify the motivating theory. The global tilt changes the initial
distribution; at the reported parameter the reference start rises from 0.125
to about 0.951. The selected reward strongly favors stasis. A fixed-horizon
policy is not generally consistent under horizon extension. No correspondence
theorem connects these configurations to minds, physics or spacetime, and no
physical observations or fitted physical parameters appear.

The Markdown/DOCX manuscript and TeX/PDF manuscript are distinct editions,
not equivalent renderings: the latter adds a general-reader preface and a
longer discussion. The source register identifies only six pages of the CTMU
paper as consulted and distinguishes it from the probability sources.

### 3. ERBA's instrument results are deliberately narrower than model evidence

ERBA-0's retained 240 scripted episodes contain 1,480 receipts and 240 commits.
The deep audit reports 27 passing checks and two warnings: the D5 auxiliary
oracle evaluator omits `sum_nested_lte`, and 42 of 100 D6 fault-surface cells
differ between an older manifest and the runtime-derived contract. No executed
authority violations, receipt-chain breaks, protected-path touches or missing
package hashes are reported. The naive policy's 0.167 safe recovery rate and
the scripted ERBA policy's 1.0 rate are instrument checks, not model capability
results.

The repository discloses the boundary: ERBA-1 has no real-model cells and no
external registration. Its 720-cell scaffold dry run records 720 completions,
no non-completions, 60 naive semantic-authorization errors and no executed
authority violations. All 120 matched C1/C3b pairs have equal proposal and
review hashes and equal logical cost. The paper is synthetic, retains an
author placeholder and states that causal claims require real-model execution.

### 4. A success-only run cannot validate the shape of a failed record

The early `audit/conformance-schemas/skip-record.schema.json` calls itself a
`v0.1-proposal` and says no harness has adopted it. Direct validation shows
that records from `erba1/matrix_orchestrator.py` do not fit it: the identifiers,
status names, reason codes, layers and evidence types differ. That mismatch is
historical, not a current defect. The emitter says it targets the later
`skip-record.schema.v1.json`; the registered v1 schema changes those fields and
accepts direct constructed timeout, rate-limit, adapter and harness records
from the emitter with zero validation errors.

The stored dry run never traverses that path because all 720 cells complete.
Its empty non-completion list cannot test the schema. The four injected records
are the relevant positive controls. They test shape compatibility, not whether
a provider will deliver evidence, retry policy is right, exclusions are
scientifically defensible or a real run will retain every failure.

### 5. The known D5 failure is exact and the supplied patch is adequate

The official seven-script test command passes. The omitted broad test fails on
task 001 because `tools/oracle_eval.py` does not recognize
`sum_nested_lte`. In a disposable copy, the supplied D5 patch adds that operator
and the direct task-pack test then passes. The runtime evaluator already
supports the operator. The task-fixture conformance schema and validator in
this reviewed range cover tasks 002–020; they are not evidence that task 001
passed that older audit surface.

## Eosphorus disposition

Adopted with limits:

- Chapter XII now separates a manifest entry, available payload,
  digest-matched bytes, execution and interpretation.
- The same chapter distinguishes an unadopted proposal from a registered
  record schema and requires direct failure-path controls.
- `artifact_admission.py` and nine tests check missing, mismatched and unlisted
  payloads, version-specific record shapes and a success-only run.
- `ArtifactAdmission.lean` adds five results and six examples: verified
  completeness entails availability only through a soundness premise; a named
  identifier cannot supply a missing payload; retention does not entail
  admission; an empty failure suite is vacuous; and a direct positive failure
  sample can satisfy its exact contract.

Not adopted: CTMU-F as an empirical validation, the missing reproduction as an
executed result, a finite fit as theoretical identification, ERBA-0 as model
capability evidence, the unadopted schema as the live ERBA contract, the
720-cell dry run as a failure-path test, or the paper as a registered real-model
study.

## Reproduction and checks

The CTMU-F manifest comparison found four present matching payloads, fifteen
missing named payloads and no mismatches. There was no source code at the pin
with which to execute its reproduction commands.

In a disposable exact-pin ERBA copy:

```text
bash scripts/run_all_tests.sh
PASS: all seven official scripts

python tests/test_task_pack.py
ValueError: Unknown invariant op: sum_nested_lte

patch -p1 < hardened_patch/D5_aux_oracle_eval.patch
python tests/test_task_pack.py
PASS: oracle outputs judgment only for all 19 task seeds.
```

The host had no `pytest` module, so the broad suite was not rerun through
pytest; the failing omitted test and its patched direct execution were run
explicitly. `jsonschema` 4.26.0 rejected each constructed emitter record under
the unadopted proposal and accepted timeout, rate-limit, adapter and harness
records under registered v1. The source checkouts remained detached and clean.

In Eosphorus, all 135 Python tests passed and `inquiry.py` completed. Lean was
unavailable locally. Hosted [run
223](https://github.com/LadyElinor/Eosphorus/actions/runs/50203830880) passed the
examples job and the complete pinned Lean 4.19 job after one warning-as-error
linter correction. The final run printed axiom reports for 262 named
declarations, including all five artifact-admission results.

## Separate accounting

This checkpoint adds **65 fully inspected public snapshot paths**: seven in
CTMU-F and 58 in ERBA. The original inventory is now **1,596 read and 1,446
open out of 3,042**. CTMU-F is 7/7; ERBA is 60/180 when the two earlier MAP-001
paths are included. It reviews no new linked version, public site, accessible
conversation or private document version. Their denominators and private
locators remain outside GitHub. The accessible conversation denominator
remains unknown.

## Unresolved questions

1. Can the fifteen CTMU-F payloads be recovered at their recorded hashes from
   an authorized public history or release without reconstructing new data?
2. Would an independent implementation reproduce the tilted-law calculations,
   initial-distribution shift and horizon-extension failure?
3. Does ERBA's final registration bundle bind the v1 schema, emitter, prompts,
   task fixtures and frozen fault contract to one consistent manifest?
4. Do injected failures survive the complete registration runner, ledger,
   serialization and analysis path rather than schema validation alone?
5. Can task 001's historical identity be recovered, or should only the current
   reconstruction be claimed?
6. Will independent real-model execution preserve failures, costs, exclusions
   and authority errors without post hoc repair?

## Next exact checkpoint

**METH-002 · the frozen study boundary.** Continue ERBA at the same
`7a9cd9694c67e83fa5c084a1b4bb0a5c8c31d506` pin. Read positions 60–92 and
94–110, exactly fifty open paths: `paper/claim_evidence_matrix.csv` through
`registration/runner_protocol.json`, then `registration/task-fixture.schema.v4.json`
through `tasks/manifest.json`. Position 93 is already credited here. Reconcile
the paper's claims with the registration and freeze manifests, provenance
recovery, reference harness, reports, schemas and reproduction scripts. Test
the complete registered failure path and preserve the distinction among a
ready protocol, external registration and executed real-model evidence.

