# REPORTING-APPOINTMENT-001 — report scope and appointment scope

[Book III](../book/III/25-settlement.md) ·
[Python](../reporting_appointment.py) · [Lean](ReportingAppointment.lean) ·
[tests](../tests/test_reporting_appointment.py).

The inputs are supplied observations. Reporting district and publication
day describe the reporting record. An optional explicit appointment
district and nonempty half-open service interval describe a distinct
statement. Coverage tests that statement only. No coverage is not
a finding of absence, and coverage is not authentication, identity
resolution, verified current service, or proof of legal appointment.

Two invented observations with the same reporting district and
publication day differ in appointment district. No function of those
two reporting fields alone can correctly answer all such scoped
coverage questions. A record published after a service window can still
describe service in the earlier window. Publication-time availability
is a separate inquiry: the model assumes the record is already supplied.

The strongest objection is that a dated official report can itself
include explicit appointment evidence. Preserve that evidence rather
than discarding the report; its authority, actual date bounds, identity
and subsequent changes still require verification. The half-open
interval uses abstract discrete days; choose an appropriate convention
from the underlying evidence rather than inferring one from a date.

The finite examples, universal non-identifiability theorem and
missing-binding result establish only the modeled information limits.
