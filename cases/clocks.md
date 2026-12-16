# The shift that ended before the second arrival

An office reports seven fewer missed deadlines. Ask the person who prepared the report to keep the same list of appointments on the desk and mark each one that was met.

In the Commonwealth’s [scripted study](../integration/notes/CW-007.md), the worker can request a missing order before choosing a calculation. Other jobs share the available time. Follow those other jobs across the twelve scenarios for the policy called the evidence selector. Both clocks give the worker eight attempts per scenario.

| What happened to the same 29 scheduled jobs? | Every attempt advances time | Only observation attempts advance time |
| --- | ---: | ---: |
| Finished on time | 19 | 9 |
| Deadline missed, including late completions | 10 | 3 |
| Arrived, unfinished and still before the deadline | 0 | 1 |
| Scheduled to arrive after the last tick reached | 0 | 16 |

Seven fewer misses accompany ten fewer timely completions. The remaining seventeen outcomes are undecided. Some of these jobs might already be impossible to finish in time. The clock has yet to reach the deadline that would record the miss.

## Follow one order

The worker sees 10, a blank and 20. The order will say which slots to count. A neighboring job arrives at tick 1 and another at tick 3. Each needs three units of work. Six are available per tick.

| Attempt | Command | Every attempt advances time | Observation attempts only |
| --- | --- | --- | --- |
| 1 | Request the order | Tick 1. The order costs one unit. The first neighbor finishes. | Same. |
| 2–3 | Propose the method and obtain approval | At tick 3 the second neighbor finishes. | Still tick 1. The second job has yet to arrive. |
| 4 | Execute | The answer 15 is ready at tick 4. | Execution enters the queue at tick 1. |
| 5 | Observe | Tick 5. The answer is already available. | Tick 2. Observation costs one unit and the answer takes three more. |
| 6–8 | Wait three times | The clock reaches 8. | The clock stops at 2. |

Both answers meet the primary deadline of 6. Reporting that fact alone would conceal what happened to the second neighbor.

## Change a single command

Replace the first wait with another observation request. Both observation grants have already been spent. The worker learns nothing. Under the observation clock, even the refusal advances time to tick 3. The second neighbor arrives and completes its work with three units of capacity. Under the decision clock the neighbor had already finished.

It would be a mistake to recommend filing futile requests. The experiment shows how a reporting rule can make the passage of time depend on the conduct being evaluated. In an actual office, compare the logged activity with independent appointment, arrival and delivery records. If those records disagree, keep both accounts available for challenge.

> Whose appointment lies beyond the last tick we counted?

[Timing proofs](../formal/HORIZON.md) · [Reproduce the comparison](../integration/check_clocks.py)
