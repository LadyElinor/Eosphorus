# CARE-001 · A disputed credit through a handoff

[Read the case](../cases/credit.md) · [Definitions and proofs](Care.lean) · [Checked examples](CareCases.lean) · [Source review](../integration/notes/CARE-001.md)

Run `bash formal/check.sh` with Lean 4.19.0. The new modules reuse Book II's actual transfer function. They model one award and competing reports of **one** credit. Never use this rule to add installments. The input is a dated snapshot with a fixed independent reviewer, outstanding objections and losses. The host supplies authenticated records and the authority of the reviewer.

## What the earlier records could express

Book II's ride receipt records a matter, revision, arrival and recording time. Two reports of 60 and 100 at the same times become identical if represented by that receipt. Book III can trace reliance and reconsideration but records no credited amount. The new model keeps a separate finding about money. Neither earlier case needs to change its own definition of delivery.

| Lean result | Scope |
| --- | --- |
| `later_filing` | Prepending a future filing leaves the earlier visible list unchanged. Visibility also checks the entire award and arrival no later than filing. |
| `conflict` | Any two visible reports differing on amount or arrival force a raw dispute, however many copies agree with either one. |
| `no_dispute_projection` | Under the explicit missing-or-one-number interpretation, no optional net yields the disputed state. This is a claim about that interpretation. |
| `omitted_report_reopens` | A ruling missing a visible report cannot clear a raw conflict. The rule also checks the reviewer, issue and filing times, and exact coverage in both directions. Repeated identical rows count once for coverage. |
| `reviewer_protected`, `separate_after` | A proposed transfer to the reviewer fails. Initially distinct payer and reviewer remain distinct after a step. |
| `chain_preserves` | With time and evidence fixed, any finite chain preserves the finding, reviewer, review date, opportunity deadline, objections, losses and call restriction. |
| `every_objection`, `disputed_after_chain` | Each outstanding objection keeps its reader regardless of credit. A disputed finding retains its reconciliation assignment across the chain. |

## Reading the output

Use `reviewAt` on a snapshot. A time before the current tenure needs an earlier case. The underlying `plan` computes on the given state. The payer owns follow-up. Missing credit calls for verification, a short balance for checking the remainder, excess for reconciliation and a dispute for independent examination. No state authorizes payment. The full-by-deadline flag uses arrival and accepts at least the award, so a surplus still needs separate work. A single report of 60 says the full amount is not established by that credit. It cannot settle the future.

The case rejects handoffs after the standing review date. At the earlier of that date and the opportunity deadline, outstanding work triggers an escalation flag. A timely exact credit can coexist with that flag. The flag supplies neither an escalation officer nor evidence that anyone acted. A proper review may need to start earlier.

Only one candidate ruling is considered. Its substantive correctness, supporting reasons, independence beyond distinct office IDs and absence of rival rulings require external checks. The reviewer's finding may differ from both reports. Late evidence that changes the basis calls for a fresh ruling. This model leaves objection disposal, multiple balance dates, intervening reversals, reviewer succession and practical access open. A transfer of follow-up provides no authority to send money or contact the person.
