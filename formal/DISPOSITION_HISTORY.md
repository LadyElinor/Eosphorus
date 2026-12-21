# DISPOSITION-HISTORY-001 · Process closure and merits history

[Python](../disposition_history.py) · [Lean](DispositionHistory.lean)
· [Tests](../tests/test_disposition_history.py).

A stipulated event may close or reopen a procedure, record a positive
or negative finding on a specified question, or set aside the standing
finding. In the model, a purely procedural closure preserves both the
historical findings and the standing finding on that question. Setting
aside a finding removes its standing status but does not manufacture
the opposite finding. Later determinations append rather than erase
history. Reopening does not by itself reinstate a set-aside finding.

The Python implementation requires an exact scope match; Lean models
one fixed scope, not the external mapping of records to scopes. The
finite test checks every four-event sequence (625), along with direct
counterexamples. The model assumes verified, ordered events of the
stipulated kinds; it does not decide their legal effect, authority,
authenticity, completeness, finality, enforceability, or truth.

An actual disposition may combine several operations or have legal
consequences not represented here. A competent authority may make a
merits ruling in a closure order; a procedural order may also affect
enforceability or legal rights without resolving the underlying
proposition. Break the document into scoped, independently warranted
operations; do not infer the effect from the label alone. A historical
finding is a record of what was determined, not necessarily an accurate
finding, present liability, or authority to penalize someone. Retain
grounds, appeals, relief, limits on use, and any obligations not settled.
