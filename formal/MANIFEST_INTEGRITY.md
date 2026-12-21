# A well-formed digest is not a verified payload

[Conditional Lean results](ManifestIntegrity.lean) ·
[Executable receipt](../manifest_integrity.py) ·
[Counterexamples](../tests/test_manifest_integrity.py)

A digest-shaped declaration and a present artifact do not establish
a match. Two different same-length byte sequences may pass a presence
and digest-length check. Recompute the SHA-256 of the bytes from the
specified snapshot and compare it to the expected declaration. This
extends [artifact identity](ARTIFACT_BINDING.md) with actual byte
recomputation and explicit required-roster accounting.

The executable distinguishes matched, missing declaration, duplicate
declaration, invalid digest, missing payload, and mismatch. These
are exclusive primary dispositions, ordered by the prerequisites
needed to compare; they do not enumerate every simultaneous defect.
Additional declarations and payloads are reported, not credited.
A separately justified bounded roster can be smaller than all
available artifacts; an empty roster passes only vacuously. A
missing declaration never becomes a successful check.

The caller must establish the snapshot, expected manifest, correct
logical keys, and entitlement to inspect the bytes. Do not read
untrusted manifest paths without containment checks. The implementation
takes byte values, not filesystem paths. The row-level Lean results
compare supplied labels and syntax observations; they do not formalize
SHA-256, its collision resistance, parsing, custody, or byte equality.
A matching digest relative to a trusted expectation gives integrity
evidence, not authentication of provenance, truth of the document,
completeness of the archive, or independent review of its contents.
A coordinated replacement of both bytes and expected digest could
pass. Use independently anchored expectations where the threat model
requires resistance to such replacement.
