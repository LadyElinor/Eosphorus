# Two appeals and one reviewer

[The rooms](../cases/holds.md) · [Proofs](Urgency.lean) · [Seven examples](UrgencyCases.lean)

Start the clock when both files are ready. Each has a fixed duration and a last acceptable finish. One reviewer handles whole files without overlap. A finish at the cutoff counts. Arbitrary waiting is allowed. Include delivery time in the duration if it occupies the reviewer. Reserve separate time for subsequent travel and access.

Call the earlier cutoff A and the later B. Write a and b for the corresponding durations. **Both fit exactly when a ≤ A and a + b ≤ B.**

Any schedule must fit the earlier job by A. Whichever job finishes last, its finish includes at least the work of both jobs and cannot exceed B. Conversely, start the earlier job immediately and the other as soon as it ends. These two inequalities suffice.

In Lean, `separate_checks` derives individual feasibility, `earlier_first` removes idle time and puts the earlier cutoff first, and `exact_test` gives the arithmetic criterion. By `first_miss`, extra time for B cannot save an impossible A. The fixtures include a failed reverse order and a hypothetical ten-minute process. A shorter hearing would need its own justification.

This is a feasibility test for two ready files. Staggered arrivals, uncertain durations, interruptions and extra staff require fresh analysis. The result assumes the deadlines supplied. It grants no power, establishes no fairness priority and gives no evidence of delivery.
