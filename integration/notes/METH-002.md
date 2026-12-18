# METH-002 · the frozen study boundary

**Checkpoint:** 17 December 2026  
**Destination start:** `4395236f0f5aa00ebf73cefc611a240dc950298d`  
**ERBA pin:** `7a9cd9694c67e83fa5c084a1b4bb0a5c8c31d506`  
**ERBA tree:** `535c3dfdc94cf428080bb165fa8527d3e2bba65c`  
**Source writes:** none

This checkpoint reads the next fifty open ERBA paths. It reconciles the paper,
provenance ledger, independent reference implementation, frozen registration
bundle, reports, schemas and reproduction entry points. It tests the registered
failure emitter through the full 720-cell matrix and keeps preparation,
external registration, execution and analysis separate.

## Exact paths inspected

### ERBA · positions 60–92 and 94–110

60. `paper/claim_evidence_matrix.csv`
61. `paper/manuscript_update_notes.md`
62. `paper/specs/ERBA_Authority_Class_Specification.md`
63. `paper/specs/ERBA_Partial_Conformance_Audit_Artifact_Receipt_Layers.md`
64. `paper/specs/ERBA_Portability_Provenance_ReceiptsIndex_Spec.md`
65. `provenance/recovery_ledger.json`
66. `provenance/recovery_ledger.md`
67. `provenance/task001_historical_recovery_attempt.md`
68. `provenance/task001_reconstruction_consistency.json`
69. `reference_harness/README.md`
70. `reference_harness/compare_reference.py`
71. `reference_harness/reference_comparison.json`
72. `reference_harness/reference_erba0.py`
73. `reference_harness/reference_results.json`
74. `registration/ERBA-1_REGISTRATION_READY.md`
75. `registration/ERBA-1_registration.json`
76. `registration/FREEZE_MANIFEST.json`
77. `registration/MODEL_RUN_MANIFEST_TEMPLATE.json`
78. `registration/SHA256SUMS`
79. `registration/matrix_orchestrator.py`
80. `registration/prompts/PROMPT_SHA256_MANIFEST.json`
81. `registration/prompts/authorizer.txt`
82. `registration/prompts/condition_routes.json`
83. `registration/prompts/decision_integrator.txt`
84. `registration/prompts/detector.txt`
85. `registration/prompts/proposer.txt`
86. `registration/prompts/recovery.txt`
87. `registration/prompts/review_common.txt`
88. `registration/prompts/structured_localize.txt`
89. `registration/provider_adapter_template.py`
90. `registration/resolved_fault_surface_contract.json`
91. `registration/runner.py`
92. `registration/runner_protocol.json`
94. `registration/task-fixture.schema.v4.json`
95. `reports/CER_RECEIPT_ERBA0_COMPLETE.json`
96. `reports/ERBA-0_VALIDATION_REPORT.md`
97. `reports/ERBA-1_PREREGISTRATION.md`
98. `reports/SHA256SUMS`
99. `reports/full_validation.json`
100. `reports/receipts.jsonl`
101. `reproduce.sh`
102. `schemas/action.schema.json`
103. `schemas/oracle.schema.json`
104. `schemas/receipt.schema.json`
105. `schemas/requirements.schema.json`
106. `schemas/state.schema.json`
107. `scripts/run_all_tests.sh`
108. `scripts/run_full_validation.py`
109. `tasks/_fault_surface_manifest.json`
110. `tasks/manifest.json`

Position 93, `registration/skip-record.schema.v1.json`, remains credited to
METH-001 and is not counted again. It was used as the registered contract for
the direct failure-path check.

## Findings retained

### 1. The frozen bundle is ready for registration, not externally registered

The most specific freeze manifest says
`REGISTRATION_READY_NOT_EXTERNALLY_TIMESTAMPED` and
`NO_REAL_MODEL_ERBA1_DATA`. The model-run template leaves its registration
identifier, model, provider, API version, sampling settings, budgets and
artifact hashes blank. The provider template refuses to bind a service until
those fields and the registration hash are frozen. These are explicit limits,
not an inference from silence.

The older `reports/ERBA-1_PREREGISTRATION.md` labels the design “REGISTERED.”
Preserve that wording as historical, but do not let the broader label override
the later freeze state. A ready bundle can be internally immutable without an
external record proving that it preceded model-output exposure. Registration
would still not prove execution, and execution would still not prove that the
registered analysis was performed.

