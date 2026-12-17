# A successful process is not a clean comparison

`Regression.lean` models a completed comparison report with two natural numbers: the count of reported mismatches and the process exit code. `ProcessSucceeded` requires exit code zero. `ComparisonsClean` requires zero mismatches. The deliberately narrow `GateOpen` requires both.

The existential result `zero_exit_can_report_mismatch` constructs a report with one mismatch and exit code zero. Four implications show that the narrow gate requires both conditions and is blocked by either a reported mismatch or a failed process. `RegressionCases.lean` checks seven concrete examples covering clean success, a green mismatch and a failed process whose supplied comparison count is clean.

From `formal/`, run:

```sh
lean -DwarningAsError=true Regression.lean
lean -DwarningAsError=true RegressionCases.lean
```

The model does not read console output, prove that a harness counted every mismatch, authenticate a baseline, establish independence between rule development and evaluation, or warrant an institutional act. “Gate open” means only that the two supplied fields satisfy this proposed local rule. An implementation must bind the fields to the actual run; an evaluator must separately defend the expectations and proposed use.
