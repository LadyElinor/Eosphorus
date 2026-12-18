# A label is not an intervention

`ParameterBinding.lean` separates an applied parameter from a scale printed in
a report. `Honest` checks the small transition represented by the record.
`ParameterContrast` holds revision and modeled input fixed and requires both
the applied value and output to differ. `LabelOnlyChange` instead changes the
report scale while preserving the applied value and output.

Five named results prove that a label-only change blocks the modeled contrast;
that a contrast requires applied-value and output changes; that different
labels can accompany the same honest behavior; and that an applied change can
form a matched contrast. Nine worked examples cover the equal behavior,
applied change, changed revision and changed-input boundaries.

From `formal/`, run:

```sh
lean -DwarningAsError=true ParameterBinding.lean
lean -DwarningAsError=true ParameterBindingCases.lean
```

The model does not establish that a parameter is scientifically meaningful,
that an output measures the intended object, or that a matched difference is
causal outside the fields represented here. It supplies a necessary audit
question: did the value named as the treatment actually enter the transition?
