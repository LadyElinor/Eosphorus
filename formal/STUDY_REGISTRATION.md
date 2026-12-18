# A ready protocol is not yet a registered result

[Book III reading](../book/III/12-receipt.md#a-seal-is-an-act) · [Lean
claims](StudyRegistration.lean) · [Worked examples](StudyRegistrationCases.lean)

`StudyRegistration.lean` keeps four supplied states apart: a protocol prepared
for registration, an externally timestamped registration with a bound
identifier, an executed real-model matrix whose expected cells all appear in
the ledger, and a result with a finalized analysis. A non-completed cell can
close the denominator when it is retained; a silently missing one cannot.

Six results establish necessary implications and counterexamples. Result
readiness requires registration and analysis. Zero real-model calls block the
execution predicate. A retained non-completion can contribute to ledger
closure. Finally, explicit receipts show that readiness does not entail
registration and registration does not entail execution.

From `formal/`, run:

```sh
lean -DwarningAsError=true StudyRegistration.lean
lean -DwarningAsError=true StudyRegistrationCases.lean
```

All fields are supplied and unauthenticated. The model does not prove that an
external timestamp exists, that a registration predates exposure to results,
that a provider made a call, that a failure classification is correct, or that
the registered analysis is scientifically adequate. The positive predicate is
a narrow bookkeeping boundary, not a sufficient criterion for truth.
