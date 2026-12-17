# Measurement is not assessment

`Measurement.lean` gives a report three supplied fields: a natural-number measurement, an assessment (`unknown`, `allow` or `block`) and a warrant bit. The validity rule is deliberately spare: a non-neutral assessment requires the supplied warrant; withholding judgment does not.

Five named results show that revising an assessment preserves the measurement, equal measurements can carry contrary assessments, a valid non-neutral assessment requires a warrant, an unwarranted valid report must remain neutral, and validity does not transfer merely because two reports contain the same measurement. `MeasurementCases.lean` checks eight concrete examples.

From `formal/`, run:

```sh
lean -DwarningAsError=true Measurement.lean
lean -DwarningAsError=true MeasurementCases.lean
```

The model does not decide whether a measurement is true, whether the same population or method was used, whether a warrant is legitimate, or which assessment ought to follow. A Boolean warrant cannot represent proportionality, authority, disagreement or review. The countermodel establishes a logical boundary, not a safety policy.
