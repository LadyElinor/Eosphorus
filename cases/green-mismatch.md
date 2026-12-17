# The green mismatch

The fictional council's overnight job ends with a green process light. Its report contains one line:

> `CASE-17  MISMATCH  suspension: expected false, observed true`

The clerk copies “passed” into the morning agenda because the process returned status zero. A supervisor signs the agenda without opening the report. The baseline itself came from examples the council used while revising its rules.

Separate four questions:

1. Did the program finish?
2. Did the observed result match the declared expectation?
3. Was the expectation developed independently of this example?
4. Would matching it warrant the council's proposed act?

The first answer is yes and the second is no. Nothing in the green light settles the third or fourth. Change the story so that the comparison is clean but the process crashes while writing its manifest. Then change it again so that both are clean but the expectation ignores the objection of the person who bears the loss.

The [executable gate](../regression_gate.py) accepts only a completed process with zero reported mismatches. It does not certify the baseline, the sampling frame or the action.

> A green process can carry a red finding. Read the finding.
