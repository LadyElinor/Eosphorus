# Which average did the order request?

[Case](../cases/denominator.md) · [Five results](Method.lean) · [Ten examples](MethodCases.lean) · [Replay and variations](../integration/check_method.py)

## When the wrong method passes a numerical test

Let **n** be the positive number of valid readings and **S** their signed sum. Let **m** count all remaining slots and **T** sum the numbers in them, counting absences as zero. The two reference quantities are S/n and (S + T)/(n + m). The second rule includes recorded values flagged invalid. Both denominators are positive. Lean represents equality by cross multiplication.

- `balance` cancels the common term S × n. Agreement holds exactly when S × m = T × n.
- `one_missing` specializes to one extra slot contributing zero. Agreement then requires and suffices for a zero valid sum. A positive and a negative reading can cancel.
- `no_common_answer` shows that if the means differ, no single fraction with positive denominator can satisfy both specifications. Anyone choosing one answer from the same visible inputs in both cases needs some way to distinguish the orders or risk error. Asking for clarification remains possible.

The batch summarizes inputs. The proof assumes correct grouping and sums. With no valid readings the source mean is undefined. The Lean type deliberately excludes that case. No claim about rounding or sensor reliability follows.

## Could this procedure deliver in time?

`path` models one action per positive slot, with proposal before service. Two distinct responses after service must precede a ruling, or the ruling must wait until after the two-slot window. Dispatch follows the ruling. In the elapsed-window branch the response slots are ignored.

`earliest` gives dispatch ≥ proposal + 5. Even two immediate replies consume two slots. A first-slot proposal can attain dispatch at 6. `urgent_miss` rules out dispatch by 3. Extra work can push completion later. The examples include reversed replies, silence, an impossible simultaneous pair and a third-slot amendment treated as the new proposal.

These results concern arithmetic and a simplified sequence. The [Python replay](../integration/notes/CW-005.md) checks the executable traces separately. No refinement proof connects the entire simulator to Lean.
