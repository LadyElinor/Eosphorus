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

## Screening and reference review

`screening_joint_counts_iff` proves sharp joint count bounds in the
two-stratum completion model: the number of additional positives among
unresolved flagged units and the number among unresolved unflagged units
can vary separately over their entire supplied intervals. Every integer
pair in the rectangle is attainable **in this count model**. The finite
examples hold eight confirmed flags fixed while the missed count can be
zero or 92. This is not an estimate of either world.

The [screening bounds exercise](../screening_bounds.py) also retains the
complementary counts of non-target units within each stratum; across
those four counts not every combination of marginal endpoints is
possible. A valid stratum partition, reference classification and
denominator are external premises. The theorem neither authenticates
the underlying labels nor verifies the Python parser or sampling design.

## Composition is not a subgroup rate

Even when every case and the total eligible population are known, the
subgroup populations may remain unknown. `same_composition_opposite_rates`
constructs two such populations with identical complete affected counts and
overall population but opposite subgroup rate orderings.
`subgroup_rate_comparison` proves the cross-multiplied equivalence between
a higher rate in A than in B and a greater share of affected cases in A than
A's share of the population. For the ratio interpretation, both subgroup
populations and the total affected count must be positive. Zero affected
cases have no meaningful case share.

The Python `composition_rates` exercise uses exact rational arithmetic
and rejects absent or invalid subgroup populations. These are arithmetic
results, not evidence of discrimination or of causal exposure. The
population partition, period, eligibility and outcome classification must
be independently warranted. Repeated events per person require a
different denominator. No Python-to-Lean refinement is proved.
