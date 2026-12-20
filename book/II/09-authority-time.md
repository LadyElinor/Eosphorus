# The grant that came later

An archive can preserve every grant and still answer a historical question
incorrectly. Imagine an old commission at noon, its revocation at one and a
replacement at two. At three we ask what authority existed at half past
twelve. If the resolver selects the newest record in the completed archive,
the replacement says only that it had not yet been inserted. The correct
historical candidate is the old commission.

Continuity therefore requires more than retaining tombstones. Resolution must
be indexed by the time asked: among records for the reference, select the one
whose insertion has occurred and whose revocation and expiry have not. If two
records meet that rule, surface the overlap. Do not let sort order decide a
conflict in the authority history.

This is not permission to revive a revoked grant. At one the old commission is
already dead; between one and two there is a real gap; from two onward the new
commission may be the candidate. Nor does a temporal match prove authenticity,
legitimacy, scope or fitness for the proposed act. It keeps one narrower
promise: what came later does not erase what was in force earlier.

[The exercise](../../cases/future-grant.md) supplies the three times. The
[Lean model](../../formal/AUTHORITY_HISTORY.md) proves only the historical
selection boundary over supplied records.

> A later key may open the next door. It does not lock yesterday's door before it existed.

## The clock that does not restart

Imagine a committee that bars a member from the municipal meeting hall
for three days, then issues a new three-day order for the same exclusion.
Every order meets a three-day per-order limit. The person has nevertheless
been excluded for six days. A separate cumulative three-day limit for
the same subject, activity and window would have been crossed.

The second order may be legitimate on fresh evidence; that possibility
does not change how long access has been denied. An independently adopted
cumulative rule must specify its window, scope, exceptions and route of
review. A per-order rule alone does not imply that such a rule exists.

Count elapsed time once when two orders prohibit the same activity at the
same time. Keep gaps visible: two separated two-day restrictions may
burden four days without four uninterrupted days of exclusion. Preserve
separate orders and their individual authorities even when the durations
overlap. Conversely, restrictions affecting genuinely different activities
or people cannot simply be collapsed into one measure.

Ask whether the acts remain functionally equivalent when the descriptions
change, whether the person could actually exercise the right during a
nominal gap, and whether an emergency extension was independently
authorized and promptly reviewable. A time account does not supply facts
about actual access, necessity, disability accommodation, legality or
the harm suffered; nor does it warrant publishing sensitive identities.
A longer restriction can be warranted, and a shorter one can be unjust.

> A new order may change the reason. It does not give back the days.

[Accounting exercise](../../restriction_duration.py) ·
[Finite Lean counterexamples](../../formal/RestrictionDuration.lean)
