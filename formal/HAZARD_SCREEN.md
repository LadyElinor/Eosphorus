# A screen opens a question

`HazardScreen.lean` keeps a conservative matching trigger separate from three
supplied conditions: absence of consent, absence of a correction loop and
observed depletion. Each local hazard finding requires both the match and its
own condition.

Two counterexamples show that a match need not establish absence of consent
and that two cases with the same trigger can have opposite findings. Three
implications expose the required condition for each finding. Ten examples
exercise matched, supported and unmatched boundaries.

From `formal/`, run:

```sh
lean -DwarningAsError=true HazardScreen.lean
lean -DwarningAsError=true HazardScreenCases.lean
```

The model does not decide whether a classifier is well designed, authenticate
consent, discover a correction process or measure depletion. A broad screen
may properly route a case to review. The results only prevent the screen's
label from silently supplying the facts the later finding would require.
