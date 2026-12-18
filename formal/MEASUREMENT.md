# Measurement is not assessment

`Measurement.lean` gives a report three supplied fields: a natural-number measurement, an assessment (`unknown`, `allow` or `block`) and a warrant bit. The validity rule is deliberately spare: a non-neutral assessment requires the supplied warrant; withholding judgment does not.

Twelve named results show that revising an assessment preserves the measurement, equal measurements can carry contrary assessments, a valid non-neutral assessment requires a warrant, an unwarranted valid report must remain neutral, and validity does not transfer merely because two reports contain the same measurement. The additional results keep a missing favorable score unknown, distinguish it from an observed zero, give an observed zero its full inverted weight, give an observed maximum zero inverted weight, and refuse to call one run a stability observation. A repeated equal result records agreement; a repeated unequal result records disagreement. `MeasurementCases.lean` checks fifteen concrete examples.

From `formal/`, run:

```sh
lean -DwarningAsError=true Measurement.lean
lean -DwarningAsError=true MeasurementCases.lean
```

The model does not decide whether a measurement is true, whether the same population, input, environment or method was used, whether a score is calibrated, whether a warrant is legitimate, or which assessment ought to follow. The natural-number inversion is clamped arithmetic, not a probabilistic risk model. The agreement result is one comparison, not a rate or reliability estimate. A Boolean warrant cannot represent proportionality, authority, disagreement or review. The countermodel establishes a logical boundary, not a safety policy.
