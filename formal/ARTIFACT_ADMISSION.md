# A manifest is not a payload

[Case](../cases/manifest-without-boxes.md) · [Five results](ArtifactAdmission.lean) · [Six examples](ArtifactAdmissionCases.lean)

`AvailableComplete` asks whether every declared artifact is present.
`VerifiedComplete` asks whether each has been placed in a supplied verified
set. `VerificationSound` supplies the necessary bridge: verified identifiers
must refer to available payloads. Under that premise, verified completeness
implies availability completeness.

The counterexample `declared_identifier_does_not_supply_payload` places a
missing artifact in both the declaration and the purported verified set. Its
payload remains absent. This models the logical boundary exposed by a public
manifest that names files not present in its pinned tree. It does not say the
files never existed or that the manuscript's mathematical claims are false.

`Admissible` separately requires an allowed status and every field demanded by
the selected record contract. A retained record can fail that test. A run with
an empty failure-record list makes a universal validation over that list true
without testing a failure shape. The direct positive example supplies a record
that the registered toy contract accepts.

The numbers are supplied identifiers, not hashes. The model does not validate
JSON Schema, bind a record to the correct contract version, authenticate
content, discover undeclared dependencies, establish reproducibility or judge
a scientific conclusion. Those remain separate premises and tests.

