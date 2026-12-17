# Attested state

`AttestedState.lean` keeps a status word separate from six binding coordinates:
artifact, revision, actor, authority, dependency state and workload. A receipt
warrants a claim only when its observation was exported and the whole claim
matches.

| Declaration | Bounded result |
| --- | --- |
| `exact_exported_warrants` | An exact claim whose observation entered the receipt is warranted in this model. |
| `unexported_does_not_warrant` | Performing an observation without exporting its value supplies no receipt warrant. |
| `binding_mismatch_blocks` | A mismatch in the bound claim prevents transfer. |
| `matching_label_is_insufficient` | Two claims can use the same status word while binding different revisions. |
| `integration_does_not_imply_validation` | Integration and validation are logically separate states. |
| `signature_does_not_imply_authority` | Authentication and authorization are logically separate states. |
| `completion_does_not_imply_delivery` | Local completion and delivered effect are logically separate states. |

These are logical boundaries, not an authentication system. The module does
not verify signatures, determine authority, inspect dependencies or prove that
an observation is true. Real receipts must define and authenticate those
coordinates. `AttestedStateCases.lean` supplies five concrete examples.

