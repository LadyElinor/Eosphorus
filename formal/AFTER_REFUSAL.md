# What a refusal changes

[Book II · No closes one door](../book/II/07-after-refusal.md) · [Definitions and proofs](AfterRefusal.lean) · [Worked cases](AfterRefusalCases.lean) · [AD-002 comparison](../integration/notes/AD-002.md)

The model supplies four facts separately: whether a duty is open, whether contact is permitted, whether the office has a mandate to inspect its own records and whether it has a mandate to settle. `refuse` changes only contact permission.

| Declaration | Narrow conclusion |
| --- | --- |
| `refusal_stops_contact` | The requested contact is not permitted after refusal. |
| `refusal_preserves_duty` | Refusal alone does not rewrite the supplied duty state. |
| `refusal_preserves_inquiry_mandate`, `independent_inquiry_may_continue` | A separately supplied records mandate can remain live without renewed contact. |
| `duty_is_not_settlement_authority` | An open duty does not authorize an act of settlement. |
| `refusal_cannot_decide_duty` | The same refusal is compatible with an open or closed duty. |

The seven examples include an open duty without settlement authority, a payer with both, and a conditional matter in which no duty is open. Publication is denied throughout; that choice prevents the toy model from laundering a records mandate into publicity.

## Where the proof stops

The duty and mandates are inputs. The model does not prove their source, legitimacy, scope, duration or factual predicates. `inspectOwnRecords` assumes a lawful, purpose-limited route and says nothing about compelled disclosure, covert surveillance or reuse of personal data. The result establishes no delivery, repair, forgiveness, satisfaction, consent to publication or right to learn a person's private meaning. A conditional promise, an expired duty or an adequately settled account can remain closed after refusal.
