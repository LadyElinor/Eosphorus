# CARE-002 · Can the earlier choice still stand?

[Read the case](../cases/choice.md) · [Definitions and proofs](Selection.lean) · [Examples](SelectionCases.lean) · [Source review](../integration/notes/CARE-002.md)

Run `bash formal/check.sh` from the repository root with Lean 4.19.0. The six results live in `Eosphorus.Selection`. The 30 examples reuse the fictional [CARE-001](CARE.md) case.

## What is checked

1. Reconstruct the finding for the tick under examination. Only an agreed shortfall supplies a positive remainder. Missing, disputed, exact and excess balances yield no candidate here. Their follow-up differs in CARE-001.
2. Enumerate confirmations in the supplied file. Match the exact award, including revision and person, and the remainder. Require issue by filing, filing by the tick, inclusive expiry and no live objection for the destination. Remove duplicate instructions.
3. Check the recorded office and tenure. Require a selection during the tenure, no later than the second check. The chosen instruction must be listed. Each exact confirmation cited must be in the file and usable at the first tick.
4. Compare the cited instructions with the complete eligible instructions at each tick. Permutation equality permits reordering but rejects omission, substitution and duplicate counting. A renewed confirmation can support the same instruction at the second tick.

| Result | Consequence |
| --- | --- |
| `coverage` | A successful audit gives both permutation witnesses. |
| `omission` | Leaving out an eligible instruction from either date defeats the audit. |
| `dated_citation` | Each citation in a successful record was retained, filed in time, unexpired at selection and for the then outstanding amount. |
| `changed_menu` | A difference between the two sets of eligible instructions precludes reuse of the comparison. |
| `changed_amount` | Substituting a new amount leaves the destination objection test unchanged. |
| `challenged` | One matching live objection in the file blocks use of a confirmation for that destination. |

## Boundaries

`stands` asks about the continued adequacy of a recorded comparison. It neither selects a preferred option nor authorizes, executes or verifies payment. A fresh choice can be appropriate even when an older comparison passes. The office still owes reasons for preferring one destination, including any relevant preference of the person affected.

The test compares two snapshots. A temporary change between them can go undetected. Dates are discrete. A filing at the selection tick is allowed if the selection cites that exact record. Use finer time units when sequence within a tick matters. Preserve original records for historical queries. An earlier owner requires an earlier case snapshot. The two different remainder examples are separate histories of one credit, never a sum of installments.

A file here contains independently authenticated confirmations and blocking objections. A clearance date means an independently verified disposition became available strictly after the objection. Multiple objections are checked separately. A tip awaiting authentication needs its own reader and falls outside this type. The code cannot authenticate a verifier, detect an entirely withheld file, establish the merits of an objection or decide what a real person intended. Even identical eligible lists may rest on the same missing information.
