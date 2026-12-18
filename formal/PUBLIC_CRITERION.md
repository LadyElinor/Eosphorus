# A hidden judge still needs a public criterion

`PublicCriterion.lean` separates two legitimate ideas. An evaluator may keep
its implementation and test cases hidden. Its score should nevertheless be
determined by the criterion available to the person or system being judged.

`ScoreDeterminedBy view score` says that two candidates with the same supplied
public view receive the same Boolean score. The generic results establish:

- a judge computed from the public view is determined by that view;
- one publicly indistinguishable pair with opposite scores refutes
  determinacy;
- satisfying a public pool total need not entail acceptance by an unpublished
  exact allocation fixture.

The allocation example gives both candidates a total of 90. One is
`40/35/15`; the other is `39/36/15`. A hidden fixture accepts only the first.
The proof does not say which allocation is better, that exact targets must
always be disclosed, or that a hidden evaluator is improper. It shows only
that *fit the pool* does not determine *match this division*.

The Python companion groups a bounded list of candidate receipts by supplied
public facts and reports groups containing both hidden outcomes. An empty or
conflict-free sample does not prove global determinacy. Neither program
authenticates the facts, discovers the evaluator or judges the adequacy of the
public rule.

From `formal/`, run:

```sh
lean -DwarningAsError=true PublicCriterion.lean
lean -DwarningAsError=true PublicCriterionCases.lean
```
