# SCOPED-DISPLAY-001 — a blank region is not a zero

[Book III](../book/III/25-settlement.md#the-map-and-the-territory-examined-scoped-display-001) · [Lean](ScopedDisplay.lean) · [Python](../scoped_display.py) · [Tests](../tests/test_scoped_display.py)

Fix a named index version, window, unit and inclusion rule. A selected
cell has either a supplied nonnegative count or no supplied count. An
unselected cell is outside the display, even when some other index has
records about it. Distinguish these three cases; the type admits a numeric
zero only in the counted case. Every selected and supplied cell can be
complete while the display omits other cells.

The final Lean counterexample is deliberately elementary: two possible
unobserved event totals produce the same displayed index count when no
constraint connecting the count to all events is stipulated. It does
not establish that hidden events actually happened. The other results
are consequences of the typed classifier, not geographic or empirical
theorems. The test exhausts 512 three-cell assignments; malformed input
is rejected. This model does not authenticate scope, count, or selection,
and does not establish the roster's completeness.

Strong objection: a reliably exhaustive administrative census may
support a zero in its defined domain. That conclusion requires the
census warrant, including inclusion, time, deduplication, accuracy and
missing-record checks; it does not follow from a rendered number alone.
A count of case mentions can exceed the unique case count when several
places occur in one case. Administrative geography, legal jurisdiction,
historic borders and the area in which an event occurred may differ.
Report the counting and mapping rules and preserve non-geocodable rows.
