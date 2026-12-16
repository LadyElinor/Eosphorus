# Which hour is free?

[Case](../cases/afternoon.md) · [Lean proofs](Respite.lean) · [16 examples](RespiteCases.lean) · [Upstream comparison](../integration/notes/CW-002.md)

Count whole minutes from the beginning of a known window. A free interval includes its start and excludes its end. Supply disjoint maximal stretches after merging blocked periods. Touching free intervals must be combined. The Lean model assumes this conversion. The [Python comparison](../integration/check_respite.py) separately checks the Commonwealth’s reported totals against a minute-by-minute calculation.

A missing **interruption history** yields unknown availability. A known empty interruption history leaves the full window free. A known empty list of **free stretches** means the opposite. In Lean, `audit none` preserves uncertainty and `audit (some [])` gives a negative answer. The requested duration must be positive.

## A bound for flexible plans

If each of k stretches has at most d − 1 minutes, their total is at most k(d − 1). Thus a larger total guarantees a stretch of at least d minutes. With two stretches and a 90-minute task, 178 minutes can be split 89 and 89. A total of 179 guarantees enough continuous time somewhere. It gives no guarantee about half past one.

| Result | What follows |
| --- | --- |
| `longest_bound` | Each listed stretch fits within the maximum length. |
| `scheduled_needs_stretch` | A feasible fixed appointment requires a sufficiently long stretch. |
| `total_bound`, `flexible_threshold` | A bound on fragmentation converts a sufficiently large total into a guarantee for a flexible start. |
| `closing_totals_lose_the_hour` | No function of usable minutes and maximum length alone decides feasibility for the specified appointment on every schedule. Moving one 150-minute interval suffices. |
| `missing_work_can_reverse` | For any known signed change in labor, an unrestricted missing change can make the combined change positive or negative. |

**Limits.** The final theorem uses arbitrary integers. With known bounds on missing work, add each endpoint to the known change before claiming uncertainty about its sign. For a known increase of 600, a saving of at most 500 elsewhere still leaves at least 100 extra minutes. The pinned packet format bounds each supplied labor figure. Both completions in the reading fit those bounds.

The calculation assumes reliable relief and describes a possible use of time. It cannot establish actual attendance, consent, fatigue, benefit or the value of competing uses. Include travel and handover time if needed. Run `bash formal/check.sh` from the root.
