# A requested input is not necessarily an applied input

`ObservationBinding.lean` separates two bindings that a result label can hide.

`RequestedInputApplied` requires the requested input to have been available,
requires that no fallback was used, equates the applied and requested input and
requires a digest binding for the applied bytes. Four projection theorems
recover those supplied requirements. `different_requests_same_applied_output`
then gives two receipts with different requested labels, one applied fallback
and the same output under every supplied operation.

`WarrantsTargetValue` requires a sample no later than its target and either an
observation at the target itself or supplied evidence that the value did not
change after an earlier observation. `earlier_sample_requires_stability`
recovers that condition. `same_sample_opposite_target` constructs two small
trajectories with the same value at the observed tick and different values at
the target tick.

The countermodels establish possibility, not frequency. A verified loader can
bind requested and applied bytes. A correct incremental argument can carry an
earlier sample forward. The model only prevents a requested path or the word
“final” from silently supplying those premises.

`ObservationBindingCases.lean` checks exact, fallback, digest-missing, stale,
stable and future-sample boundaries. From `formal/`, run:

```sh
lean -DwarningAsError=true ObservationBinding.lean
lean -DwarningAsError=true ObservationBindingCases.lean
```

The related Python model operates only on caller-supplied fields. Neither
implementation opens a file, authenticates a digest, runs a simulator or
decides whether a metric is scientifically meaningful.
