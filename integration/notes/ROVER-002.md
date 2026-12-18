# ROVER-002 · a receipt can remember an ignored dial

Codex review, 18 December 2026. Follows [ROVER-001](ROVER-001.md) from
Eosphorus `main` at
[`3b885e1`](https://github.com/LadyElinor/Eosphorus/commit/3b885e1303ffce222eb9ca6040049663d5689cd1).
That starting revision includes the intervening hindrance chapter and Lean
model; this checkpoint preserves them. The reviewed source is the fixed
PerhapsThisBugWillDo revision
[`84904cb`](https://github.com/LadyElinor/PerhapsThisBugWillDo/tree/84904cbea653b98b85d3a012dc3806c62761c884),
tree `52b3565744e9c2b6e1570df7133359e87877e8d0`.

## Scope and accounting

This checkpoint fully inspects the snapshot's remaining 79 paths, 213,053
bytes: positions **59–62, 76–83, 85–125, 127–146, 148–152 and 161**.
Position 80 is a zero-byte Python package marker. It was opened again here but
already had reading credit in [MAP-001](MAP-001.md), so ROVER-002 adds 78 new
path credits rather than duplicating it. Every specification, adapter, model,
runner, receipt helper, reference artifact, notebook, baseline, test and
traceability row in the batch was read in full. No partially read path receives
credit.

The fixed 161-path rover snapshot is now closed. The ledger contains **2,764
read and 278 open** paths across the unchanged 3,042-path inventory. File
closure establishes review coverage only; it does not validate the rover,
simulation or physical claims.

## Separate versions, releases, sites and conversations

A fresh read-only remote query again found nine branch tips: `main` at the
inventoried revision; `codex/cad-kinematics-upgrade` at `c111d74`;
`codex/cots-rover-design` at `a77a3ae`; `codex/restore-main-ci` at `477a225`;
`codex/support-loss-analysis` at `57a8297`; `codex/support-region-guard` at
`543ebb1`; `feature/rover-informed-upgrade` at `979952e`;
`research/applied-terrain-geometry` at `51a818f`; and
`research/mobility-trade-01` at `ee7a150`. The eight nondefault branches remain
separate versions and receive no path credit. A fresh release query returned
no Releases, and the remote exposed no tags.

The later Lunar Weevil public site and accessible conversation remain known
outside this fixed snapshot. Neither was fully inspected here, neither is
counted, and no private conversation or site locator is published. Later work
must not be projected backward onto this pin.

## A changed parameter digest is not an influence witness

The canonical scenario contains body mass, gravity, stance-leg count, foot
geometry, terrain, slope, preload, cleat gains, twist gain, timing and control
fields. The receipt hashes the full scenario. That is useful commitment
evidence: two scenarios with changed declarations produce different parameter
hashes.

The traced MuJoCo path does not apply all those fields. Its adapter maps every
positive slope to one fixed incline XML, whose plane is fixed at 25 degrees.
The trace sets gravity and advances for the supplied duration and timestep.
The inspected operation does not apply scenario body mass, stance-leg count,
preload, terrain class, directional gains or twist gain. The XML supplies its
own geometry and inferred mass. A direct fixed-pin check changed body mass,
stance count, foot radius, terrain, slope and preload: the parameter hash
changed while the adapter selected the same model path.

This does not prove equal floating-point traces across every environment, and
it does not show that gravity or timing is ignored. It establishes the narrower
structural counterexample: commitment sensitivity can coexist with absent
application of the committed field. [Chapter XX](../../book/III/20-parameter-binding.md),
the [Python model](../../parameter_binding.py) and the [Lean
boundary](../../formal/PARAMETER_BINDING.md) now distinguish a receipt contrast
from an applied-value and output contrast.

## Completion is not execution

The ODE runner is candidly a placeholder. It writes `completed=true` and an
empty failure string while every substantive common metric is unavailable. Its
own notes say that no physics execution occurred and that runtime integration
remains blocked. The comparative report preserves the placeholder source,
marks evidence failure and surfaces the backend mismatch. Those are strengths
of the report.

The terminal Boolean is nevertheless a reusable counterexample. Detached from
the surrounding status and notes, it could be misreported as a completed ODE
simulation. [Chapter XIX](../../book/III/19-execution-boundary.md), the
[executable model](../../execution_boundary.py) and the [Lean
boundary](../../formal/EXECUTION_BOUNDARY.md) now require operation,
observation and output binding in addition to completion. The models accept
those facts as premises; they do not inspect an engine or trace.

## What the receipts and comparison do establish

The common receipt records backend, scenario, model and parameter hashes,
engine label, metrics path, status, load-path label, warnings and assumptions.
The verification spine separately hashes generated report files, derives
traceability status from a manifest and distinguishes contract pass from
backend or hardware evidence pass. Expected baseline failures are preserved as
expected failures rather than normalized into success. The reference
comparative artifact truthfully labels ODE as placeholder, records both
backends as partial and refuses evidence pass.

Important bindings remain absent or unresolved: both backend receipts record
an unknown code commit; they do not bind the metrics bytes, trace, compiled
model, tool binary or environment; the comparative helper infers runtime-live
state from warning text; and the receipt schema does not itself carry the
`data_source` fields that the comparative summary expects. Missing comparable
metrics are reported, but missingness is not by itself a contract-failure flag
in the summary builder. The present ODE partial status supplies a separate
failure flag, so the retained reference correctly fails.

The source also contains machine-specific tool paths. They are a portability
defect and provenance clue, not public evidence about an author. The private
filesystem locators are intentionally omitted from this public checkpoint.

## Model and specification limits

- Many verification harnesses use fixed, hand-supplied placeholder numbers.
  Their manifest calls them `model_coupled`, while their own docstrings and
  reports call several placeholders or stubs. The generated pass checks the
  supplied arithmetic and thresholds, not hardware performance.
- The contact law is expressly exploratory. Density is unused, depth is not
  used by one named shear function, and cleat and twist gains multiply capacity
  directly. The 20 N anchoring default in the foot specification conflicts
  with the frozen 50 N threshold elsewhere.
- The morphology harness compares randomly sampled workspaces, but the samples
  are not paired across morphologies and its narrative preference is not
  derived from a separate force-routing measure.
- The MuJoCo trace provides proxy contact and penetration quantities. A fixed
  XML incline, inferred mass and absent scenario preload prevent the scenario
  label from serving as a closed load-path warrant.
- The benchmark baseline is a reduced-order software regression guard. It can
  detect drift in its three generated rows; it cannot validate the contact law
  or convert a selected rescue envelope into lunar performance evidence.

## Source checks

The source checkout remained clean at the exact pin. A disposable archive was
used so test-generated reports could not modify it. With the repository root on
`PYTHONPATH`, excluding only
`verification/tests/test_receipt_semantics.py`, **54 tests passed and two
backend tests skipped** because MuJoCo was unavailable. Full collection failed
before execution because that receipt-semantics test imports the comparative
report, which imports the MuJoCo runner and then the absent `mujoco` package.
Neither requirements file declares MuJoCo. Without `PYTHONPATH=.`, even the
backend-independent metric-contract test cannot import the local `simulators`
package. The collection boundary therefore remains environment-sensitive.

On the integration branch, all **230 Python tests** and the inquiry,
corroboration-scope and telemetry-bound examples passed. `git diff --check`
passed. Lean was unavailable in the local runner, so hosted compilation was
mandatory. Implementation commit
[`c172a4e`](https://github.com/LadyElinor/Eosphorus/commit/c172a4e238a26771be92950da00b2311850ace47)
was exactly one commit and the expected eighteen changed files ahead of the
matching starting SHA. Hosted [run
303](https://github.com/LadyElinor/Eosphorus/actions/runs/50374810326) passed
both `examples` and `formal`, including the new receipt-only and
completion-only counterexamples. This checkpoint-record update is separately
verified before the branch can fast-forward `main`. No source repository was
modified.

## Strongest objections and limits

- Hashing the whole scenario is still better than omitting decisive fields. It
  faithfully records the request and can expose changed declarations. The
  correction is that declaration binding and operational influence are
  separate warrants.
- Selecting the same model path does not alone prove bit-identical behavior.
  Gravity, timing, engine state and other applied inputs can still differ. The
  formal counterexample claims only that changed receipt fields need not be
  applied fields.
- A completed placeholder is not necessarily deceptive. Here the source
  preserves warnings, partial status and evidence failure. The objection is to
  promotion of a detached completion flag, not to the honest scaffold.
- Proxy simulations, fixed fixtures and reduced-order regressions can be useful
  for software development. They must remain labeled and cannot carry physical
  or safety conclusions without external evidence.
- The source's own specifications, decision memo and red-team material state
  many of these limits. Eosphorus preserves their strongest qualifications
  rather than treating incompleteness as misconduct.
- The new Python and Lean predicates can be satisfied by false supplied facts.
  They authenticate no hash, run, trace, model, engine, terrain or physical
  observation.

## Unresolved questions

1. Can every scenario field be classified as applied, report-only or reserved,
   and can CI fail when an asserted applied field has no trace to the backend?
2. Can slope, body mass, stance count, preload, terrain and foot geometry be
   applied explicitly and tested with paired sensitivity controls?
3. Should `completed` be replaced by separate attempted, executed, terminated,
   effect-observed and output-bound fields across all backends?
4. Can receipt schemas bind exact code revision, toolchain, environment,
   compiled artifact, trace and metrics bytes without embedding private paths?
5. Can backend-independent report helpers be imported and tested without an
   optional MuJoCo installation, and can a clean declared environment collect
   the full suite?
6. Which physical measurements calibrate the contact law, anchoring threshold,
   cleat gains and preload, and which independent reviewer owns acceptance of
   the resulting engineering claims?
7. Independent human review remains necessary for load-path engineering,
   simulator validity, hardware and regolith experiments, safety margins,
   requirements ownership and any design-freeze decision.

## Next checkpoint

**RHPC-001.** `integration/progress.py --repo RH-Prime-Centers --batch 50`
selects positions **1–50**, from `README.md` through
`notes/quartic-chords.md`, at fixed revision
`d79d0b207acba2bbc32e9730971fc88bcb57f161`. Read the certificate and loss
recounts, C++ and Python verifiers, all Lean adapters and core modules, the two
PDF notes and the quartic/window analyses. Re-run certificates without
projecting an arithmetic computation into a civic or empirical warrant.
Preserve the fixed inventory and pins; keep branches, releases, sites and
accessible conversations on their separate denominators.
