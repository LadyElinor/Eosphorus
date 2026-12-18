# PHYS-002 · the red count and the exact identity

**Checkpoint:** 17 December 2026  
**Destination start:** `de180b2caa6c1efb47c33697ce20eee7b18250ab`  
**GRQM pin:** `fd98bb92c624ad86d2ef0e28ce869c7c2000c35c`  
**GRQM tree:** `0fca83cc309ebb189df913e5a8170b3428766f56`  
**Conformal-Weyl-Gravity pin:** `99b3f77fcd70f56ec9a42677b5d3b6abd4529e24`  
**Conformal-Weyl-Gravity tree:** `9a1e864d87a1f662515b285e2df23797200ab820`  
**Source writes:** none

This checkpoint closes the remaining 39 GRQM paths and all 28 paths in the
Conformal-Weyl-Gravity snapshot. It asks how a negative numerical result can
remain useful after its aggregate is corrected, and how an exact symbolic
result can remain bounded by model, frame and matter-sector premises.

## Exact paths inspected

### GRQM · positions 56–94

56. `archive/session-notes/2026-03/GR_QM_SYMBOLIC_VALIDATION_NOTE_2026-03-05.md`
57. `docs/CANONICAL_ARTIFACTS.md`
58. `docs/CLAIM_STATUS_MATRIX.md`
59. `docs/GR_QM_NUMERICS_PROTOCOL.md`
60. `docs/GR_QM_TESTABILITY_BLUEPRINT.md`
61. `docs/GR_QM_TOY_MODEL_SPEC.md`
62. `notebooks/outputs/golden_run_20260302/README.md`
63. `notebooks/outputs/golden_run_20260302/grqm_proxy_results_v1.json`
64. `notebooks/outputs/golden_run_20260302/grqm_proxy_results_v1_summary.csv`
65. `outputs/shoulder_causality_20260323T215813Z/phase2_raw/01_boundary_map_comparison.csv`
66. `outputs/shoulder_causality_20260323T215813Z/phase2_raw/02_solver_stress.csv`
67. `outputs/shoulder_causality_20260323T215813Z/phase2_raw/03_null_checks.csv`
68. `outputs/shoulder_causality_20260323T215813Z/phase2_raw/04_variant_sensitivity.csv`
69. `outputs/shoulder_causality_20260323T215813Z/phase2_raw/decision.json`
70. `outputs/shoulder_causality_20260323T215813Z/phase2_raw/summary.json`
71. `outputs/shoulder_causality_20260323T215813Z/phase2_raw/summary.md`
72. `outputs/shoulder_causality_20260323T222400Z/phase2_raw/01_boundary_map_comparison.csv`
73. `outputs/shoulder_causality_20260323T222400Z/phase2_raw/02_solver_stress.csv`
74. `outputs/shoulder_causality_20260323T222400Z/phase2_raw/03_null_checks.csv`
75. `outputs/shoulder_causality_20260323T222400Z/phase2_raw/04_variant_sensitivity.csv`
76. `outputs/shoulder_causality_20260323T222400Z/phase2_raw/decision.json`
77. `outputs/shoulder_causality_20260323T222400Z/phase2_raw/summary.json`
78. `outputs/shoulder_causality_20260323T222400Z/phase2_raw/summary.md`
79. `pyproject.toml`
80. `requirements-dev.txt`
81. `requirements-lock.txt`
82. `requirements.txt`
83. `scripts/run_schrodinger_newton.py`
84. `src/grqm/bohmian_probe/__init__.py`
85. `src/grqm/bohmian_probe/guidance.py`
86. `src/grqm/bohmian_probe/runner_phase1.py`
87. `src/grqm/bohmian_probe/symbolic_core.py`
88. `src/grqm/models/__init__.py`
89. `src/grqm/models/schrodinger_newton.py`
90. `src/grqm/solvers/__init__.py`
91. `src/grqm/solvers/pde_splitstep.py`
92. `tests/bohmian_probe/test_guidance_sanity.py`
93. `tests/bohmian_probe/test_schrodinger_newton_smoke.py`
94. `tests/bohmian_probe/test_symbolic_core.py`

### Conformal-Weyl-Gravity · positions 1–28

