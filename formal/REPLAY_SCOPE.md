# Temporal scope of the fields in a released packet

`ReplayScope.lean` models a record release time and individual supplied
optional field availability times. The intended boundary is inclusive.
Unknown availability does not establish availability by the cutoff.

Six named results: visible fields satisfy the supplied time predicate;
filtered fields and packet fields satisfy that predicate; a record whose
release is late is withheld; a concrete counterexample defeats an outer-only
record filter; and a later singleton field is withheld. The first theorem
has no axioms, four use propositional extensionality, and the concrete
counterexample also uses quotient soundness. No `sorryAx`.

`replay_scope.py` and six tests exercise the same toy distinction, including
empty input, changes to later values and unknown availability.
The type uses flat scalar fields deliberately; nested objects in a real
implementation require explicit projection or prevalidated immutable
snapshots. The model does not authenticate clocks, metadata, prose, access
controls, record delivery, study outcomes or a real historical decision.
