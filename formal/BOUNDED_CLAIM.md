# A finite certificate can be complete and still be bounded

`BoundedClaim.lean` gives a supplied certificate a revision, closed interval,
continuum-check bit, replay bit and assumption-record bit. `WarrantsInterval`
requires all three bits and permits only a subinterval of the certified range.
It does not inspect a proof, authenticate a replay or decide whether the listed
assumptions are true.

Seven named results preserve three distinctions.

- `subinterval` carries a warranted range only to a contained ordered range.
- `continuum_check_required`, `replay_required` and
  `assumptions_required` recover the three supplied conditions.
- `finite_certificate_does_not_support_recurrence` keeps a recurring claim a
  different claim kind.
- `same_prefix_opposite_recurrence` constructs, for every finite cutoff, two
  Boolean histories that agree throughout the prefix. One has later witnesses
  beyond every cutoff and the other has none beyond the inspected cutoff.
- `same_endpoints_opposite_middle` gives two three-position histories with the
  same passing endpoints and opposite middle results.

The last two are countermodels, not empirical predictions. A valid
interpolation theorem can cover the interior of a finite interval. A theorem
with additional hypotheses can also imply recurrence. Neither conclusion
comes from endpoint success or a finite prefix alone.

`BoundedClaimCases.lean` supplies thirteen examples with an exact interval,
subinterval, overreach, reversed range, changed revision, missing continuum
check, missing replay, bounded claim, recurrence claim and both countermodels.
From `formal/`, run:

```sh
lean -DwarningAsError=true BoundedClaim.lean
lean -DwarningAsError=true BoundedClaimCases.lean
```

The related Python model rejects reversed certificate intervals, keeps the
same fields visible and returns false for a recurrence claim by construction.
These checks do not establish a prime theorem, a program's correctness, an
institution's future behavior or authority to act.
