# A council score is not an action warrant

`Council.lean` gives a readout four supplied fields: an aggregate natural-number score, whether the case evidence was checked, whether an objection remains unanswered and whether the proposed actor has current authority. `Ready` is a deliberately strict example rule requiring checked evidence, no unanswered objection and current authority.

Seven named results establish that changing the objection field need not change the score; equal scores can carry opposite objection states and opposite readiness results; unchecked evidence, an unanswered objection or missing authority each blocks readiness under this rule; and every possible score can occur in a readout that is not ready. Two further results exhibit receipts with different apparent grouping keys despite a recorded shared family or a separately supplied shared audit origin. `CouncilCases.lean` checks thirteen concrete examples.

From `formal/`, run:

```sh
lean -DwarningAsError=true Council.lean
lean -DwarningAsError=true CouncilCases.lean
```

The signal examples formalize a counterexample, not a grouping algorithm. `apparentKey` uses one primary family or, when none is supplied, the lens identifier. `SharesFamily` uses the supplied complete lists. The first result shows that unequal keys do not imply disjoint recorded families. The second keeps both family lists empty and supplies a later audit origin separately; different unclassified keys do not imply different audited origins. The audit field is itself a premise, not an authentication method.

The model does not calculate an ethical score, establish that evidence was really checked, determine whether an objection is serious or answered, discover a detector's lineage, or confer legitimate authority. Its readiness rule is a proposed constitutional discipline, not a theorem of moral philosophy. A real institution may act provisionally despite an unanswered objection; if so it should state the competing duty, limit the act and preserve review. The counterexamples establish only that an aggregate score and a grouping key cannot encode these distinctions by themselves.
