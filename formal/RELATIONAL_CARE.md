# A gift, a duty and a shared opportunity

[Reading](../book/05-faithful-relationships.md) · [Invented evening table](../cases/faithful-relationships.md)

The proposed duty floor is supplied, not derived from a delivery. For one beneficiary and period, in comparable units, let F be independently funded and available units, G a received voluntary contribution, D an independently defended entitlement. Let P be paid units actually delivered, with P ≤ F in the Python fixture and both worked Lean states. The observed count P + G, even with its components known, cannot identify whether F ≥ D. A future provider with the same capacity can protect the floor for every nonnegative renewal of the gift if and only if F ≥ D: the forward implication uses monotonicity; the reverse chooses a renewal of zero. That does not establish whether funded resources are practically accessible, whether a gift fulfilled a particular already-due installment, or whether D is just.

| Lean statement | Scope |
| --- | --- |
| `protected_iff_all_renewals` | Necessary and sufficient capacity floor under the enumerated assumptions, allowing the zero-renewal branch. |
| `equal_delivery_different_floor` | Both deliver 1 paid and 1 gifted unit; funded capacity is 2 versus 1. The second fails an independent floor of 2. |
| `equal_attendance_different_opportunity` | Two people attend both dinners, but one cannot safely decline the second. |
| `opportunity_without_attendance` | A jointly accepted, accessible opportunity with safe refusal is not evidence of attendance. |

An invitation has a specified common occasion, accessibility and two distinct participants. The inputs acceptance and safe refusal are supplied, not inferred. The model's narrow predicate is the conjunction of those five conditions. It is not a measurement of friendship, a claim of sufficient moral justification, or a method of verifying consent. Attendance can be absent despite acceptance. Refusal need not extinguish an independently established duty. Identical participation counts say nothing by themselves about why people came. Do not apply this predicate to compel disclosure of private reasons.

The Python fixture additionally checks exact undertaking scope (giver, beneficiary, act, revision, explicitly permitted relying party, current status). It does not judge contract formation or enforceability. These are independent finite checks, not a verified correspondence between Lean and Python.

```sh
python3 relational_care.py
python3 -m unittest discover -s tests -p 'test_relational_care.py' -v
lean -DwarningAsError=true formal/RelationalCare.lean
```

The chapter interprets Ruth as a narrative of faithful kindness and possible providence through human action. Neither language of grace nor claims about social practice follow as mathematical theorems. Test a rival rule that permits a provider to rely on a genuinely binding, adequately resourced handoff and preserves the responsible owner until it takes effect; compare [Continuity](CONTINUITY.md) and [After refusal](AFTER_REFUSAL.md).


## Access after a role ends

`RoleAccess` describes a specified person and occasion, with supplied
independent and role-specific grounds for admission and a practical route.
Admission is the disjunction of the independent ground and the role ground
with an active role. Reachable opportunity additionally requires the route.

- `after_role_access_iff`: after relinquishing the role, reachable opportunity
  is equivalent to the independent ground and route both being present.
- `independent_ground_invariant`: with the independent ground true and
  all other fields fixed, switching role status cannot change the result.
- `role_loss_countermodel`: identical prior access can conceal opposite
  grounds and therefore different access after a handoff.
- `admitted_without_route`: maintained permission need not establish access.

These are consequences of a **proposed policy decomposition**, not a proof
of the grounds, actual travel, welcome, or freedom to accept. The invariant
holds only with other inputs fixed. A changed route requires a new check.
A narrowly warranted role-only privilege can legitimately lapse. The policy
does not entitle a person to credentials, a private association or affection.
The Python truth-table and boundary tests exercise the same finite predicate;
they do not implement a real admission service or establish Lean/Python
refinement.
