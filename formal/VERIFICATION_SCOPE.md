# Verification is indexed by target and workload

`VerificationScope.lean` gives a supplied receipt four fields: revision, target, build status and replay status. `Verifies` requires the exact requested revision and target plus both Boolean checks. One theorem constructs an exact receipt; a second shows that a target mismatch blocks the predicate; and a counterexample keeps a valid dependency receipt while rejecting its consumer.

`Run` keeps a global process exit code beside individual receipts. `failed_run_can_contain_verified_target` constructs a nonzero run with one supplied exact-target receipt. It does not say that an interrupted compiler really produced a sound artifact. It preserves the logical boundary: a global failure does not entail that every individually checked output is absent or invalid.

The final theorem uses the rounded timing figures from the inspected benchmark as natural-number examples. A cold workload has bundle time 620 and separate time 1,884; the incremental workload has bundle time 939 and separate time 818. Thus `BundleFaster` holds in one supplied workload and not the other. No statistical or universal performance conclusion follows.

`VerificationScopeCases.lean` checks eight concrete examples. From `formal/`, run:

```sh
lean -DwarningAsError=true VerificationScope.lean
lean -DwarningAsError=true VerificationScopeCases.lean
```

The model does not hash an artifact, authenticate a producer, calculate dependency closure, run Lean, inspect axioms, establish semantic correspondence or authorize deployment. All receipt fields and timings are premises. The results formalize scope discipline, not the Riemann hypothesis or any claim about a real build.
