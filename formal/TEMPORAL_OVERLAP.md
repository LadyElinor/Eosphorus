# Temporal overlap (TIME-001)

[TemporalOverlap.lean](TemporalOverlap.lean) considers supplied inclusive
natural-number time bounds on the effective start and end of two
uninterrupted periods. A feasible period has ordered endpoints inside
their respective bounds. Each period must admit at least one such choice.
Choices in the two periods are otherwise independent.

- Possible overlap: each earliest start is no later than the other
  latest end. Choosing both widest periods supplies a witness.
- Possible strict separation in one direction: the first period's
  earliest feasible end (maximum of its lower bounds) is earlier than
  the second period's latest feasible start (minimum of its upper bounds).
- Guaranteed overlap: neither direction of strict separation is possible.

The four named Lean results cover possibility, strict separation,
guarantee and an explicit ambiguity. The Python classifier implements
the three dispositions and rejects infeasible, missing and non-integer
bounds. Its exhaustive small-bound regression checks 7,225 ordered pairs
of feasible bounds against all independent endpoint completions. This
is a finite test, not a proof of refinement.

A single day in an inclusive day-index model counts as overlap, not
necessarily shared working hours. A half-open period, an instantaneous
event, fragmented service, unknown endpoints or correlated endpoint
choices need different treatment. A directory appearance, report date,
publication date or signed filing is not automatically an effective
endpoint. No source authentication, role identity, causal inference,
exercise of authority, coordination or wrongdoing is established.

If independent evidence constrains the joint assignment, use those
constraints instead: an independent-choice witness may be inadmissible
under such evidence. Even in this case an overlap guaranteed by the
larger independent set remains guaranteed on a nonempty subset.

[Invented case](../cases/two-appointments.md) ·
[Book III](../book/III/08-coverage.md#when-the-dates-overlap)
