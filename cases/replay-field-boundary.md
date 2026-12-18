# The envelope from Tuesday

An invented review has two checkpoints. At tick 1 the clerk receives a
request. At tick 3 a disposition is appended to the same record. A replay
filters the records by their original release time, but copies every field
of each admitted record. The tick-1 packet now contains the tick-3 answer.
Changing that answer changes the supposedly earlier packet.

A field-scoped projection retains the request at tick 1, excludes the
later disposition until tick 3, and leaves an undated note unavailable.
The full audit history still keeps every field. Try
`python -m unittest discover -s tests -p test_replay_scope.py`.

The objection is important: an immutable snapshot composed and inspected
before a cutoff can already meet the temporal condition. A retrospective,
open-book teaching case can also be valuable. Neither is a warrant to
claim an unsealed test was blinded. A timestamp or permitted field name
does not prove that its free text lacks hindsight. Review the actual
serialized input, embedded material, and accessible side channels.
