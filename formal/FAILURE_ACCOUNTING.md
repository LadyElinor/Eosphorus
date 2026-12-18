# A red light does not name the fault

`FailureAccounting.lean` keeps four supplied counts over one declared
population: total rows, rows failing at least one required gate, rows marked
unstable, and rows hitting a numerical guard. `WellFormed` checks only that
each category fits inside the population. It does not infer any category from
another.

Four named results verify the pinned 1,500-row tally's arithmetic, show that
its 1,250 gate failures are not its 439 unstable rows, provide a well-formed
counterexample to category equality, and make explicit that relabelling one
count as the other needs an equality premise. Seven examples pin the four
counts and the boundary.

From `formal/`, run:

```sh
lean -DwarningAsError=true FailureAccounting.lean
lean -DwarningAsError=true FailureAccountingCases.lean
```

The theorem does not certify the GRQM solver, thresholds, classifications or
source table. It proves arithmetic consequences after those numbers are
supplied. Equal counts would still not prove equal row membership; equality is
necessary for a count-preserving relabel, not sufficient for semantic
identity.
