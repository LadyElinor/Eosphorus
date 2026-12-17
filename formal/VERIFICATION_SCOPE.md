# Verification is indexed by target and workload

`VerificationScope.lean` gives a supplied target receipt six fields: revision,
target, input fingerprint, artifact digest, build status and replay status.
`Verifies` requires exact equality on the first four plus both Boolean checks.
One theorem constructs an exact receipt; mismatch theorems block a different
target or artifact; and a counterexample keeps a valid dependency receipt while
rejecting its consumer.

`Run` keeps a global process exit code beside individual receipts. `failed_run_can_contain_verified_target` constructs a nonzero run with one supplied exact-target receipt. It does not say that an interrupted compiler really produced a sound artifact. It preserves the logical boundary: a global failure does not entail that every individually checked output is absent or invalid.

`StudyReceipt` separately binds revision, workload and evaluator material. Its
small `WarrantedStudy` predicate additionally requires supplied declarations
that inputs were frozen, evaluator material was withheld, observations were
executed and the comparator was matched. One theorem constructs the exact
positive case. Two counterexamples keep exact bindings while respectively
exposing the evaluator material and leaving the observations unexecuted. Thus
artifact integrity does not entail blinding, and a complete plan does not entail
an observation.

The final theorem uses the rounded timing figures from the inspected benchmark as natural-number examples. A cold workload has bundle time 620 and separate time 1,884; the incremental workload has bundle time 939 and separate time 818. Thus `BundleFaster` holds in one supplied workload and not the other. No statistical or universal performance conclusion follows.

`VerificationScopeCases.lean` checks twelve concrete examples. From `formal/`, run:

```sh
lean -DwarningAsError=true VerificationScope.lean
lean -DwarningAsError=true VerificationScopeCases.lean
```

The model compares supplied artifact identifiers; it does not calculate a hash,
authenticate a producer, enforce evaluator access, execute observations, judge
the comparator, calculate dependency closure, establish semantic correspondence
or authorize deployment. All receipt fields and timings are premises. The
results formalize scope discipline, not the validity of a real build or study.
