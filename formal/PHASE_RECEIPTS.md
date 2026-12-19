# A later receipt cannot replace an earlier commitment

[Reading](../book/III/12-receipt.md#two-phases-one-name) · [Invented case](../cases/two-phase-receipt.md) · [Python](../phase_receipts.py) · [Lean](PhaseReceipts.lean).

Two manifests can bind the same immutable artifact at different phases.
A right-biased map merge is a lossy projection: a matching later digest
can hide a contradictory earlier one. The model checks supplied declarations
separately, retaining conflicts, missing observations and mismatches.
A complete match requires a nonempty declared scope. An additional observed
artifact does not enlarge that scope.

The Lean model represents one identity with optional digest tokens; it proves
six narrow statements, including a counterexample, incompatibility of distinct
commitments, necessity of observations and the empty-scope boundary. It does
not prove a refinement of the Python implementation or the authenticity of
any digest, time, source or manifest. A real system must canonicalize artifact
identity, reject ambiguous raw duplicate keys before constructing maps, and
independently bind immutable phase receipts. A deliberately mutable path is
not an immutable identity; use separate versioned names and a change receipt.

Run `python3 -m unittest discover -s tests -p test_phase_receipts.py -v`
and `bash formal/check.sh` from the repository root.
