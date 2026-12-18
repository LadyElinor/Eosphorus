# Conformance is not independent validation

`ValidationWarrant.lean` models four supplied fields: whether a declared rubric
conformed, whether the evidence was bound to the evaluation, whether review was
independent and whether the proposed use fits the reviewed scope. The deliberately
strict `WarrantedForUse` predicate requires all four.

Two existential results construct a clean internal evaluation without the local
warrant and two evaluations with the same conformance state but opposite warrant
states. Two implications expose independent review as a necessary premise of this
predicate and show that a supplied scope mismatch blocks it. Six examples exercise
the boundary.

From `formal/`, run:

```sh
lean -DwarningAsError=true ValidationWarrant.lean
lean -DwarningAsError=true ValidationWarrantCases.lean
```

The model does not prove that an evaluator is independent, authenticate evidence,
judge the adequacy of a rubric or make an ethical decision. Independent review is
not always required for an internal conformance test, and it is never sufficient
for moral truth. The theorem says only that conformance cannot silently supply the
additional premises of the proposed local warrant.
