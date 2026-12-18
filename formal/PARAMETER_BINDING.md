# A label is not an intervention

`ParameterBinding.lean` separates an applied parameter from a scale printed in
a report. `Honest` checks the small transition represented by the record.
`ParameterContrast` holds revision and modeled input fixed and requires both
the applied value and output to differ. `LabelOnlyChange` instead changes the
report scale while preserving the applied value and output.

`ReceiptRun` adds a declared parameter and an opaque receipt identifier.
`ReceiptContrast` can hold when both change. `BehaviorContrast` separately
requires the applied parameter and output to change. The receipt identifier is
supplied: the model neither calculates nor authenticates a digest.

Seven named results prove that a label-only change blocks the modeled contrast;
that a contrast requires applied-value and output changes; that different
labels can accompany the same honest behavior; and that an applied change can
form a matched contrast. The two additional results show that a receipt-only
change blocks the modeled behavior contrast and construct different declared
values and receipt identifiers with equal applied values and outputs. Fourteen
worked examples cover the equal behavior, applied change, changed revision,
changed-input and receipt-only boundaries.

From `formal/`, run:

```sh
lean -DwarningAsError=true ParameterBinding.lean
lean -DwarningAsError=true ParameterBindingCases.lean
```

The model does not establish that a parameter is scientifically meaningful,
that an output measures the intended object, or that a matched difference is
causal outside the fields represented here. It supplies a necessary audit
question: did the value named as the treatment actually enter the transition?
A changed commitment can answer which value was declared. It does not answer
that question by itself.
