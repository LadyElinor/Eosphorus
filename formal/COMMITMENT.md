# What must a receipt remember?

`Commitment.lean` models two settings that can change a run: a threshold and a budget. A shallow receipt keeps only an outer tag. A complete receipt keeps both settings. “Adequate” means that equal receipts force equality of the relevant configurations.

| Result | What follows |
| --- | --- |
| `shallow_collision` | Two different configurations can receive the same shallow receipt. |
| `shallow_not_adequate` | The shallow receipt cannot recover the configuration relevant to this model. |
| `complete_is_adequate` | Recording both modeled settings is sufficient for this finite equality question. |
| `adequate_recovers_configuration` | Any adequate commitment transfers receipt equality back to configuration equality. |
| `locator_presence_does_not_imply_reviewable` | A named evidence location can be unavailable even when its label is present. |
| `reviewable_requires_resolution` | Reviewability includes actual resolution of the reference. |
| `predecessor_digest_alone_does_not_supply_history` | A predecessor digest without the predecessor object does not make a receipt history reviewable. |
| `chain_history_requires_available_predecessor` | Reviewability of the modeled link includes availability of its predecessor. |
| `simulations_alone_do_not_warrant_field` | No number of simulation rows supplies a field row. |
| `missing_dependency_refutes_closure` | An included consumer with a declared but absent dependency refutes artifact closure. |
| `closure_supplies_declared_dependency` | Closure carries every declared dependency of an included consumer into the artifact. |
| `included_consumer_does_not_imply_artifact_closure` | Shipping a verifier or test does not by itself ship what it needs. |
| `same_content_does_not_imply_same_runnability` | Two artifacts can have identical modeled content while a location-sensitive dependency resolves in one context and fails in another. |
| `rebinding_restores_small_context` | Updating the supplied dependency target to match a moved consumer restores this model's narrow runnability predicate. |
| `structural_closure_does_not_imply_semantic_adequacy` | Every declared item can have a nonblank reason while a supplied relevance assessment remains false. |
| `declared_closure_does_not_imply_inventory_exactness` | Covering a declared inventory does not prove that the inventory contains every actual item. |
| `semantic_adequacy_implies_declared_closure` | In this small model, a relevant nonblank reason for every declared item is enough for the narrower structural gate. |
| `zero_shared_keys_do_not_establish_coverage` | Zero mismatches over zero shared keys cannot satisfy a positive semantic-coverage requirement. |
| `no_mismatch_can_be_vacuous` | A receipt can truthfully report no mismatches while covering no required field. |
| `covered_key_match_requires_positive_floor` | Covered key matching includes a positive declared minimum. |
| `equal_key_counts_do_not_establish_required_identity` | Equal field counts can conceal that a named required field is absent from both artifacts. |
| `empty_required_keys_do_not_establish_exact_coverage` | An empty required-field contract cannot establish exact semantic coverage. |
| `named_required_keys_can_match` | Every named required field can be present in both artifacts with no required mismatch. |
| `required_key_mismatch_blocks_exact_coverage` | A mismatch on one required field defeats the exact named-field gate. |
| `post_cut_entry_is_not_admitted` | An observation after the supplied cutoff cannot belong to that freeze. |
| `equal_freeze_labels_do_not_transfer_admission` | Equal labels can accompany opposite chronological-admission results. |

The theorem does not require every receipt to disclose every setting. It requires the commitment to distinguish whatever settings matter to the claim being made. A cryptographic digest can serve that role only when its input contains those settings and a reviewer can obtain the committed material.

The model does not authenticate a source, prove that a complete configuration is truthful, establish the collision resistance of a hash function, or show that a simulation is useless. Simulation can expose code paths and counterexamples. It cannot, without another argument, establish performance in a population or environment it did not observe.

The artifact-closure results are relative to a supplied dependency list. They
do not discover Python imports, native libraries, generated inputs or dynamic
loads. A passing source-tree test and a closed declared manifest are therefore
different warrants, and neither alone proves that an installed artifact works.
Likewise, a current receipt that names its predecessor is a chain head, not a
retained chain archive. The predecessor may exist elsewhere, but traversal
requires that a reviewer can actually resolve it.
Byte identity is also narrower than executable identity. A relocation can keep
the consumer bytes unchanged while changing relative imports, token locations,
output directories or loader context. The context model represents only one
numeric relative target. It does not execute a resolver, establish package
installation or prove that rebinding is safe.

The decision-record results make the same closed-world boundary explicit. A
deterministic validator can and should enforce the inventory it is given. It
cannot discover an omitted objection or infer that a sentence answers the
substance merely because the reason field is nonblank. `InventoryExact` and
`relevant` are additional supplied premises, not discoveries of the model.

The key-coverage results make a related vacuity explicit. “Every shared key
matched” is true when there are no shared keys unless the consuming contract
requires a positive floor. A positive count is still weaker than a named field
set: two receipts can each contain two fields while both omit the same required
one. `RequiredKeysMatch` therefore checks supplied identities in both artifacts
and rejects mismatches on the required set. It does not decide which fields
matter, parse an artifact or require equality of irrelevant extras. The freeze
results use supplied integer times. They establish only that a post-cut
observation cannot belong to the earlier modeled freeze; they do not
authenticate a clock, date, label or event.

Run with the rest of the suite:

```sh
bash formal/check.sh
```