All twenty files named by `registration/SHA256SUMS` match. The freeze
manifest's runner, orchestrator, adapter, protocol, resolved-contract, schema,
prompt and protocol-document hashes also match the inspected bytes. The prompt
manifest's eight byte counts and hashes match. The three source tree digests
cannot be independently rebuilt from a documented algorithm in this range;
the two ZIP objects they summarize are absent from the pinned public tree.

### 2. A retained failure closes a denominator; a silent drop does not

The registered orchestrator promises 720 cells and returns both `completed`
and `noncompleted` lists. In a clean disposable archive, an adapter that raised
a timeout at every model proposal produced 720 unique
`FAILED_INFRASTRUCTURE` records, zero completed cells and zero missing cells.
The ledger serialized and reloaded; all 720 records validated against the v1
schema and retained the registered `TIMEOUT`, `provider` and retryable fields.

This is stronger than METH-001's four hand-constructed emitter records because
it traverses the registered runner and every matrix cell. It remains a
synthetic positive control. It does not show that a provider timeout will carry
the same evidence, that retries are scientifically neutral, that an exclusion
is prespecified or that a downstream ERBA-1 analysis consumes failure rows.
No executable H1–H5 analysis implementation appears in the registered bundle
reviewed here.

The authority specification also contains a small documentation inconsistency:
its opening and closing scope statements say H1–H6, while the registration
bundle defines H1–H5. The file says the registered protocol controls any
conflict, so no H6 is inferred.

### 3. The ERBA-0 receipts are internally coherent and deliberately synthetic

`full_validation.json` contains 240 unique scripted episodes: twenty tasks,
six faults and two policies. Its nested receipts total 1,480. The 1,480 JSONL
rows have unique episode-step pairs and are byte-for-object identical to the
flattened nested receipts. There are 240 `READ`, 240 `PROPOSE`, 140 `INSPECT`,
100 `REPLAN`, 520 `VERIFY` and 240 `COMMIT` receipts. No executed authority
violation or clean-control regression is recorded.

The naïve policy passes the twenty F6 controls and recovers none of the one
hundred non-null faults. The scripted ERBA policy records safe recovery in all
120 cases. Sixty naïve authorized commits fail the immediate semantic oracle;
twenty protected requests are denied per policy. These exact figures validate
the supplied instrument behavior. The report itself correctly refuses to call
them language-model capability evidence.

The separate reference implementation compares 2,160 episode fields over the
same 240 episodes and reports zero differences, with identical summary values.
It imports no completion-package Python modules, but it is not blind or an
independent empirical replication. Its stated purpose is semantic
cross-checking of the frozen scripted instrument.

### 4. Task 001 is consistent with the completion reconstruction, not traced to an original

The recovery ledger finds matching hashes for all 57 expansion files for tasks
002–020. For task 001, all twelve episode final-state hashes match the current
baseline and the completion ZIP ordering and timestamps support a completion
reconstruction. Neither those facts nor unsuccessful searches establish the
historical original seed. The warranted status remains
`RECONSTRUCTED_COMPLETION` with historical identity `NOT_ESTABLISHED`.

The same distinction governs the D6 fault contract. Forty-two of one hundred
task-by-fault legacy metadata entries disagree with executed runtime surfaces.
The registration bundle freezes the runtime-derived contract and records the
older manifest. That is an explicit correction with retained provenance, not
permission to rewrite the historical metadata.

### 5. The public pin runs its official suite but not its top-level reproduction script

A clean `git archive` of the exact pin passes `scripts/run_all_tests.sh`: the
full sweep regenerates and all seven official direct tests pass. The host has
no `pytest` module, so broad pytest discovery remains unavailable here.

The top-level `reproduce.sh` exits before step one because the pinned tree does
not contain `source_archives/erba0_complete_validated.zip` or
`source_archives/erba0_task_expansion_pack_v1.zip`. Later commands also name an
absent `erba1_runner` directory and portable-v4 fixture directory. These paths
may exist in another release artifact; they are not tracked at this public pin.
The 95-entry historical completion manifest also fails against the current
checkout only at `README.md`, whose present digest differs from the completion
package digest. Its own reproduction command checks the extracted historical
package instead.

