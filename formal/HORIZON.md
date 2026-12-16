# When a deadline is still ahead

[Case](../cases/clocks.md) · [Five results](Horizon.lean) · [Ten examples](HorizonCases.lean) · [Executable audit](../integration/check_clocks.py)

Take a fixed roster of scheduled jobs. Report after all work at the cutoff tick. Assume each recorded finish belongs to the job and occurred by the cutoff. An absent finish means the job is unfinished in this complete simulated record. In a real file an absent receipt could also mean missing evidence. Resolve that distinction before applying this accounting.

A job finished by its deadline is timely. A later finish or an unfinished job at or past its deadline counts as missed. All remaining jobs are undecided. The audit separates undecided jobs that have arrived from those still scheduled to arrive.

- `partition` counts each status once. A late job can be complete and missed. An open job can already have missed its deadline.
- `bounds` follows one roster in order. If earlier timely and missed judgments stand, each count can rise by at most the earlier undecided count. Induction adds one job at a time. For 9 timely and 17 undecided, the resulting interval for timely jobs is 9 through 26. This is an accounting bound. The scheduler may preclude some outcomes.
- `fewer_timely_iff` compares equal-length lists. The second has fewer timely jobs exactly when its combined missed and undecided count is greater. The formal premise checks length only. The Python audit also checks identities, arrival times, deadlines and required work by scenario.
- `settled_comparison` gives the familiar inverse relation between misses and timely jobs when both undecided counts are zero.
- `late_still_missed` proves that finishing after an already expired deadline preserves the miss.

The first four proofs concern lists of classified outcomes. The final proof connects two reports of one job to the cutoff rule. Changing clocks can change the work performed, so the two clocks are separate histories. The extension bound applies within one history. It cannot predict one clock from another.

A correction to a mistaken completion date could revise a settled judgment. Retain both reports and reopen the comparison in that case.
