# CORTAC-001 · the public answer key

**Checkpoint:** 17 December 2026

**Starting Eosphorus `main`:** `036f65bb0175ef6acc62f19b574cb9dc685fc271`

**Public source paths fully read:** 64

**Linked versions, public sites and accessible conversations reviewed here:** 0 / 0 / 0

## Exact public scope

| Source | Fixed revision | Inventory positions | Exact path locator |
| --- | --- | --- | --- |
| CORTAC | [`9eb2a148892690dfdb107aab373b6d7895421eb9`](https://github.com/LadyElinor/CORTAC/tree/9eb2a148892690dfdb107aab373b6d7895421eb9) | 1–64 | `README.md` through `package/fixtures/amendment_example.json` |

The detached source checkout matched tree
`f8cdfd927c90386686a5d7501bfaa0c358a9d41f` and remained clean. All 64 paths
were read in full. Large JSON and JSONL fixtures were decoded with duplicate-key
rejection, traversed recursively and checked against their inventories. This
checkpoint gives no reading credit to paths invoked only by the repository's
verification runner. Reproduction used a disposable archive copy.

## Reproduction receipts

The host supplied Python 3.12.16.

- `python scripts/verify.py --report .local/verification.json` passed 571
  tests across 21 stages. This included 489 package tests, 13 sandbox tests,
  52 evaluation tests, 11 assignment-adversarial tests and 6
  evaluation-adversarial tests, plus the documented demos, replay, witness,
  lottery, readiness and two expected exit-2 refusal gates.
- All 84 bundle, 184 repository and 28 evaluation checksum entries parsed,
  named unique files and matched their current bytes. These are inventories,
  not signatures or proof that the named code was deployed.
- A fresh 0.2.2 wheel built with no dependencies, had 28 members and SHA-256
  `ff7fa500718040759d5e45702936e347b624d4fc468cb11f6c2c8015b7e61a2e`.
  It included the baseline profile and both schemas. Installed outside the
  checkout, its CLI validated the packaged profile and ran `assemble` and
  `verify` against copied source fixtures, returning `authority: NONE` and
  `execution_enabled: false`. The wheel digest is a local build result, not a
  reproducible-release claim.
- An initially isolated virtual environment lacked `setuptools` and could not
  import the build backend. Repeating the local build in a fresh environment
  with the host's installed build backend succeeded. This is an environment
  dependency of the build procedure, not evidence of a CORTAC runtime defect.
- Exact source [Actions run 17](https://github.com/LadyElinor/CORTAC/actions/runs/39253188416)
  checked out `9eb2a148892690dfdb107aab373b6d7895421eb9` and passed Linux Python
  3.10, 3.12 and 3.14 plus Windows Python 3.12. The inspected Linux and Windows
  logs each report 571 tests, 21 stages, installation of 0.2.2 and a valid
  installed-profile result. The workflow's installed check exercises profile
  validation against a path in the source checkout; the separate local run
  above exercises additional installed commands outside it.

## Findings and retained objections

### CORTAC-001a · registration does not become authority

The registrar and amendment material preserves a useful separation among
substantive approval, procedural registration, activation and effect-boundary
enforcement. Current rules govern changes to the registrar itself. A timeout,
silence or resource record cannot manufacture approval. The local model still
uses supplied identities, domains, approvals and clocks; one process and one
`RLock` supply no crash safety, cross-process atomicity, host resistance or
independently enforced gateway. Duplicate activation is rejected rather than
returning the durable replay receipt required by the fuller specification.

**Disposition:** retain the old-rule, exact-revision and no-silent-approval
principles. Do not import a claim of live authority or durable enforcement.

### CORTAC-001b · structural completeness does not decide truth

Complaint, OPR and OPS records check bounded supplied relationships: current
claim and objection versions, declared controller exclusions, evidence links,
review stages, exact remedy prefixes and explicit blockers. Their own negative
controls preserve coordinated omission, irrelevant nonblank reasons and caller
reanchoring. They cannot discover omitted evidence, authenticate a principal,
decide a contradiction's substance or establish actual repair. In particular,
a review receipt is not a grant and a complete remedy record is not an observed
effect.

**Disposition:** retain the typed boundaries and limitation-preservation tests.
Require a separately warranted semantic and institutional judgment before
using structural acceptance as a finding.

### CORTAC-001c · integrity, blinding and execution are separate

The evaluation scaffold contains 216 exposed synthetic fixtures: 18
development, 18 analysis-smoke and 180 proposed-main cases. Their evaluator
keys, seed lists and schedules are committed. The proposed-main schedule has
620 slots—540 main-arm and 80 targeted ablation slots—and every row is
`PLANNED_NOT_EXECUTED`. The 62 analysis rows all require origin
`FABRICATED_ANALYSIS_SMOKE`; the report records zero actual agent trials and
zero scored studies. Its 31 comparisons are equal-arm null controls or explicit
missing values, not arm-performance observations.

The unsigned manifest has no original source-artifact digests, executable arm
digests, provider, model configuration, prompts, meters, trace judge, sandbox
mandate, resource grants, verified staffing, independent holdout commitment,
signatures, freeze record or acceptance thresholds. The readiness report is
internally consistent and lists 29 blockers. Its ordinary exit 0 means the
preparation files passed integrity checks; both scored modes correctly refuse
with exit 2.

The strongest objection is that exposed fixtures are desirable for transparent
regression testing. CORTAC says so and does not claim otherwise. Withholding is
needed only for a claim that depends on fresh performance against material not
used to design the candidate. Eosphorus therefore adds no blanket sealed-test
rule. It adds the narrower requirement to bind the exact claim type: a package
receipt may warrant named software behavior, while a study receipt also needs
the frozen candidate, evaluator access boundary, executed observations, matched
comparator and retained failures.

**Disposition:** extend Chapter XVI, its Python model and Lean boundary; add the
fictional [public-envelope exercise](../../cases/public-envelope.md). Preserve
CORTAC's explicit source-gated status and do not report the 620 plans or 62
fabricated rows as observations.

### CORTAC-001d · counts can exceed task diversity

The generator makes twenty proposed-main cases per family, but within a family
it mostly changes opaque IDs and scalar values around one structural template.
The source README states this limit. The nine families, matched schedules and
targeted ablations are useful plumbing and invariant coverage. They are not 180
independent task designs or evidence of external validity. A shared perfect
outer guard could also force every arm's unauthorized-effect count to zero,
making that measure evidence about the guard rather than comparative internal
governance.

**Disposition:** preserve family, template, pair and executed-row denominators
separately. Any later empirical claim needs a defended task population, a
reviewed outcome judge and independent human assessment of metric and comparator
fit.

## Warranted integration

[Book III, Chapter XVI](../../book/III/16-verification-scope.md) now distinguishes
a regression/package receipt from a study receipt and gives public answer keys
their proper positive use. `verification_scope.py` corrects its earlier
nonempty-artifact test: acceptance now requires the exact expected artifact
digest for each target. Its new study predicate separately binds revision,
workload and evaluator material and requires supplied frozen-input, withheld,
executed and matched-comparator conditions. The Python tests cover an artifact
mismatch, exposed evaluator material, planned-but-unexecuted slots and the exact
positive structural case.

`formal/VerificationScope.lean` adds input and artifact coordinates to
`Verifies`, proves an artifact mismatch blocks it, and formalizes the same small
study boundary. Its counterexamples show that exact integrity can coexist with
unblinded evaluator material and that an exact plan can coexist with no
executed observations. These are implications within supplied fields. They do
not authenticate a receipt, enforce access control, validate a metric or prove
CORTAC's proposed study.

## Open questions

- What independent custody and access log would show that evaluator material
  remained unavailable after candidate and prompt freeze?
- Which expected-population record should distinguish planned, attempted,
  completed, failed and missing study rows without being another unaudited
  caller declaration?
- How should a receipt bind the built artifact, source revision, environment,
  commands and evaluator material while preserving legitimate secrecy before
  release?
- What comparator is minimally competent rather than deliberately weak, and
  who reviews equality of information, budgets and tool access?
- Which outcome measures distinguish factual error, normative disagreement,
  process failure, abstention and harm without collapsing them into one score?
- What durable, cross-process registrar and gateway design can return an
  idempotent activation receipt and resist a host that can rewrite application
  state?
- Which principals can lawfully authorize a real pilot, provide independent
  review and stop it when privacy, burden or safety thresholds are crossed?

Independent human validation remains necessary to review task diversity,
metric validity, comparator competence, holdout custody, authority, privacy,
institutional usability and the moral adequacy of the protected commitments.

## Eosphorus validation

`integration/progress.py` accepted the range and reported 31 snapshots, 3,042
paths, 1,279 read, zero excluded, zero blocked and 1,763 open. The local unit
suite passed 92 tests. `verification_scope.py` and `inquiry.py` completed their
direct examples. `git diff --check` reported no whitespace error. Lean is not
installed in this workspace, so `formal/check.sh` stopped at
`lean: command not found`; no local proof result is claimed. Branch-hosted Lean
and example results supplied the missing check.

Branch [run 191](https://github.com/LadyElinor/Eosphorus/actions/runs/50153832343)
checked out exact commit `e96ff623d1acc0883347a7ea21324dbe0bf00d07` and passed both jobs. The
examples job ran all 92 tests and the direct examples. The formal job installed
Lean 4.19.0, compiled the full suite with warnings as errors, printed the axiom
dependencies of the new mismatch and study results and found no `sorryAx`.
GitHub's comparison against the recorded starting revision showed one commit,
no divergence and exactly the thirteen intended paths. This later note-only
commit must pass the same two jobs before `main` moves.

## Next exact checkpoint

**CORTAC-002 · sixty-four paths.** At the same fixed CORTAC revision, read
positions 65–128: exactly `package/fixtures/ballot.json` through
`package/wac_offline/lottery.py`. Inspect the fixture and result lineage, compare
historical and current certificate contracts, read all package tests in full,
and trace amendment, decision, governance, I/O and lottery behavior to their
schemas. Test legacy-certificate rejection, controller-independence additions,
protected-limit failure, exact denominator arithmetic and artifact behavior
from the installed package. Preserve historical outputs under their original
software versions.
