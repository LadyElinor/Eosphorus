# The public envelope

*An invented case. It establishes a logical distinction, not an event in a real study.*

The council receives three envelopes from a software evaluation.

The first contains eighteen public practice cases and their answer key. Every
file matches its checksum. The second contains a schedule for 620 comparisons.
Every slot has a task, an arm and a seed. The third is supposed to contain the
observations. It is empty.

The clerk writes three statements on the board:

1. the practice fixture is byte-for-byte intact;
2. the proposed workload is completely specified; and
3. the comparison was conducted without access to the answers.

Only the first statement follows from the first envelope. The second follows
from the schedule only as a claim about planned work. Neither establishes the
third. An exact digest of a public key can strengthen integrity while leaving
blinding false. An exact schedule can bind every planned row while the executed
row count remains zero.

Now change the question. The council wants to know whether the parser rejects a
known malformed record. For that deterministic regression, the public answer
is not a defect. It lets any reviewer reproduce the expected failure. The same
fixture can therefore be adequate for one claim and inadequate for another.

## Questions for review

- Which claim requires withholding, and which is better served by disclosure?
- What record distinguishes scheduled, attempted, completed, failed and missing
  rows without letting absent rows leave the denominator?
- Does the receipt bind the exact revision, built artifact, evaluator material,
  workload and comparator, or only a convenient subset?
- Who could have seen the evaluator key before the candidate was frozen?
- What independent human judgment is still needed to decide whether the metric,
  comparator and cases fit the public claim?

> The seal matters only when the claim depends on what stayed unseen.

[Return to verification scope](../book/III/16-verification-scope.md) · [Formal boundary](../formal/VERIFICATION_SCOPE.md)
