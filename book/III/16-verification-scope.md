# XVI · Which green result travels?

The depot engineer brought three green cards to the council.

The first said that one bridge bolt had passed its load test. The second said that the drawing used the right edition of the steel table. The third named the rebuilt night route, but its box was empty.

“Three greens,” said the chair. “The route is verified.”

Mara turned the cards over. “Which one names the route?”

## Verification is indexed, not contagious

A useful verification receipt answers a question of the form: **which claim, at which revision, under which inputs, passed which check?** A result can be completely sound and still fail to answer the next question.

| Record | What it can warrant |
| --- | --- |
| Source identity | The bytes and revision that were considered. |
| Build result | Whether a named target elaborated under the recorded dependencies. |
| Kernel replay | Whether the named compiled declarations were accepted in that imported environment. |
| Axiom report | Which admitted principles the named declaration depends on. |
| Semantic correspondence | Whether the formal target expresses the proposition a reader intends to rely on. |
| Operational warrant | Whether anyone may act on that proposition here and now. |

These records can support one another. They do not collapse. A replayed dependency is not a replay of every importer. A hash binds bytes; it does not establish their origin or meaning. A failed or interrupted multi-target build can preserve a valid completed output without establishing the unfinished targets. A timeout is neither a theorem nor a refutation.

## What Curvy establishes

The pinned Curvy module gives a clean formal objection to one explicit spectral picture. Assign every prime `p` a unit-speed circle of period `log p`. Its first positive frequency is `2π / log p`. Below every positive height there are infinitely many distinct such first frequencies, while compactness gives only finitely many distinct positive ordinates of actual zeta zeros in the open critical strip up to that height. Infinitely many proposed first frequencies therefore fail to be zeta-zero ordinates.

This is a real theorem about the stated model, not a numerical fit. The same module also checks the Euler product factorization for `Re(s) > 1` and proves that every fixed finite collection of circles has a harmonic count eventually below the smooth Riemann–von Mangoldt benchmark, even after a fixed nonnegative rescaling.

The boundary is decisive. An Euler product written as one factor per prime does not by itself say that the zeta zeros are the union of spectra of independent prime circles. The formal mismatch defeats that independent-circle spectrum; it does not defeat trace-formula programs with interaction, cancellation, different operators or a global cohomological construction. The finite-circle theorem compares with a smooth expression, not the actual zero-counting function with multiplicity. Curvy neither proves nor disproves the Riemann hypothesis, constructs the desired operator, or supplies an arithmetic curve.

The exact Curvy revision exposes no GitHub Actions run or commit status. The inspected Lean source contains no admission keyword, but a text scan is not a kernel check. Its pinned Lean 4.36 and Mathlib build was not rerun in this environment. The formal claims therefore remain source-inspected and externally reproducible, with execution here unresolved.

## What RH-Compression establishes

RH-Compression is unusually careful about scope. Its reduced fixtures reproduce three kinds of source repair: one ambiguous `cpt` simplifier name, two missing matrix reassociations and one Hermitian-form rewrite that selected an expanded identity instead of the named standard form. Recorded Lean 4.36 outputs show the original local failures, successful repaired builds, kernel replays and the three reported Lean axioms. These are meaningful checks of the reduced statements.

The build records deliberately stop short of a complete consolidation claim. Six of eleven direct project imports of `SplitKernelFormalGroupOfRationalTorsion` were built and replayed. The full target has 10,185 project modules in its import closure. A 100-second diagnostic run stopped with the target absent and 9,729 closure artifacts still absent. In the earlier three-target checkpoint, 178 prerequisites had completed while none of the three requested outputs existed. Separate modules defining the competing closed point and other prerequisites were replayed; that does not transfer to the final target or its two downstream importers.

The benchmark supplies another useful reversal. Across four cold serial comparisons, the bundle used about 67.1% less summed compiler time than six separate processes. After one proof edit, the separate layout averaged 8.18 seconds and the bundle 9.39 seconds—about 14.7% slower. These are compatible results for different workloads, not a contradiction and not a universal verdict about consolidation. Parallel builds, full downstream rebuilds, other bundles and other hosts remain outside the measurements.

The included receipt checker also preserves a subtle point: a producer run with nonzero exit status can still list all three named outputs, while a successful run can omit two. The records must be judged per target. A listed digest still needs the artifact and independent kernel replay. Four offline checker tests passed here, and the published timing arithmetic was independently recalculated. The Lean repairs and upstream artifacts were not rebuilt here. The exact RH-Compression revision likewise exposes no GitHub Actions run or commit status.

## The strongest objection

Modular proof engineering depends on results travelling. If every consumer rebuilt the world, formal verification would be unusable. A verified dependency should be reusable when its source, inputs, toolchain and artifact are the same.

That objection is correct. The answer is not distrust of composition. It is typed composition: carry the exact target and dependency identity forward, let a matching consumer accept the artifact, and still run the final target's own build and replay. Reuse is warranted transfer under stated invariants, not a contagious green label.

The [green-shards exercise](../../cases/green-shards.md) makes the target mismatch visible. Its [executable model](../../verification_scope.py) accepts exact receipts per target even when a larger run later exits nonzero, and rejects a replay for the wrong target or revision. The [Lean results](../../formal/VERIFICATION_SCOPE.md) prove those narrow distinctions and exhibit the measured workload reversal. None authenticates a real receipt.

## Proposed article: named-target verification

When an institution relies on a computational or formal check, its public or reviewable record should name:

1. the proposition or operational claim at issue;
2. the source revision, target and decisive inputs;
3. the artifact identity and check actually performed;
4. the dependencies reused and the invariant that permits reuse;
5. every required target not completed, including interrupted or skipped work;
6. the semantic and institutional questions left outside the checker; and
7. the owner and trigger for reopening the result.

Partial success should remain available for the claim it actually checks. It should not be promoted to a larger target, and partial failure should not erase a completed, independently replayable artifact.

> A green shard may be sound. It is not the whole bridge.

[Try the three cards](../../cases/green-shards.md) · [Formal boundary](../../formal/VERIFICATION_SCOPE.md) · [A printed mismatch is not a gate](14-council-warrant.md)
