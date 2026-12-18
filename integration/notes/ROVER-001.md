# ROVER-001 · a receipt must bind the retained artifact

Codex review, 18 December 2026. Follows [NLP-003](NLP-003.md) from
Eosphorus `main` at
[`48ff9f7`](https://github.com/LadyElinor/Eosphorus/commit/48ff9f7c2f8b58bf37eb34bc71d28e9e28fe4705).
The reviewed source is the fixed PerhapsThisBugWillDo revision
[`84904cb`](https://github.com/LadyElinor/PerhapsThisBugWillDo/tree/84904cbea653b98b85d3a012dc3806c62761c884),
tree `52b3565744e9c2b6e1570df7133359e87877e8d0`.

## Scope and accounting

This checkpoint fully inspects 82 paths, 1,410,853 bytes: positions **1–58,
63–75, 84, 126, 147 and 153–160**. The original eighty-path selection came
from `integration/progress.py --repo PerhapsThisBugWillDo --batch 80 --prefer
README --prefer tests --prefer safety --prefer docs`. Positions 126
(`verification/check_export_receipt.py`) and 147
(`verification/test_phase2_export_bundle.py`) were then fully read because the
selected workflow and handoff documents invoke their claims. No partially read
path receives credit.

The binary review did not infer content from names. Three PNGs were visually
inspected. The FCStd archive was enumerated and hashed member by member; its
document and GUI XML were parsed and its thumbnail inspected. Every STEP line,
entity identifier and reference was scanned, its product and entity types were
counted, and its point bounds were computed. Exact duplicate files at positions
35/36, 46/49 and 48/54 were each read before byte equality was credited.

The ledger therefore contains **2,686 read and 356 open** paths across the
fixed 3,042-path inventory. This does not close the 161-path rover snapshot.

## Separate versions, releases, sites and conversations

A fresh read-only remote query found nine branch tips: `main` at the inventoried
revision; `codex/cad-kinematics-upgrade` at `c111d74`; `codex/cots-rover-design`
at `a77a3ae`; `codex/restore-main-ci` at `477a225`;
`codex/support-loss-analysis` at `57a8297`; `codex/support-region-guard` at
`543ebb1`; `feature/rover-informed-upgrade` at `979952e`;
`research/applied-terrain-geometry` at `51a818f`; and
`research/mobility-trade-01` at `ee7a150`. Those branches were inventoried as
separate versions but not credited as path reads. A fresh GitHub query found no
Releases, and the source clone exposed no tags.

A later Lunar Weevil public site and accessible conversation are known outside
this fixed snapshot. Neither was fully inspected in this checkpoint, neither is
counted, and no private conversation or site locator is published. Later work
must not be projected backward onto this pin.

## The committed receipt does not bind the committed exports

The two identical JSON receipts declare a parameter digest beginning `2a40`, a
URDF digest beginning `869a`, a STEP digest beginning `ebe5`, commit `ce2a3f3`
and 152,400 total artifact bytes. At the fixed revision, fresh SHA-256 values
are:

| Retained member | Observed SHA-256 |
| --- | --- |
| `weevil_leg_params.yaml` | `d6070967a4bf2ef05f4cd5a80e5d62a233507140f8086760614c0f6bbd1801f7` |
| `weevil_leg_module.urdf` | `46ff9a6702a3302a4ed1125af851e64bb6150d138c8d0a011bda79be65b229e3` |
| `weevil_leg_module_ap242.step` | `e9b7b1ec08692b6c29d72aa4a7c53c6de19b6c6a887a7119c40ace0575ffbdfe` |
| `Phase2_Templates.FCStd` | `ae1df5f66483f85a9be77f624cc2b8d8fa0f0fbbcdfcc7e3d6368108d6119592` |

The retained URDF and STEP total 148,996 bytes. Running the source checker with
a 10,000-day freshness allowance exits 1 on the parameter mismatch. More
importantly, its code checks required keys, commit-hash shape, notes, the
parameter digest, artifact presence and timestamp age, but never recomputes the
declared artifact hashes, compares the declared commit with the checkout or
reconciles size and count. Thus even a freshly generated receipt could carry an
unchecked artifact digest.

The strongest defense is narrow and preserved: the workflow regenerates a
receipt before checking it, so its run artifact can describe current files
rather than the stale committed handoff. Presence checks also correctly catch
missing members. Neither fact makes the committed receipt current or turns the
checker into an artifact-identity verifier.

## The format name is not a format observation

The file named `weevil_leg_module_ap242.step` declares
`AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }` in its own header: AP214, not
AP242. The export macro more cautiously calls AP242 a tool-dependent target,
while the handoff, freeze and system documents use AP242 language. The receipt
records only generic `STEP`. A filename and intended target cannot substitute
for a parser observation.

The STEP file is structurally readable at this boundary: 3,377 lines, 2,945
contiguous entity identifiers, no missing references, 33 products and ten
`MANIFOLD_SOLID_BREP` entities. Its products expose axes, datums, component
labels and five seed boxes. The FCStd archive contains 125 members and reports
37 document objects: 29 `Part::Feature` objects, one `App::Part`, origin axes
and planes, five named bodies and five `SeedBox` features. All 37 expression
engines are empty; there is no spreadsheet sheet and no `PartDesign::Body`.
Its thumbnail shows simple overlapping boxes. The URDF expressly remains a
four-link, three-joint placeholder with no geometry, inertials, limits or
transmissions. These are useful scaffold artifacts, not a parametric interface
freeze or finished rover leg.

The source's bundle test checks only that the FCStd, STEP and markdown receipt
exist and are nonempty. It does not parse the STEP schema, inspect the geometry
or bind hashes. [Chapter XII](../../book/III/12-receipt.md), the
[labeled-crate exercise](../../cases/labeled-crate.md), the
[executable model](../../artifact_binding.py) and the [Lean
boundary](../../formal/ARTIFACT_BINDING.md) now keep presence, payload digest,
format and source revision separate. The models accept every observation as a
premise; they hash or parse nothing and do not establish safety.

## A model gate is not a lunar safety certificate

The source is commendably candid about this boundary. Its decision memo rejects
predictive lunar performance, 45-degree validation and derived cleat-gain
claims until red-team findings close. The force plot shows contact limits
dominating a much smaller kinematic limit. The feasibility image marks all
twelve terrain/scenario cells failed. The baseline directional 45-degree gate
fails all four terrains; a rescue sweep passes only after selecting free cleat
gain and preload values. Those values can test the model and guide experiments,
but they do not validate the gains physically.

The red-team report's detailed Finding 2 says gravity/load coupling was partly
repaired and remains open. Its earlier summary and final verdict still say
gravity enters nowhere or is structurally absent. The current tests establish
the narrower correction: a gravity-coupled body-load helper and scenario
contract exist. They do not close the load path, establish the contact law or
validate lunar performance. Preserve both the repair and the open finding.

The candidate and freeze materials also retain an unresolved threshold choice:
the frozen force threshold is 50 N while one rescue profile is modeled at 20 N,
and the candidate's 1.5/1.8 cleat gains remain underived. A gate can be
internally exact and physically unwarranted at the same time.

## Source and destination checks

The source checkout remained clean at the exact pin. The receipt checker exited
1 with the observed `2a40…` versus `d607…` parameter-digest mismatch. Excluding
only `test_receipt_semantics.py`, the selected source verification directory
passed **52 tests** with one dependency warning. Full collection failed before
execution because that test imports the MuJoCo trace harness and `mujoco` is
absent from both requirements files. The source's hosted workflow run 2
([run `31762957891`](https://github.com/LadyElinor/PerhapsThisBugWillDo/actions/runs/31762957891))
is also recorded as failed, but its logs have expired; the local import failure
must not be asserted as the historical hosted cause.

On the integration branch, all **225 Python tests** passed, including six new
artifact-binding cases, and the inquiry replay passed. `git diff --check`
passed. Lean is unavailable in the local runner, so hosted Lean compilation
was mandatory. Commit
[`904de4a`](https://github.com/LadyElinor/Eosphorus/commit/904de4a21a4bae886262e17886974b910d4264cf)
was exactly one commit and sixteen expected changed files ahead of the matching
starting SHA. Hosted [run 298](https://github.com/LadyElinor/Eosphorus/actions/runs/50364279584)
passed both `examples` and `formal`. Only then was `main` fast-forwarded from
the unchanged starting SHA; no force update or concurrent edit was overwritten.

## Strongest objections and limits

- Regenerating a receipt in CI can bind a current run more closely than the
  committed handoff. The objection is to transfer from that run to stale bytes,
  and to an implementation that does not compare declared artifact digests.
- AP214 can still carry usable geometry. The mismatch does not show the export
  is corrupt; it shows that its AP242 name is not a format witness.
- Seed boxes and a placeholder URDF can be proper early engineering artifacts.
  The correction concerns freeze, handoff and verification language, not their
  usefulness as scaffolds.
- The partial test pass is real evidence for its 52 collected tests. It is not
  a substitute for the uncollected receipt-semantics path or a clean hosted run.
- The source's red-team and decision documents already state many decisive
  limits. Eosphorus preserves those objections instead of recasting exploratory
  outputs as misconduct or failure of the entire project.
- The new predicate can be satisfied by false supplied observations. It does
  not authenticate Git, hash a payload, parse STEP, validate CAD or establish
  mechanical, electrical or operational safety.

## Unresolved questions

1. Which tool and independent conformance check should establish the required
   STEP edition and whether AP242 semantics, PMI and datums survived export?
2. Should the committed handoff be regenerated at every accepted revision, or
   should generated receipts be excluded from source and attached only to
   immutable release artifacts?
3. Can the receipt checker bind every artifact digest, exact revision, member
   count and byte total while preserving a historical decoder for older
   receipts?
4. Can a clean environment install all declared simulation dependencies and
   collect the complete verification suite without optional-backend imports
   blocking backend-independent receipt tests?
5. Which physical measurements derive cleat gains, preload, force thresholds
   and contact-law parameters, and which independent tests validate them?
6. Independent human review remains necessary for CAD conformance, load-path
   engineering, material and actuator safety, lunar-regolith assumptions,
   requirements ownership and the decision to accept any design freeze.

## Next checkpoint

**ROVER-002.** Finish the fixed rover snapshot's remaining 79 paths at
positions **59–62, 76–83, 85–125, 127–146, 148–152 and 161**. The command
`integration/progress.py --repo PerhapsThisBugWillDo --batch 80 --prefer
simulators --prefer models --prefer verification --prefer tests` selects the
78 nonempty candidates; position 80 is a zero-byte package marker and must
still be inspected and recorded. Trace the MuJoCo and ODE adapters through
scenario, metric, receipt and comparative-report code; compare the benchmark
baseline, reference artifact, expected failures and test matrix with the
governance claims; reconcile the interface and subsystem specifications; and
determine whether the source dependency declaration can collect its complete
suite in a clean environment. Preserve the eight nondefault branches, later
site and accessible conversation as separate, still-open denominators.
