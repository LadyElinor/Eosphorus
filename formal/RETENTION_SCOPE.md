# RETAIN-001 · Scoped disposal and preservation

[Lean](RetentionScope.lean) · [Python](../retention_scope.py) · [tests](../tests/test_retention_scope.py) · [invented case](../cases/retention-hold.md)

A slot denotes one specific residual copy with a verified identity:
content, keeper, scope and applicable assessment instant. The supplied
allowed slots are currently authorized; required slots must remain;
every remaining entry must have checked restrictions. The inventory
assessment must itself be affirmative. Duplicate slots cannot establish
distinct copies. A contradictory or expired permission is not an
acceptable slot.

| Result | Meaning within the supplied inventory |
|---|---|
| `acceptable_scope` | An admissible entry is allowed, restricted and verified. |
| `closed_residual` | Each recorded residual in a closed remedy is admissible. |
| `closed_requires_hold` | Every required hold has a recorded residual. |
| `unchecked_never_closes` | An unchecked inventory cannot close even with no residuals. |
| `same_count_different_remedy` | Both examples retain one copy; only one meets the rule. |
| `no_count_classifier` | A classifier based only on their count cannot agree with both decisions. |
| `blanket_deletion_can_fail` | Empty is valid without a hold, invalid with one. |
| `wrong_disputed_or_duplicate` | Wrong slots, disputed restrictions/identity or duplicated entries fail. |

This is conditional assessment of an identified snapshot, **not** proof
that undiscovered copies do not exist or that erasure actually occurred.
It does not choose the governing rule, prove restrictions effective,
authenticate evidence, model sanitization, resolve two conflicting
orders, or establish the necessity of a hold. Inventory verification
must cover the relevant locations and resulting access, including
copies outside the original office, by lawful means; uncertainty
remains open. Re-evaluation is necessary at expiry, changed custody,
or changed evidence. A zero-retention order can forbid even the last
copy. The Python tests exercise the same proposed rule through an
independent finite enumeration, not a formal refinement proof.
