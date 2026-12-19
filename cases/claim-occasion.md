# DECISION-KEY-001 · Two numbers for the same question

*Invented hearing; all persons, records and times are fictional.*

The records desk has two claim numbers. One says that the clerk withheld
an appeal from Tuesday's agenda. A witness supports it. The other says
exactly the same thing about Tuesday's agenda. A witness opposes it.
The desk's software shows one uncontested supporting report and one
uncontested opposing report, each in its own box.

Ask the desk which two events it believes it has distinguished. If
there is only one, the account must preserve the opposition as conflict
on that claim. If the second account concerns Thursday's reconsideration,
two entries may be entirely appropriate. The clerk could have withheld
an appeal on Tuesday and presented it on Thursday.

| Input | Appropriate bounded result |
| --- | --- |
| Same supplied actor, action, object and occasion under two IDs | Refuse the ambiguous packet; reconcile IDs or establish distinct occasions. |
| One exact scoped claim, support and opposition | Conflict on the supplied reports. |
| Same act description, separately specified occasions | Separate findings; no automatic conclusion about actual event identity. |
| Different words for a possibly identical act | Unresolved semantic identity; seek the underlying records. |

The strongest objection to consolidation is that similar acts can recur,
and independently recorded claims need stable identifiers for their
provenance. Preserve those identifiers in the original records; the
review packet may reference one canonical claim without deleting either
original. Do not assume paraphrases refer to the same act. Conversely,
new numbers or differently spelled occasion labels cannot establish
different events. If identity is disputed, keep both accounts and
the competing joins visible in the review workpaper. The checker
cannot resolve that dispute.

Run `python3 -m unittest discover -s tests -p test_decision_review.py -v`.
The [review standard](../DECISION_REVIEW.md) and
[Lean model](../formal/DecisionReview.lean) concern exact supplied
keys, not semantic event identity, truth of reports, blame or authority.
