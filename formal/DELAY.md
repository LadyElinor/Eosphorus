# Where unchanged total lateness goes

[Case](../cases/delay.md) · [Four results](Delay.lean) · [Nine examples](DelayCases.lean)

Each row pairs the old and new nonnegative late slots for the same obligation. Zero means timely. Keep the deadline, unit, weight and obligation fixed. Exclude an undecided job only with an explicit account of the resulting scope, or keep [bounds](HORIZON.md) until its outcome is known.

**Redistribution.** If fewer rows are late and total lateness is unchanged, at least one row improves and another worsens. The result holds for arbitrary finite lists, including repeated values.

1. `monotone` shows that increasing every duration weakly cannot reduce either the total or the number of positive durations.
2. `equal_if_dominated` uses the tail’s total bound to show that under pointwise comparison and equal totals, the first pair must be equal. Induction gives equal miss counts.
3. `redistribution` rules out both directions of uniform comparison. If nothing improved, the miss count could not fall. If nothing worsened, equal totals would force equal miss counts.

The empty list admits no strict improvement. A single change from one late slot to zero shows why the equal-total premise matters. Matching comes from the [Python comparison](../integration/check_delay.py), which keys each pair by deadline, reliability, actual urgency, warning variant and coin. A list alone cannot validate those keys.

**A conditional judgment.** In the central sixteen cases the coin incurs four first late slots. Asking incurs two first and two second late slots. If each first slot costs A and each additional slot costs B in common nonnegative integer units, `marginal_cost` proves that asking has lower peer cost exactly when B is less than A. The examples test all three orderings. These weights are hypothetical. The inequality leaves primary work, consultation costs, individual differences and rights outside its scope.

The upstream Neighbor module already checks the particular pair of totals. These proofs generalize the arithmetic. They certify neither the scheduler nor the legitimacy of a policy.
