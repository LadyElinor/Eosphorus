# A local gate is not physical confirmation

`ResearchPromotion.lean` gives a supplied probe receipt a revision, scope,
metric, comparator and five Boolean conditions. `InternalPromotion` binds the
first four and requires frozen inputs and all required gates to have passed.
`PhysicalSupport` adds supplied model-validity, empirical-observation and
independent-replication conditions.

Six named results show that the stronger predicate contains the internal gate
and model-validity condition, that a scope mismatch or failed required gate
blocks internal promotion, and that internal promotion can coexist both with a
lack of physical support and with a failed model-validity condition. Nine
worked examples exercise revision-matched, scope-mismatched, metric-mismatched,
failed-gate and fully supplied cases.

From `formal/`, run:

```sh
lean -DwarningAsError=true ResearchPromotion.lean
lean -DwarningAsError=true ResearchPromotionCases.lean
```

Every field is supplied and unauthenticated. The model does not define a good
metric, decide whether a comparator is scientifically appropriate, establish
that an observation occurred, or show that a replication is independent. Even
`PhysicalSupport` names necessary distinctions for this exercise, not a
complete or sufficient standard for physical truth.