1. `README.md`
2. `.gitignore`
3. `bach_receipt.py`
4. `conformal_probe/__init__.py`
5. `conformal_probe/claims.py`
6. `conformal_probe/core/__init__.py`
7. `conformal_probe/core/geometry.py`
8. `conformal_probe/probes/__init__.py`
9. `conformal_probe/reports/__init__.py`
10. `conformal_probe/reports/json.py`
11. `conformal_probe/reports/markdown.py`
12. `docs/repo-review-and-refactor-plan.md`
13. `frame_probe.py`
14. `observable_probe.py`
15. `pyproject.toml`
16. `receipts/RUN_2026-07-08_bach.md`
17. `receipts/RUN_2026-07-09_bach_v2.1.md`
18. `receipts/RUN_2026-07-10_frame.md`
19. `receipts/RUN_2026-07-10_frame_v2.2.md`
20. `receipts/RUN_2026-07-10_observable.md`
21. `receipts/RUN_2026-07-10_rigid_mass.md`
22. `requirements.txt`
23. `rigid_mass_probe.py`
24. `tests/test_bach_receipt.py`
25. `tests/test_frame_probe.py`
26. `tests/test_observable_probe.py`
27. `tests/test_rigid_mass_probe.py`
28. `tests/test_sampling_semantics.py`

## Findings retained

### 1. The GRQM decision survives a category correction

Each canonical shoulder boundary table contains 1,500 rows. Independent
parsing finds 439 rows with `stable=False`, 1,249 refinement failures, 242
ratio failures and 1,250 rows failing the union of stability, refinement and
ratio gates. No row has `blowup_near_turning=True`. The summaries report the
1,250-row union as `failed_cases`, but also name `1250/1500 = 0.8333` an
`unstable_rate`. The raw unstable rate is instead `439/1500`, approximately
0.293. The 83.3 percent figure is a failed-gate rate.

This correction does not overturn `HOLD_FOUNDATION`. It makes the reason more
accurate. Of 1,200 Bohmian rows, 1,008 fail refinement and 996 finish exactly
at `a_floor=1e-6`. There are 810 stable rows that nevertheless fail
refinement. All 100 within-model zero-amplitude rows pass exactly; all 25
cross-lane `alpha_zero_vs_q_off` comparisons fail, with L2 values from about
`9.11e-5` to `1.34`. The alpha correction-power sensitivity exceeds one in
19 of 25 rows and reaches approximately `3.41e9`.

The two timestamped shoulder bundles are byte-identical for all CSVs,
decisions and Markdown summaries. Their JSON summaries differ only by the
timestamp. That is useful evidence of deterministic repetition, not of
independent replication.

### 2. The current public status surface is not the full evidence surface

The small golden-run artifact declares Q1 assumption sensitivity below `0.5`
and Q2 replication relative difference below `0.5` as thresholds. Its stored
values are about `0.8664` and `0.99999`; both fail. The claim matrix's later
qualified promotions cite richer historical receipts instead. The canonical
artifact map explicitly warns that several cited bundles are absent from the
reduced public tree. The matrix is therefore a candid historical status
surface, not a locally complete reproduction package.

The shipped Bohmian phase-one code also shows why guard accounting matters.
It clips quantum acceleration relative to classical acceleration, reflects a
trajectory at the floor, freezes several failure states and calls a case
stable when the stored trajectory remains finite and under a magnitude cap.
The comments disclose these choices. The tests verify symbolic construction,
finite shapes and guard bounds; they do not test physical validity or whether
a floor or clip determined a reported width.

### 3. Exact symbolic success has a narrower scope than physical success

The conformal-gravity Bach probe reproduced its positive controls, negative
controls, trace and divergence identities and within-family constraint. For
`B(r) = w + u/r + v*r + s*r^2`, substitution of
`3*u*v = w^2 - 1` makes all ten checked Bach components vanish, and the exact
Mannheim–Kazanas parametrization satisfies that identity. The common
`1 - 2*beta/r + gamma*r - kappa*r^2` truncation does not: the pinned residuals
are proportional to `beta*gamma`.

That exact distinction does not by itself decide materiality. Under the
source's fiducial values, `beta*gamma` is about `4.52e-14`. Conversely, a
small residual does not turn a truncation into an exact solution. The
appropriate claim depends on whether the question is exact satisfaction,
numerical adequacy in a stated regime or empirical fit.

The implementation has worthwhile controls: all independent tensor
components, a Schwarzschild–de Sitter positive control, corrupted and
truncated negative controls, a conformally flat FRW check, deterministic
component-specific exact-rational samples, and pinned residual expressions.
SymPy simplification plus three samples per component is reproducible
computational evidence, not a proof assistant result or protection against
every domain and simplifier pathology.

### 4. The physical dispute remains open

The frame probe establishes diagnostic frame-dependence under the restricted
map that preserves the static spherical ansatz. It does not show that observed
rotation curves are gauge artifacts. On a fixed Mannheim–Kazanas background,
the observable probe finds that a macroscopic conformal scalar profile
`S0/(1-a*r)` solves the stated scalar equation with a constant-in-radius
coefficient, while constant `S` does not. This is conditional on a disputed
macroscopic scalar realization and is not a coupled metric-plus-matter
solution, a uniqueness result or a source-independent coupling; the derived
quartic coupling depends on `beta`.

