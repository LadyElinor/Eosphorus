# EDITION-062 · Recompute the digest, preserve the missing rows

Starting main: `a631e8ac8749a55b9b0d9b429df6f25bbcfb4526`.
Original inventory and reviews unchanged: 3,042/3,042 paths across
31 snapshots; linked ledger 152/152 path-versions across 13 revision
pairs. Existing continuation branch and main agreed at start.

## Bounded review

Completed the retained validator after the prior partial reading,
including its structural references, DOM stub and export assertions,
source-group checks, baseline digests and manifest assertions. A
comment describes retained scans as byte-for-byte preserved; several
corresponding assertions check only file existence and digest length,
not the SHA-256 of the bytes. This is a test-coverage limitation,
not evidence that any file was replaced. DOM stubs are not full
browser geometry tests; graph and source-group assertions do not
authenticate facts or give independent judicial findings.

A separate read-only comparison of all 83 entries in five retained
manifest rosters found 71 matching SHA-256 values; five rows lacked
expected digest declarations and seven retained expected digests but
had no local full-file payload in the snapshot. No mismatch was found
among the actually compared bytes. Four lack a locally retrieved copy,
one explicitly was not retrieved, and the seven with declared digests
include deliberate retention limits. Do not interpret these limits
as tampering. All 71 hash matches are integrity comparisons, not new
whole-document reads or authentication of originating records.

Advanced the partial 3,659-row corporate issuer register through
row 300. An exact cross-projection comparison of all seven CSV
fields against two retained representations found all 3,659 issuer
keys distinct in that roster, with matching values, 307 company-source
role records and 11,349 filing-derived role records; 99 issuer rows
lack a ticker and six lack a CIK. The representations share origin,
not independent corroboration. Counts of role records are not counts
of distinct individuals, proven relationships or continuing office
holders. No whole-path credit for the partial register or either
upstream large representation.

Fixed Relay 723/820, Commonplace 27/29; combined 750/849.
Two typography exclusions, 97 open (99 non-read including excluded).
Changed site-source versions 24/24; three bounded private textual
versions unchanged. No new original conversation or live view credit.
Unknown archive totals remain unknown.

## MANIFEST-INTEGRITY-001

[Book III](../../book/III/25-settlement.md) ·
[Scope](../../formal/MANIFEST_INTEGRITY.md) ·
[Python](../../manifest_integrity.py) ·
[Lean](../../formal/ManifestIntegrity.lean).

Recompute actual byte digests against unique declarations on a
stipulated required roster. Shape alone does not suffice; duplicate
declarations and unavailable payloads block a complete required-roster
match. Extra keys are reported separately. The model does not hash
paths automatically, authenticate custody or prove collision resistance,
nor does an independently unanchored manifest establish historical
identity. Seven conditional Lean declarations and eight Python tests
including 216 three-key assignments.

## Checks and next

Local progress and the new eight tests plus seven preceding comparison
tests passed. The destination checkout was recovered as an exact
blob-verified partial mirror; the full regression suite and pinned Lean
compiler must pass on the exact branch candidate before main advances.
Next EDITION-063: resume corporate register at row 301 and the
outstanding partial archive, source registers, appendices/scans,
manuscript collation and version recovery using exact private locators.
Independent factual/legal validation, unfamiliar-reader comparison,
published views and conversation coverage remain separate. No source
edits, outreach, deployment or new automation.
