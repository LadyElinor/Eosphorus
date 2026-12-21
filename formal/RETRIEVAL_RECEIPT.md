# RETRIEVAL-ROUTE-001 · A path is not its evidence

[Python receipt](../retrieval_receipt.py) · [Lean model](RetrievalReceipt.lean)
· [Counterexamples](../tests/test_retrieval_receipt.py).

Separate the requested target and revision, the returned target, the
route by which it was retrieved, identity verification, and actual
reading coverage. A server response, search result, title or cover
is not full body review. A related record may be useful even if the
requested item remains unavailable. A verified redirect or mirror
can satisfy a specific request without providing independent evidence.

The Python receipt treats the identity key and revision together and
distinguishes absent, metadata, partial and full coverage. Lean
abstracts the target-and-revision pair as one key and collapses those
coverage states to the full-body predicate. Seven conditional results
show what a reviewed receipt requires and when it cannot qualify.
The finite Python test checks every combination of five routes, four
returned-key states, two identity flags and four coverage states.

These are accounting conditions, not a verifier for document identity,
repository provenance, accessibility, or truth. The route classification,
identity check, and reading scope must themselves be auditable. A false
input can still yield a false receipt. Different witnesses might use the
same underlying record; neither a mirror nor context proves independence.
A scoped excerpt may suffice for one question, but that is a narrower
request, not permission to count the entire document. If an earlier
review is established and a later access attempt fails, retain both
dated receipts rather than erasing the earlier result or treating it as
fresh verification.
