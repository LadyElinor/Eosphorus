# Conformance is not independent validation

`ValidationWarrant.lean` models four supplied fields: whether a declared rubric
conformed, whether the evidence was bound to the evaluation, whether review was
independent and whether the proposed use fits the reviewed scope. The deliberately
strict `WarrantedForUse` predicate requires all four.

Two existential results construct a clean internal evaluation without the local
warrant and two evaluations with the same conformance state but opposite warrant
states. Two implications expose independent review as a necessary premise of this
predicate and show that a supplied scope mismatch blocks it.

The module also keeps a declared control population separate from the controls
that a gate actually counted. `two_hits_fail_original_six_control_gate` checks
the original two-of-six result against a five-hit requirement.
`narrowed_gate_can_report_pass_without_warrant` shows that the same two hits can
produce a reported pass after the denominator and threshold are reduced to two,
while failing the preserved-population warrant.
`full_control_population_can_clear_gate` supplies the positive boundary. Ten
examples exercise the combined distinctions.

From `formal/`, run:

```sh
lean -DwarningAsError=true ValidationWarrant.lean
lean -DwarningAsError=true ValidationWarrantCases.lean
```

The model does not prove that an evaluator is independent, authenticate evidence,
judge the adequacy of a rubric or make an ethical decision. It takes expected
control identities, counts and thresholds as supplied. It does not prove that
the original population or threshold was scientifically adequate. Independent
review is not always required for an internal conformance test, and it is never
sufficient for moral truth. The results say only that conformance and a pass on
a narrowed denominator cannot silently supply the additional premises of the
proposed local warrant.
