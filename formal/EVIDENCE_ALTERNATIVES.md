# Designated passages and alternative evidence routes · ROUTE-001

A study may select a target passage to measure retrieval. That is not
necessarily a sufficient or necessary condition for answering its
question. Each supplied route here is a nonempty conjunction of passage
IDs; a criterion permits one or more alternative routes. A criterion
with no supplied routes remains unresolved. The target count is retained
unchanged when reporting criterion coverage.

[EvidenceAlternatives.lean](EvidenceAlternatives.lean) supplies a
two-visit counterexample: one reader hits the target but has no complete
route, while another misses the target and completes an alternative.
It also checks incomplete, empty and multiple routes.
[Python regressions](../tests/test_evidence_alternatives.py) additionally
reject unknown IDs and empty routes. The models do not establish that
the supplied routes are semantically sufficient, that the reader
understood them, that cited originals are authentic, or that the
methods are equivalent. Multiple routes may share the same evidence
origin; route coverage is not corroboration.

Predeclare defensible alternatives if possible. If an unanticipated
valid route appears, adjudicate it blinded to method and preserve
both the frozen original metric and separately revised score; the
difference is not a license to retrofit a favored system's outcome.
A human reviewer must check the answer, contrary evidence, context
and unresolved scope. Inadequate or disputed alternatives remain open.

Run `python -m unittest discover -s tests -p test_evidence_alternatives.py`
and `bash formal/check.sh`.
