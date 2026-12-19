# ROUTE-001 · Notice to the responsible desk

[Lean](NoticeCoverage.lean) · [Python](../notice_coverage.py) ·
[Invented case](../cases/two-desks.md) · [Book III](../book/III/07-accountability.md#who-could-use-the-warning)

A supplied notice duty requires a particular content/version packet
to be received by any member of its authorized recipient set during
its effective interval, including both endpoints. The deadline is a
separately warranted last actionable receipt instant, not a decision
timestamp. Equal notice and decision ticks do not establish temporal
order. A verified flag requires resolution of relevant receipt disputes;
a disputed claim does not qualify as an established delivery. A checked receipt
matches exactly those four conditions. All declared duties are
covered iff each has a matching receipt. This is about evidence of
routing, not proof of subjective knowledge or of an adequate response.

- `matched_scope`: a matching receipt entails all of the specified conditions.
- `matched_strictly_before`: if the deadline precedes the decision,
  a matching receipt does too.
- `append_preserves_coverage`: adding records cannot remove coverage for a fixed
  set of requirements and a fixed assessment of each receipt.
- `same_summary_different_coverage` and `no_summary_classifier`: two
  histories with the same packet/time/verification projection (and same
  receipt count) differ on duty coverage. No classifier using only
  that projection can correctly decide both.
- `valid_alternate` and `late_or_wrong_packet`: a designated alternate
  at the boundary qualifies; a late or different packet does not.

The Python implementation returns uncovered supplied requirements,
not findings that delivery did not occur. Seven tests include exhaustive
small window/content/recipient/verification contrasts and 324 ordered
two-receipt append comparisons, and a same-tick counterexample. Empty requirements are vacuously covered
in the model; the Python constructor rejects inverted windows and empty
recipient sets. No proof of Python refinement is claimed.

An organization can assign a common intake desk or legally impute
notice to a principal. A sufficiently evidenced rule can make delivery
there relevant; the honest way to model it is through the approved
recipient set and appropriate window. It still does not prove personal
knowledge. Real cover arrangements may depend on tenure, emergency
delegation, classification, staffing and available time. If a receipt
is later discredited, or duties change, re-evaluate instead of invoking
the append theorem. A receipt is not proof of comprehension, choice,
execution, causation, fault or intent. No guarantee of actual delivery
or completeness of the declared requirements is established.
