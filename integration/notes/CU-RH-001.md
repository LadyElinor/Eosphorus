# CU-RH-001 · A green shard is not the whole bridge

Codex review, 17 December 2026. Starting Eosphorus revision [`1111995`](https://github.com/LadyElinor/Eosphorus/tree/1111995b3f89a55c1595e829847e42d43d9fd23e). Sources: [Curvy at `213a740`](https://github.com/LadyElinor/Curvy/tree/213a7406d61bbf7e7caa22ab3bf8928842b76cf2), positions 1–6 inclusive; and [RH-Compression at `5fd17da`](https://github.com/LadyElinor/RH-Compression/tree/5fd17dab5b7ed0639b9a2239e7b0a8bf329fec89), positions 1–44 inclusive.

## Scope and disposition

All fifty inventoried paths were read in full. Curvy comprises `README.md`, `.gitignore`, `Curvy.lean`, `lake-manifest.json`, `lakefile.toml` and `lean-toolchain`. RH-Compression comprises its overview and build files; ten benchmark paths; the top-level checker; six Hermitian-rewrite paths; three toolchain/build pins; five matrix-rewrite paths; five reduced-reproduction paths; and fourteen upstream-check paths ending at `upstream-checks/toroidal-bundle.txt`.

Both source repositories were left unchanged. No linked source path was credited as read. The exact-pin GitHub Actions and combined-status queries returned zero records for both source commits; absence of a returned run or status is not a passing or failing source check. No public site or accessible conversation was reviewed or counted. No private material or locator was published.

A concurrent Eosphorus commit, `1111995`, arrived after EC-003 and before this branch began. Its six typed-coherence paths were reproduced locally byte-for-byte, including executable mode, and the working tree was advanced to its exact tree before any CU-RH edit. This checkpoint does not claim or alter authorship of that material.

## CU-RH-001a · Curvy refutes an explicit spectrum, not every prime geometry

Curvy's formal model assigns each prime a circle of period `log p` and first positive frequency `2π/log p`. It proves that the distinct first frequencies in every interval `(0,T)` are infinite, whereas the distinct positive ordinates of actual zeta zeros in the open critical strip up to `T` are finite. The set difference is therefore infinite. The module separately checks the Euler product for `Re(s) > 1` and bounds the mode count of every fixed finite circle set below the smooth Riemann–von Mangoldt expression eventually.

The theorem's force depends on keeping its model explicit. An Euler product indexed by primes does not imply that zeta-zero ordinates are the independent union of each factor's harmonic spectrum. The mismatch rules out that construction. It does not rule out an interacting trace formula, cancellation among local contributions, a different operator or a global cohomological model. The finite-family result uses a smooth benchmark, not the actual zero count with multiplicity. The source makes these limitations visible, and [Book III, Chapter XVI](../../book/III/16-verification-scope.md) retains them.

The Lean source contains no `sorry`, `admit` or `axiom` token. That scan has no proof value. The pinned Lean 4.36/Mathlib build could not be executed on this host and the source pin has no returned Actions or commit-status record. This checkpoint therefore records source inspection, not a fresh Curvy kernel result.

## CU-RH-001b · Component verification is useful and target-specific

RH-Compression's reduced fixtures isolate three repair classes: an ambiguous `cpt` simplifier name, two matrix reassociations and a Hermitian identity selected at the wrong normal form. The recorded outputs show the intended original failures, corrected compilation, kernel replay and the expected three Lean axioms for the reduced declarations. Separate records show successful replay of complete prerequisite modules and one cached module whose Lake input matched.

Those checks are not a complete consolidation build. Six of eleven direct project imports of `SplitKernelFormalGroupOfRationalTorsion` were replayed. The full target's project import closure contains 10,185 modules. A 100-second diagnostic attempt stopped with the target absent, 456 closure artifacts present and 9,729 absent. The earlier three-target checkpoint reported 178 completed prerequisites while all three requested `.olean` files were absent. Neither interruption provides a proof error or a successful target build.

The included receipt checker correctly treats outputs per target. A run can exit 137 after listing all three outputs, or exit zero while listing one. A listed row is still not an independently replayed artifact. Four offline checker tests passed locally, covering partial results, missing targets, altered metadata and duplicate records. The Lean fixtures and upstream artifacts were not rebuilt here.

## CU-RH-001c · Performance claims require the workload

The two cold serial records total 75.3673 seconds for separate compilation and 24.8110 seconds for the bundle, a 67.1% reduction. Independent recalculation gives 65.80% and 68.34% for the two records separately. After one proof edit, the four separate runs average 8.184425 seconds and the bundle runs 9.391025 seconds: 1.2066 seconds or 14.7426% slower for the bundle. The no-change controls rebuilt nothing.

There is no contradiction. The cold benchmark pays six process/import costs; the incremental benchmark lets five separate artifacts remain warm. The records exclude parallel project builds, native linking, kernel replay and downstream rebuilds. They warrant two observations on one host and two workloads, not a universal claim that bundling is faster or slower.

## Strongest objection and adopted boundary

Formal verification must compose. Requiring every reader to rebuild every dependency would discard one of proof assistants' central benefits. When source, toolchain, dependency inputs and artifact identity match, a completed dependency can be reused.

The objection succeeds. It does not permit a receipt to change targets. Reuse must preserve the exact invariant, and the consumer still needs its own build and replay. A nonzero larger run need not erase a valid exact-target artifact; a zero run need not supply a missing target.

Chapter XVI, the [fictional exercise](../../cases/green-shards.md), [Python model](../../verification_scope.py) and [Lean boundary](../../formal/VERIFICATION_SCOPE.md) now make that rule explicit. They neither authenticate receipts nor prove a real build. The Python model has six tests. The Lean module states five named results and eight examples about target identity, partial runs and workload reversal.

## Checks

Before branch publication, `python3 integration/progress.py` reported 933 read, zero excluded, zero blocked and 2,109 open. All 56 Eosphorus Python unit tests passed, as did `python3 inquiry.py`, `python3 council_lineage.py`, `python3 regression_gate.py`, `python3 verification_scope.py` and `git diff --check`. Four RH-Compression receipt-checker tests passed in a temporary exact-pinned copy, and independent arithmetic reproduced the benchmark percentages stated above. The temporary copy was deleted. The local host has no Lean executable, so `bash formal/check.sh` stopped with `lean: command not found`; this is not a passing Lean result.

Branch [run 168](https://github.com/LadyElinor/Eosphorus/actions/runs/50065256038) passed both jobs. The examples job passed all 56 Python tests and `inquiry.py`. The formal job installed pinned Lean 4.19.0 and compiled the complete suite, including five new named results and eight new examples while retaining the concurrent `TypedCoherence` module. The later documentation-only commit that adds this locator must pass both jobs before `main` moves.

## Open questions

- Can Curvy's exact pin be rebuilt and axiom-audited on an independent Lean 4.36 runner without changing its manifest?
- Which global operator, interaction or trace identity would be required before prime-indexed Euler factors could warrant a spectral interpretation?
- Did the three RH consolidation targets later build at a descendant revision, and if so which source changes entered their dependency closures?
- Can a public artifact receipt bind source, dependencies, output and kernel replay without trusting the producer's self-report alone?
- How should interrupted multi-target builds publish independently useful completed outputs without inviting promotion to unfinished targets?
- What cold, incremental and parallel workloads represent actual maintainer practice well enough to guide a bundling decision?

## Next checkpoint

**AT-001.** Review one related sixty-four-path batch about statements of completion and attested runtime identity: all eleven paths in [AConstellation at `84a01e2`](https://github.com/LadyElinor/AConstellation/tree/84a01e201b6fbe6aca22cc66ec959fb577de4b53), all twenty paths in [AttestAgentConlang at `a5bf324`](https://github.com/LadyElinor/AttestAgentConlang/tree/a5bf3243c8d200ac73ad195bc89b2e6c8ed86515), and TrustedRuntime positions 1–33 at [`b58677a`](https://github.com/LadyElinor/TrustedRuntime/tree/b58677aa1a46ffcaac8c7c4d5c4cd59f557425b2), exactly `README.md` through `formation/archival-note-formation-integration.md`. Inspect the gap log, adversarial attestations, canonicalization and integration-status records before any runtime implementation. Test whether “done”, “signed”, “validated” and “integrated” bind the same artifact, identity, authority and dependency state. Keep all three repository denominators separate.