The rigid-mass probe verifies that the stated galactic curvature is tiny
relative to proton and electron mass scales. That supports rigidity under the
calculation's assumptions. It does not select the conformal frame in which
mass is rigid or supply the microscopic/anomalous anchoring mechanism. The
repository itself preserves this objection, along with untested interior
matching, extended sources, lensing, cosmological evidence and full generic
uniqueness.

## Eosphorus disposition

Adopted with limits:

- Book III corrects the GRQM 83.3 percent aggregate to a failed-gate rate and
  keeps instability, refinement, ratio failure and floor contact separate.
- The same chapter uses the conformal probes to distinguish exact identity,
  practical materiality, diagnostic consequence, conditional physical
  inference and empirical support.
- `cases/red-light.md`, `failure_accounting.py` and eight tests keep three
  overlapping failure categories visible.
- Lean adds four arithmetic results and seven examples: the supplied tally is
  well formed; its gate-failure and instability counts differ; well-formed
  totals do not entail category equality; and relabelling requires an explicit
  equality premise.

Not adopted: the GRQM status matrix as a complete public reproducer; duplicate
bundles as independent replication; a floor-terminated path as physical
concentration; an exact Bach identity as a galaxy-fit result; a preferred
conformal frame; the macroscopic scalar premise; or the claimed microscopic
anchoring mechanism.

## Reproduction and checks

The GRQM CSV audit parsed all 1,500 boundary rows, 300 solver-stress rows, 125
null rows and 75 sensitivity rows in each canonical bundle. File hashes
confirmed the duplicate-bundle boundary above. In a disposable exact-pin
environment, all ten shipped tests passed again. A short Schrödinger–Newton
CLI run outside the source tree completed with finite diagnostics; it is a
smoke result, not a physical validation. The tracked source checkout remained
clean.

In a fresh environment outside the Conformal-Weyl-Gravity checkout:

```text
python -m pytest -q
22 passed, 1 deselected in 28.11s

python -m pytest -q -m slow
1 passed, 22 deselected in 17.44s
```

`bach_receipt.py all`, `frame_probe.py`, `observable_probe.py` and
`rigid_mass_probe.py` also completed successfully at the pin. No exact-pin
Actions run exists for Conformal-Weyl-Gravity. GRQM's exact-pin Actions run 18
remains successful, with the log-retention limit recorded in PHYS-001.

In Eosphorus, all 126 Python tests passed, `inquiry.py` completed, and
`failure_accounting.py` printed the three expected distinct rates. Lean was
unavailable locally. Hosted [run
219](https://github.com/LadyElinor/Eosphorus/actions/runs/50195599020) then
passed both the examples job and the complete pinned Lean 4.19 job, including
warning-as-error compilation and axiom reports for all 257 named declarations.

## Separate accounting

This checkpoint adds **67 fully inspected public snapshot paths**, bringing
the original inventory to **1,531 read and 1,511 open out of 3,042**. GRQM is
now 94/94 and Conformal-Weyl-Gravity 28/28. It reviews no new linked version,
public site, accessible conversation or private document version. Their
separate denominators and private locators remain outside GitHub. The
accessible conversation denominator remains unknown.

## Unresolved questions

1. Can the missing GRQM historical evidence bundles and runner dependencies be
   recovered at their original hashes without reconstructing a new model?
2. Which GRQM statuses survive a chronological reconciliation that recomputes
   each named aggregate from its raw predicate rather than its dashboard label?
3. What guard-contact and clip-contact fields should be mandatory before a
   solver result can support a widened physical interpretation?
4. Can the conformal scalar profile be embedded in a coupled metric-plus-
   matter solution with a source-independent coupling and defensible boundary
   conditions?
5. Which observable construction, matter prescription and empirical
   comparison could discriminate the conformal-frame alternatives without
   assuming the disputed answer?
6. Would an independent symbolic system or proof assistant reproduce the Bach
   identities under an explicitly matched convention and domain?

## Next exact checkpoint

**METH-001 · claims, specifications and receipts.** Read all seven paths in
CTMU-F at `a049498c83b0cfe85adb91d19e4c302b5eb03202`, from `README.md`
through `sources.json`. Then read the first 57 open ERBA paths at
`7a9cd9694c67e83fa5c084a1b4bb0a5c8c31d506`: positions 1–3, 5–31 and
33–59, from `README.md` through `paper/ERBA_Empirical_Companion_Paper.docx`.
Positions 4 and 32 remain credited to MAP-001. This is a 64-path batch.
Compare a theory-facing computation paper with ERBA's benchmark, authority,
fault, receipt and release surfaces. Preserve failures, skips, broken schemas,
generated data, document-version limits and the difference between a
specification, an executed observation and evidence for a wider claim.
