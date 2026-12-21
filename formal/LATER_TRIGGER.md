# LATER-TRIGGER-001 · A clock tied to the later of two events

[Book III](../book/III/26-the-warrant-that-expires.md#which-event-starts-the-clock-later-trigger-001) ·
[Python](../later_trigger.py) · [Lean](LaterTrigger.lean)

Assume common nonnegative integer event dates, an inclusive elapsed
threshold after a fixed nonnegative integer duration, and no amendment,
extension, early termination, suspension or outside limit. Both events
are assumed to have eventual dates for the possible-completion
argument. A missing observation is not an assumed date or evidence
that the event occurred. It leaves open dates before or after cutoff;
no upper bound or ordering between the two events is presumed.

| Result | Conditional meaning |
| --- | --- |
| `later_rule`, `exact_dates` | Both durations must elapse; equivalently the later date plus duration is at or before cutoff. |
| `early_known_date`, `early_origin` | A checked lower bound can rule out maturity even with missing dates. |
| `reached_known_date_not_enough`, `unknown_second_ambiguous` | When one known anchor plus duration is reached, missing the other date permits two completions with opposite judgments. |
| `same_first_different_result`, `no_first_only_classifier` | Identical first date, duration and cutoff can fit opposite results even when both events already occurred by cutoff. |

Python mirrors the finite rule and returns an unresolved value for
missing dates that do not already force a negative result. Seven tests
include 256 exact-date combinations and 240 partial-date inputs with
explicit possible completions, symmetry, zero duration, threshold
equality and invalid inputs. These are finite tests, not a refinement
proof. An unknown future date is not the same as a verified conclusion
that the event never occurs.

This is not calendar-year arithmetic, an interpretation of a legal
instrument, or an authorization. Evidence that the other date is no
later than a known bound can resolve the question without its exact
value. A verified fixed outside deadline or a binding rule using
another trigger changes the model. A clock threshold is also not
a certificate of completed remediation, compliance, an official
termination or continuing authority. A missing triggering event may
require its own separate duty to investigate delay.