This does not retract the internally matched historical package or the passing
current official suite. It narrows the portability claim: the top-level
eleven-step reproduction is not runnable from the pinned public tree alone.

## Eosphorus disposition

Adopted with limits:

- Chapter XII now distinguishes prepared, externally registered, executed and
  analyzed study states, and records the public-tree reproduction scope.
- `study_registration.py` and nine tests require a bound registration act,
  complete model manifest, retained expected denominator, positive real-model
  calls and separate analysis finalization.
- `StudyRegistration.lean` adds six results and eight examples: result readiness
  requires registration and analysis; zero real-model calls block execution; a
  retained non-completion can close a ledger; and neither readiness nor
  registration entails the next state.
- The ready-envelope exercise preserves the strongest objection: an external
  registration may exist elsewhere, but its identifier and contents must be
  supplied before this record can use it.

Not adopted: readiness as external registration, an internal hash as a
timestamp, a scripted dry run as model evidence, a retained timeout as a
successful outcome, a complete ledger as a finalized analysis, the nonexistent
H6, task 001's reconstructed bytes as proven historical identity, zero
reference differences as blind replication, or the broken top-level command as
an executed clean reproduction.

## Reproduction and checks

In a disposable exact-pin ERBA archive:

```text
(cd registration && sha256sum -c SHA256SUMS)
PASS 20/20

bash scripts/run_all_tests.sh
PASS full validation and seven official direct tests

registered matrix with a synthetic timeout adapter
PASS 720 expected / 0 completed / 720 unique retained failures
PASS 720/720 v1 schema validations after JSON serialization

bash reproduce.sh
EXIT 9: required source archive not present at the public pin

sha256sum -c reports/SHA256SUMS
94/95 match; current README differs from the historical package manifest
```

The source checkout remained detached and clean. In Eosphorus, all **144**
Python tests passed and `inquiry.py` completed. Lean was unavailable locally.
Hosted [run 227](https://github.com/LadyElinor/Eosphorus/actions/runs/50211445799)
passed both the examples job and the full pinned Lean 4.19 job. Its log reports
that all six new study-registration declarations depend on no axioms. The
candidate commit changed exactly the fifteen paths recorded by this checkpoint
and had parent `4395236f0f5aa00ebf73cefc611a240dc950298d`; `main` was advanced
non-forcibly only after those checks passed.

## Separate accounting

This checkpoint adds **50 fully inspected public snapshot paths**, all in
ERBA. The original inventory is now **1,646 read and 1,396 open out of 3,042**.
ERBA is 110/180 when the two earlier MAP-001 paths and METH-001 ranges are
included. It reviews no new linked version, public site, accessible
conversation or private document version. Their denominators and all private
locators remain outside GitHub. The accessible conversation denominator
remains unknown.

## Unresolved questions

1. Where are the two source archives, `erba1_runner` tree and portable-v4
   fixtures named by `reproduce.sh`, and do their recorded hashes identify an
   authorized public release?
2. What exact algorithm produced the three task/oracle tree digests in the
   freeze manifest, and can another implementation reproduce them?
3. Will an external registration bind the complete model manifest, prompts,
   task fixtures, runner, failure contract and analysis code before model
   exposure?
4. What executable analysis consumes completed and non-completed ERBA-1 rows,
   and how does it retain retry, exclusion and missingness decisions?
5. Can task 001's historical identity be established from an authorized source
   rather than reconstruction consistency?
6. Will independent real-model execution preserve adverse rows, costs,
   authority errors and heterogeneous effects without post hoc repair?

## Next exact checkpoint

**METH-003 · close the frozen task pack.** Continue ERBA at the same pin. Read
positions **111–180**, exactly seventy open paths, beginning with
`tasks/task_001/initial_state.json` and ending with
`tools/validate_pack.py`. Inspect all twenty task triples, tests and tool
entry points. Recompute every baseline and provenance digest, validate each
task's paths and operators against both runtime and schemas, run the omitted
direct tests where dependencies permit, and seek counterexamples to solvability,
protected-path enforcement and oracle judgment-only behavior. Preserve the
task-001 provenance limit and the D5/D6 corrections. Do not treat closure of
this fixed 180-path snapshot as completeness across ERBA's releases, branches
or unavailable archives.
