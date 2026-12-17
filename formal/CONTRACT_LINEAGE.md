# Which contract can read the receipt?

[Case](../cases/old-green-card.md) · [Seven results](ContractLineage.lean) · [Eight examples](ContractLineageCases.lean)

`CurrentAccepts` requires the receipt's contract version, verifying contract and
archive identity to equal the supplied current expectation. A retained record
from an older version does not pass that gate merely because its payload still
looks familiar.

`HistoricallyReviewable` asks a different question: was the record retained,
is a decoder for its own named contract available, and was it checked under
that contract? It permits review of an old record without granting current
acceptance.

| Result | Boundary established |
| --- | --- |
| `current_acceptance_requires_exact_version` | Current acceptance carries the exact expected version. |
| `current_acceptance_requires_matching_verifier` | Relabeling an older check cannot satisfy the new gate. |
| `historical_review_requires_retention` | An erased receipt cannot be reviewed through this model. |
| `same_payload_does_not_identify_archive` | Equal retained payload identity need not imply equal archive bytes. |
| `legacy_can_be_historical_without_being_current` | Historical readability and current admissibility can part company. |
| `relabelled_legacy_is_not_current` | A new version label does not change which contract performed the check. |
| `exact_current_receipt_is_accepted` | The exact positive current case passes. |

The model treats every number as a supplied identifier. It proves no
cryptographic property, source authenticity, decoder correctness, historical
truth, migration safety or present authority. A current implementation may be
right to reject an old contract. A historian may also be right to retain it.
Those conclusions answer different questions.

