# Who waited the second hour?

“We cut the number of late jobs in half.”

Mara looks at the rota. “Can you show me the two that were still late?”

In this fictional conversation the clerk has brought a real calculation from a [scripted scheduling exercise](../integration/notes/CW-008.md). The unit is a slot. Nobody has measured how long an hour felt to a passenger.

## The warning

A job takes two uninterrupted slots. A neighbor needs one slot and arrives at the start of the second. If the need is urgent, the neighbor must finish in that slot. Otherwise the neighbor can wait until the fourth. The first job is due by the third.

A coin can reserve the second slot for the neighbor. Another policy spends the first slot asking whether the neighbor needs it. If the warning says yes, the neighbor goes first and the long job finishes at four. If the warning says no, the long job takes slots two and three. A neighbor whose urgent need was missed must wait until four. Starting the long job immediately would have freed the processor at three.

In sixteen matched possibilities the warning is accurate on three of four variants for each urgency state. Each policy reserves eight times. Here is what happens when we switch from the coin to the warning.

| Peer lateness under the coin | Peer lateness after asking | Cases |
| ---: | ---: | ---: |
| 0 | 0 | 11 |
| 1 | 0 | 3 |
| 0 | 2 | 1 |
| 1 | 2 | 1 |

Three cases gain one slot of relief each. One loses two and another loses one. Four missed deadlines become two. Total lateness stays at four. The two late cases are the same mistaken warning under opposite coin outcomes. These are possible histories of a schedule. They tell us nothing about how many distinct people would be affected.

Look at the long job too. It misses eight deadlines either way. Four cases recover their deadline and four others lose it. Even among jobs that meet a deadline, finishing at three can cost someone an hour they used to have at two.

## What is the extra hour worth?

Suppose the first late slot costs a missed connection. If a replacement leaves frequently, the second slot may add little. If the second slot means losing the last ride home, it may matter more than the first. The same table supports opposite judgments under these two assumptions.

Before changing the rule, ask those at risk of a mistaken warning which opportunity closes first. Offer a way to challenge the classification while a place can still be reserved. Name who can provide a backup, at whose expense, and when a failure will be reviewed. Preserve the right to decline a personal explanation.

## Who covers the desk?

A second experiment holds fifteen scripts fixed and changes who can serve the queue during deliberation. Each row combines three scenarios with twelve neighboring jobs.

| Script | Shared processor, misses | Shared processor, late slots | Separate worker, misses |
| --- | ---: | ---: | ---: |
| Single | 3 | 3 | 0 |
| Coached | 3 | 12 | 0 |
| Coached with casebook | 6 | 18 | 0 |

In each shared queue, the batch due at eight finishes at nine under the single script and at twelve under coaching. The count of misses stays still. The person waiting feels the difference. A separate worker changes the result, but the exercise supplies no wage, staffing plan or evidence that anyone was available to cover the desk.

> Count the broken promises. Then count the hours behind each one.

[Reproduce both comparisons](../integration/check_delay.py) · [What follows in Lean](../formal/DELAY.md)
