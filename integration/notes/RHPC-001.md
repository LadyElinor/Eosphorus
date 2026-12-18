# RHPC-001 · a closed interval is not the future

**Checkpoint:** 18 December 2026  
**Starting Eosphorus `main`:** [`57e943a`](https://github.com/LadyElinor/Eosphorus/commit/57e943a85a77818acf57f60a0ec44771933a464e)  
**Public source paths fully read:** 50  
**Linked versions, public sites and accessible conversations reviewed here:** 0 / 0 / 0

## Exact public scope

This checkpoint closes the complete 50-path default-branch inventory of
[RH-Prime-Centers at `d79d0b2`](https://github.com/LadyElinor/RH-Prime-Centers/tree/d79d0b207acba2bbc32e9730971fc88bcb57f161),
tree `bbcdf8ae39a7d75955905263863d965563d34fa0`: positions **1–50**,
416,534 bytes. Every path was read in full. Both PDFs were also rendered page
by page and visually inspected. No partially read path receives credit.

The exact inventory locators are:

1. `README.md`
2. `.gitignore`
3. `CITATION.cff`
4. `CREDITS.md`
5. `extension/README.md`
6. `extension/certificate.csv`
7. `extension/check_interior.cpp`
8. `extension/checkpoint-loss.csv`
9. `extension/checkpoint_loss.hpp`
10. `extension/discovery.txt`
11. `extension/recount_loss.py`
12. `extension/run.py`
13. `extension/scan.cpp`
14. `extension/verify.cpp`
15. `formal/Core3Adapter.lean`
16. `formal/README.md`
17. `formal/Replay.lean`
18. `formal/TentTransfer.lean`
19. `formal/WindowCertificate.lean`
20. `formal/core3/BiasFormula.lean`
21. `formal/core3/DiscreteTent.lean`
22. `formal/core3/HigherPowers.lean`
23. `formal/core3/OrdinaryFormula.lean`
24. `formal/core3/PinnedFormula.lean`
25. `formal/core3/README.md`
26. `formal/core3/SquareBias.lean`
27. `formal/core3/SquareKernel.lean`
28. `formal/core3/check_discrete.py`
29. `formal/core3/check_square_bias.py`
30. `formal/core3/lake-manifest.json`
31. `formal/core3/lakefile.toml`
32. `formal/core3/lean-toolchain`
33. `formal/core3/square-sources.json`
34. `formal/core3/verify.py`
35. `formal/lake-manifest.json`
36. `formal/lakefile.toml`
37. `formal/lean-toolchain`
38. `initial/certificate.json`
39. `initial/verify.py`
40. `notes/Prime_Window_Extension.pdf`
41. `notes/Prime_Window_Note.pdf`
42. `notes/certify_core3_spectrum.py`
43. `notes/check_core3_window.py`
44. `notes/check_quartic_anchors.py`
45. `notes/check_quartic_chords.py`
46. `notes/checkpoint-loss.md`
47. `notes/core3-window-roadmap.md`
48. `notes/critical-line-budget.md`
49. `notes/quartic-anchor-margin.md`
50. `notes/quartic-chords.md`

The two rendered artifacts were `Prime_Window_Extension.pdf`, three pages,
SHA-256 `a7ed5081459983ca8d4cb32cf879bba8bdeff59c0d39e60d5b906fc4cd2cf818`,
and `Prime_Window_Note.pdf`, four pages, SHA-256
`f0fe8d9617285e3e32b0d14f8f1d1e08091b798a12302e2d6b6915338c66a30a`.
These digests identify the inspected bytes; they do not authenticate authorship
or correctness.

## Separate versions, releases, sites and conversations

A fresh read-only branch query found one nondefault branch,
`formal/quartic-chord-interpolation` at
`014ce1eb3efc40e2335497e4e25eb9ad5ccabb0d`. It is a separate version: no
path on it was inspected or counted here. The remote exposed no tags. A fresh
Releases query returned no Releases. The exact source commit has no attached
GitHub Actions run or commit status.

The source-linked public site was not accessible through the available public
retrieval path, so it was not inspected or counted. A linked accessible
conversation remains known outside the repository snapshot; it was not
inspected or counted, and no private conversation locator is published. Later
versions, sites and conversations must not be projected backward onto this
pin.

## What the finite certificates establish

The first certificate is a small exact integer check. The extension certificate
does more than test endpoints or a sample grid: it partitions the declared
finite range at changes of slope, checks the normalized affine pieces and
considers possible interior minima. Its synthetic interior regression is a
useful falsifier because both endpoints can pass while the middle fails. Under
the program's stated arithmetic model, the retained certificate therefore
covers the whole declared finite interval, not merely its rows.

The source also supplies a finite-spectrum route. Its grid-to-continuum theorem
requires an explicit curvature allowance, and the supplied scripts compute
the finite inputs used by the adapter. This is a second illustration of the
same boundary: a grid can support a continuum result when a warranted bridge
covers the gaps. Grid density alone is not that bridge.

Neither route proves recurrence. The repository's larger strategy requires
qualifying windows arbitrarily far out, or a separately stated signed estimate
over arbitrarily late windows. Those are identified as open. Complete coverage
of one bounded interval is compatible with opposite later histories.

The checkpoint-loss study preserves another distinction. A conservative rule
that charges every downward move exhausts the starting margin even while later
recoveries keep the actual finite-range deficit positive. Intermediate
checkpoints produce five finite blocks on the largest retained window. The
source correctly does not promote that observed number into a uniform bound at
all later scales. Failure of one sufficient proof budget is not failure of the
property, and a finite repair is not a recurrence theorem.

## The strongest countermodel and its limit

The quartic-anchor analysis constructs a modified weight system that preserves
the local short-interval estimates used by a proposed interpolation while
forcing the undesired late behavior. The modification breaks a deeper
prime-power identity. It therefore defeats the inference from those local
estimates alone; it is not a counterexample to the real prime statement. This
qualification is part of the result, not a footnote to discard.

The source formalization similarly has a scope boundary. The pinned core
imports upstream analytic material and reports the axioms used by the named
downstream theorems. Its README also records two admitted preliminary Fourier
lemmas elsewhere in the upstream PNT development. A clean axiom report for the
named compiled result and the existence of admitted preliminary work are
different facts; neither should be silently substituted for the other.

## Independent reproduction at the pin

The source checkout remained clean at the exact revision. The following
read-only or disposable replays passed:

- `initial/verify.py --check initial/certificate.json` reproduced the initial
  exact certificate.
- `extension/run.py --check extension/certificate.csv` reproduced all six
  extension rows, including the continuum check.
- `extension/run.py --loss --check extension/checkpoint-loss.csv` reproduced
  all eleven retained loss rows; `extension/recount_loss.py` independently
  reproduced the three selected recounts.
- `formal/core3/check_discrete.py` checked 257 rational scales, and
  `formal/core3/check_square_bias.py` matched the retained values.
- `notes/check_quartic_anchors.py` reproduced a minimum square margin of
  `233865/1000000` at `k = 23` and ordinary deficit `217468/1000000` at
  `k = 6`.
- `notes/check_quartic_chords.py` checked the range 1,296–1,679,616 across 30
  cells and 228,620 vertices, reporting retained anchor margin `2174/10000`
  and departure margin `1016/10000`.
- `notes/check_core3_window.py` reproduced the retained finite window values.
- In a temporary environment with `python-flint 0.9.0`,
  `certify_core3_spectrum.py --lean-inputs` reproduced finite budgets
  `0.300083` with margin `0.185198` at 42 and `0.273584` with margin
  `0.211697` at 512. It also reproduced the three interval enclosures and Lean
  integer inputs for `Y = 32, 64, 128`.

These runs reproduce consequences of the inspected code and retained inputs.
They do not independently prove the analytic premises or the open signed
estimate. The source's two pinned Lean projects target different toolchains and
dependency graphs; their complete builds were not reproduced locally in this
checkpoint, and the pin has no hosted CI receipt to substitute for that absent
run. No source repository was modified.

## Warranted Eosphorus integration

[Book III, Chapter XXII](../../book/III/22-bounded-certificate.md) now keeps
point checks, interior coverage and recurrence as three questions. The
[fictional exercise](../../cases/last-window.md) gives a public committee the
same correction without importing a mathematical claim. A new proverb reads:
“A closed interval can be complete without being the future.”

The [Python model](../../bounded_claim.py) binds revision, range, complete
interior coverage, replay and recorded assumptions, rejects a reversed range
and cannot promote its bounded certificate to a recurring claim. The
[Lean model](../../formal/BOUNDED_CLAIM.md) proves subinterval transfer,
recovers the three required fields and constructs two finite-prefix-compatible
histories with opposite recurrence. A second countermodel gives equal passing
endpoints with an opposite middle. These are logical countermodels, not claims
about primes, rivers or institutions.

Implementation commit
[`b08ec28`](https://github.com/LadyElinor/Eosphorus/commit/b08ec283699ae2c1a675c9e0b47569ef968ea2e3)
is exactly one commit and thirteen intended paths ahead of the matching
starting SHA. Locally, all 237 Python tests, the inquiry,
corroboration-scope, telemetry-bound and bounded-claim examples, bytecode
compilation and `git diff --check` passed. The complete pinned Lean 4.19 suite
also passed with warnings treated as errors and no `sorryAx`; the new
subinterval and required-field results use no axioms, while the recurrence and
finite endpoint countermodels report only `propext`. Hosted branch [run
306](https://github.com/LadyElinor/Eosphorus/actions/runs/50386030743) verifies
the implementation before this record is eligible to move `main`. This
record-only update must pass the same jobs separately.

## Strongest objections and limits

- An exact finite certificate can be a substantial unconditional theorem on
  its range. Refusing recurrence promotion does not diminish that result.
- “All positions checked” is a supplied field in the Eosphorus models. The
  models do not inspect a verifier, authenticate a revision or prove that a
  continuum bridge's premises hold.
- A valid external interpolation or recurrence theorem may supply a missing
  bridge. The conclusion then depends on that theorem's exact statement,
  version and assumptions; the finite computation does not become its proof.
- The modified-weight countermodel abandons a deeper arithmetic identity. It
  blocks one local-estimate inference, not the real prime claim.
- The numerical replays agree with retained outputs under the observed
  environment. Agreement is not independent mathematical review, formal proof
  of the Python or C++ programs or evidence about future scales.
- Lean checks consequences of encoded premises. It does not certify that a
  prose theorem, numerical input or public decision was encoded faithfully.
- The public source closure is complete only for the fixed 50-path inventory.
  It makes no completeness claim across unknown archives, later branches,
  inaccessible sites or unreviewed conversations.

## Unresolved questions

1. Can the remaining signed late-window estimate be proved from the full
   arithmetic structure rather than local prime-count estimates alone?
2. Can any recurrence route provide explicit, independently checked hypotheses
   and a machine-verifiable transfer from one qualifying window to another?
3. Can the core3 numerical inputs and their interval rounding be imported into
   one end-to-end formal artifact rather than passed through generated
   constants?
4. Can the two source Lean projects be rebuilt at their pinned toolchains in a
   clean environment, with the complete transitive axiom surface retained?
5. Which independent mathematical reviewer can assess the analytic reductions,
   the countermodel's preserved premises and the meaning of the numerical
   margins?
6. For civic use, who owns the next observation, what reopens the conclusion
   and how is a finite warrant prevented from becoming a permanent policy by
   inertia?
7. How should a public receipt distinguish a failed sufficient method from a
   demonstrated failure of the underlying property without confusing readers?

Independent human validation remains necessary for the analytic mathematics,
the adequacy of the formal encodings and any institutional use of the chapter's
rule.

## Next checkpoint

**RFL-001 · close the sixteen-path snapshot.** After this ledger row,
`integration/progress.py` reports **2,814 read, zero excluded, zero blocked and
228 open** paths across the unchanged 31 snapshots and 3,042 paths. Its exact
next selection is all **16 paths** in RegimeFrontierLab at fixed revision
`4ec33646dbfe930093f48d4da73b1f77f3131323`: `README.md`, `.gitignore`,
`CONTRIBUTING.md`, `HISTORY.md`, `LICENSE`, `data/demo/demo_corpus.txt`,
`docs/Frontier_Regime_Hypothesis_v1.md`, the five CSV result artifacts under
`results/e1/` and `results/e2/`, the three follow-up scripts, and
`src/sim_memetic_gelation.py`.

Read every path fully and reproduce the scripts without projecting simulation
regimes, fitted frontiers or confidence intervals into empirical social facts.
Test whether declared plan comparisons bind the actual parameters and output
artifacts, preserve contrary or null regimes, and distinguish a finite
simulation from recurrence or field validation. Keep versions, releases,
public sites and accessible conversations on separate denominators.
