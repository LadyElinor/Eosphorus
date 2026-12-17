# A council score is not an action warrant

`Council.lean` gives a readout four supplied fields: an aggregate natural-number score, whether the case evidence was checked, whether an objection remains unanswered and whether the proposed actor has current authority. `Ready` is a deliberately strict example rule requiring checked evidence, no unanswered objection and current authority.

Seven named results establish that changing the objection field need not change the score; equal scores can carry opposite objection states and opposite readiness results; unchecked evidence, an unanswered objection or missing authority each blocks readiness under this rule; and every possible score can occur in a readout that is not ready. `CouncilCases.lean` checks eight concrete examples.

From `formal/`, run:

```sh
lean -DwarningAsError=true Council.lean
lean -DwarningAsError=true CouncilCases.lean
```

The model does not calculate an ethical score, establish that evidence was really checked, determine whether an objection is serious or answered, or confer legitimate authority. Its readiness rule is a proposed constitutional discipline, not a theorem of moral philosophy. A real institution may act provisionally despite an unanswered objection; if so it should state the competing duty, limit the act and preserve review. The counterexamples establish only that an aggregate score cannot encode these distinctions by itself.
