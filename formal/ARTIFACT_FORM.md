# The carrier and its contents — ARTIFACT-FORM-001

Provisional title matches and collection labels aid discovery, but a
receipt for receiving a manual need not be a financial transaction.
A cover letter referring to an order and a packet actually containing
that order may share a catalog label. Conversely, a packet labeled as
correspondence can include a legal instrument. Form is distinct from
the existence, authenticity, legal effect, and execution of that act.

The [Python model](../artifact_form.py) requires exact packet revision,
requested form and unique component keys, rejects contradictory or
cross-scope inputs, and returns only three dispositions. At least one
checked affirmative suffices for scoped containment. A checked absence
requires an independently established exhaustive component roster and
checked negatives for every component; unread or omitted components
preserve uncertainty. An authoritative index can be evidence of
containment if its reliability and scope have been checked independently;
it need not be discarded merely because it is metadata.

The [Lean model](ArtifactForm.lean) isolates the logical rule from
identity validation and exhibits same-label packets with opposite
checked results. The [regressions](../tests/test_artifact_form.py)
compare the Python result to finite compatible worlds with unknown
components and possible omitted components. Neither model inspects
documents, validates the completeness premise, determines legal status,
or infers that a referenced action happened.
