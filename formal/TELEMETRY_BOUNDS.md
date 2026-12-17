# Which rows belong in the denominator?

`TelemetryBounds.lean` separates the quality of recorded rows from coverage of
the expected population. It also constructs a conservative count interval:
proven violations form the lower bound, while unresolved candidates widen the
upper bound.

| Declaration | Bounded result |
| --- | --- |
| `observed_rows_alone_are_insufficient` | Good recorded rows cannot supply an omitted expected row. |
| `declared_counts_alone_are_insufficient` | Caller-declared field counts do not establish that the expected fields were actually checked. |
| `no_unknown_gives_equal_bounds` | The constructed lower and upper counts coincide when there are no unresolved candidates. |
| `one_unknown_refutes_identical_bounds` | One unresolved candidate makes those two constructed bounds different. |

The model takes the expected population, actual field inspection, proven
violations and unknown classifications as premises. It does not discover the
right denominator, authenticate an event, decide whether an action required
confirmation or show that a missing record is a violation. Equal bounds may be
justified by other evidence. They are not justified merely by printing the
same expression twice.

The Python companion checks finite step identifiers and field names and rejects
impossible count classifications. Neither implementation is a telemetry
collector or an audit of a real institution.
