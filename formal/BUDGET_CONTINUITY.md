# A budget must remember when it began

`BudgetContinuity.lean` models one authority grant with a supplied issue time,
inclusive time-to-live and cumulative operation cap. Four results establish a
narrow boundary.

| Result | Scope |
| --- | --- |
| `refreshed_at_query_is_live` | Stamping the grant with the query time makes it live at every query, so this procedure cannot observe expiry. |
| `fixed_issue_expires` | A fixed grant is inactive at the first tick after its inclusive TTL. |
| `local_checks_do_not_bound_cumulative_use` | Two requests can each pass when both are checked from zero although their combined use exceeds the cap. |
| `accumulated_use_blocks_second_full_request` | Carrying the first use into the next check blocks the second full-cap request. |

The eight finite examples include the issue tick, inclusive expiry, first late
tick, a cumulative rejection and the query-time refresh counterexample. The
companion Python model requires a stable grant identifier, but does not supply
persistence.

This is a consistency condition, not an authorization service. It assumes an
authentic issue time, one clock and complete use history. A process-local
counter can be lost at restart or split across workers. Cancellation,
delegation, partial rollback and concurrent reservations need a richer ledger.
The model says neither who may issue a grant nor whether the action is just.
