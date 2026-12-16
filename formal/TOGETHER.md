# Can the whole group meet?

[Reading](../cases/thursday.md) · [Seven results](Together.lean) · [15 examples](TogetherCases.lean) · [Experiment](../integration/notes/CW-003.md)

Use one clock, a positive duration and a finite group. Supply each participant’s maximal free stretches after accounting for obligations, travel and confirmed relief, clipped to the session. [Respite.fits](Respite.lean) checks whether a meeting with a particular start and duration fits wholly in one stretch. Adjacent free minutes belong to the same stretch.

## The order of the questions

1. Can each person find some time? In `individual_summaries_fail` each reader has thirty uninterrupted minutes. The two calendars can coincide or be disjoint while preserving both summaries.
2. Can each pair find a time, possibly different for each pair? `shared_implies_pairs` proves that a common start supplies all those witnesses. Self-pairs are included so that an impossible individual request also fails.
3. Can one start serve everyone? With one free interval per person, `one_interval_suffices` proves the converse. Use the latest interval start. Each person must still have enough time left then, since that person can meet the last arrival. `latest_bound` and `latest_fits` supply the lower and upper bounds.
4. What if each person has two stretches? `pairs_can_miss_group` exhibits three calendars with different pairwise meetings and rules out **every** common start, including starts between the proposed sittings.

The existential timing predicate is vacuously true for an empty list. The worked `live` check requires at least two calendars, a matching number of affirmative choices, verified access and a specified feasible start. It assumes the choices correspond to the right people and format. Unknown access and refusal each prevent a positive answer for different reasons. Neither the time proof nor this check issues a grant or records attendance.

## The cost of a journey

`journey_limit` uses minutes from 5:30 p.m. Cover lasts until minute 120. The room is booked from minute 30 through the end of minute 89. For a start s and equal travel time t each way, require

- s ≥ 30 and s ≥ t,
- s + 45 ≤ 90 and s + 45 + t ≤ 120.

The travel constraints imply 2t ≤ 75. For any whole-minute trip of at most 37 minutes, starting at minute 37 works. A trip of 38 minutes fails. The [Python comparison](../integration/check_thursday.py) independently varies journey length in the Commonwealth runner. Both calculations assume a flexible start within the hour, immediate handover and no setup time. A fixed 6 p.m. start would instead cap the outward journey at 30 minutes.

Run `bash formal/check.sh` from the root. The optional comparison requires the pinned Commonwealth checkout described in the checkpoint.
