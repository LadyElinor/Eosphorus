# CORTAC-002 · the old green card

**Checkpoint:** 17 December 2026

**Starting Eosphorus `main`:** `69af5b655418bbe7fe5a20bcb1183cb05e03a93e`

**Public source paths fully read:** 64

**Linked versions, public sites and accessible conversations reviewed here:** 0 / 0 / 0

## Exact public scope

| Source | Fixed revision | Inventory positions | Exact path locator |
| --- | --- | --- | --- |
| CORTAC | [`9eb2a148892690dfdb107aab373b6d7895421eb9`](https://github.com/LadyElinor/CORTAC/tree/9eb2a148892690dfdb107aab373b6d7895421eb9) | 65–128 | `package/fixtures/ballot.json` through `package/wac_offline/lottery.py` |

The detached source checkout matched tree
`f8cdfd927c90386686a5d7501bfaa0c358a9d41f` and remained clean. All 64 paths,
629,003 bytes in the pinned tree, were read in full. JSON was decoded with
duplicate-key rejection and traversed recursively; repetitive roster fixtures
were compared structurally with the feasible baseline; the eighteen-page
charter extraction was read through line 737; every package test and each
covered implementation module was read. Automated comparisons assisted the
review but did not earn reading credit by themselves. Reproduction used a
disposable archive copy, leaving the source repository untouched.

## Reproduction receipts

The host supplied Python 3.12.16.

- `PYTHONPATH=package python3 -m unittest discover -s package/tests -v` passed
  all 489 package tests in 6.304 seconds in the disposable copy. An initial
  invocation without `PYTHONPATH=package` could not import all eighteen test
  modules; that was an invocation error, not a source-test result.
- A fresh v0.2.2 wheel installed outside the checkout with 28 members. The
  installed profile returned `SYNTHETICALLY_SATISFIED`, its verifier returned
  `SYNTHETIC_WITNESS_VALID`, and its frozen-vote path completed from
  site-packages rather than the source tree.
- The CORTAC-001 wheel had SHA-256
  `ff7fa500718040759d5e45702936e347b624d4fc468cb11f6c2c8015b7e61a2e`.
  This fresh wheel had SHA-256
  `e7d8907f0f505e6cc018692448f696df570591b14d23997e6c0b8e3b6ed19681`.
  Their 28 member names and every member byte matched. Only ZIP timestamps on
  six `.dist-info` members differed. The build also emitted setuptools license
  metadata deprecation warnings; it did not fail.
- The current verifier accepted the exact v2 assignment fixture. It rejected
  the preserved v1 feasible report for unsupported software and format,
  mismatched field set and absent current controller-closure, cross-check,
  evidence-kind, search-method, status and supported-addition contracts.
- Positive and negative probes confirmed that either `FAIL` or `UNKNOWN` on a
  protected assessment blocks structural passage. With five frozen domains,
  four yes votes met the exact three-quarters threshold and three did not; the
  denominator remained five. Exact thirds summed to one. The generated lottery
  roll and zero-seed output exactly matched the preserved v2 files.

These are software receipts under supplied fixtures. They do not authenticate
the roster, assessments, weights, nominations, controllers, clocks or random
seed and do not establish an appointment, public draw or constitutional act.

## Findings and retained objections

### CORTAC-002a · current refusal and historical retention can agree

The current verifier properly refuses older reports whose contract lacks
fields now required at the action boundary. The preserved v1 reports remain
useful evidence of what the older software recorded. Changing their label to
v2 would hide which checks actually ran; deleting them would turn a current
compatibility decision into loss of the historical record.

The strongest objection is that retention could be mistaken for endorsement.
It must not be. Historical reviewability requires retention, the identified old
decoder, provenance and custody. Even then it does not establish the report's
truth, revive authority or permit current action.

**Disposition:** add separate predicates for exact current acceptance and
historical reviewability; forbid promotion by relabeling; preserve old bytes
and their limitations.

### CORTAC-002b · equal payload members do not identify an archive

The two wheel builds show a concrete split between payload-member equality and
archive-byte equality. For a question about installed Python behavior, matching
member names and bytes can be the relevant comparison. For an exact signed
release, archive digest or byte-reproducibility claim, it is insufficient.

The strongest objection is that the difference has a mundane explanation:
timestamps in package metadata. That explanation narrows the observed cause;
it does not make the two byte sequences equal. The required identity must be
chosen from the claim being warranted.

**Disposition:** record both identities and never report payload comparison as
an exact artifact or reproducible-build result.

### CORTAC-002c · arithmetic and replay do not supply the electorate

The frozen-vote implementation uses exact fractions, counts every frozen domain
in the denominator and treats protected-limit failure or uncertainty as a
blocker. The seeded lottery is exactly replayable and chooses uniformly among
the domains eligible at each step. It does not choose uniformly over complete
assignments, create public randomness, validate nominations or prove controller
independence. Supplied decision and protected-limit records are structurally
checked but not substantively verified.

**Disposition:** retain the exact arithmetic and fail-closed boundaries. Keep
roster truth, controller reality, public randomness, chronology and appointment
authority open.

### CORTAC-002d · an incomplete search is not an impossibility proof

The bounded-search fixture uses the feasible input with a zero-node limit and
returns `SEARCH_INCOMPLETE`, not infeasible. The negative fixtures separately
encode clone insufficiency, reviewer shortage, same-controller appeals and an
unknown protected dimension. A joint-backtracking fixture adds an epistemic
candidate in the reserved appeal domain. These are useful counterexamples to
collapsing exhaustion, construction and impossibility.

**Disposition:** preserve status and search-bound fields with any result. Do
not infer infeasibility from a budget-exhausted search.

## Warranted integration

[Book III, Chapter XII](../../book/III/12-receipt.md) now distinguishes the
current gate, historical decoder and explicit migration. The invented
[old-green-card exercise](../../cases/old-green-card.md) asks which identity and
predicate the claim needs. `contract_lineage.py` provides matching structural
predicates and tests legacy refusal, decoder loss, relabeling, retention and
equal-payload/different-archive cases.

`formal/ContractLineage.lean` proves that current acceptance carries the exact
contract version and matching verifier, historical review needs retention,
equal payload identifiers need not identify archive bytes, a retained legacy
record can be historically readable without being current, relabeling does not
promote it, and the exact positive receipt passes. The identifiers and decoder
set are supplied. The model proves no hash property, source authenticity,
decoder correctness, historical truth, migration safety or authority.

## Open questions

- Which byte-level custody record and decoder archive would make a v1 result
  independently reviewable without presenting it as current?
- Should CORTAC's release policy require reproducible archive bytes, normalized
  payload members, or both, and which signing boundary would enforce that rule?
- What explicit migration record would identify every default, discarded field
  and newly inferred claim when translating an old certificate?
- Who authenticates the frozen voter roll, domain weights, protected assessments,
  nominations and controller relations before exact arithmetic becomes useful?
- What public randomness ceremony and transcript would let another party
  reproduce the draw without letting a seed chooser search for a preferred one?
- Can the remaining OPR, OPS, runner, triage, sandbox and verification paths
  substantiate stronger durability or execution claims than the modules read so
  far, or do they preserve the same supplied-input boundary?

Independent human validation remains necessary for archive custody, decoder
semantics, migration loss, release-signing policy, voter and controller
authenticity, protected-limit adequacy, randomness, legal authority and the
substantive justice of any decision.

## Eosphorus validation

`integration/progress.py` accepted the range and reported 31 snapshots, 3,042
paths, 1,343 read, zero excluded, zero blocked and 1,699 open. The local unit
suite passed all 99 tests; `inquiry.py`, Python compilation and
`git diff --check` completed successfully. Lean is not installed in this
workspace, so `formal/check.sh` stopped at `lean: command not found`; no local
proof result is claimed. The branch-hosted Lean job must supply that check
before `main` moves.

The first hosted candidate exposed an elaboration error in the legacy Lean
example: `decide` did not synthesize a decision procedure after the contract
predicates were unfolded. [Run 195](https://github.com/LadyElinor/Eosphorus/actions/runs/50164863918)
therefore failed the formal job while its examples job passed. The proof was
made explicit with `simp`; no proposition or contract field changed.

Branch [run 196](https://github.com/LadyElinor/Eosphorus/actions/runs/50165222049)
then checked out exact corrected commit
`00cc164de43fd0f6b593e6971b1f3f8a5989f045` and passed both jobs. The examples
job ran all 99 tests and the direct examples. The formal job installed Lean
4.19.0, compiled the full suite with warnings as errors, printed the axiom
dependencies of all seven new results and found no `sorryAx`. GitHub's
comparison against the recorded starting revision showed two commits, no
divergence and exactly the fourteen intended paths. This later note-only commit
must pass the same two jobs before `main` moves.

After that guarded move, a tree-mode audit found that the Git-object upload had
preserved `formal/check.sh` bytes but changed its executable mode from `100755`
to `100644`. The mode-only correction restored `100755`; branch
[run 199](https://github.com/LadyElinor/Eosphorus/actions/runs/50166258325)
passed both jobs. This final note-only commit must pass them again before a
second matching-lease fast-forward. The correction changes no source text or
argument.

## Next exact checkpoint

**CORTAC-003 · final fifty-seven paths.** At the same fixed CORTAC revision,
read positions 129–185: exactly `package/wac_offline/opr_fixtures_v1.py`
through `verification/witness_check.json`. Trace OPR, OPS, runner and triage
behavior through fixtures, records, scripts and provenance. Compare the
sandbox's frozen source reference with the packaged implementation and
reconcile every verification summary with current stages. Close the CORTAC
denominator while preserving the distinction between structural acceptance,
truth, authority and observed deployment.
