# Restart, succession and cover

[The case](../cases/restart.md) · [Rules and proofs](Succession.lean) · [25 examples](SuccessionCases.lean)

This extension uses the [Book II transfer](CONTINUITY.md) for an open service and stores a separate review date. A log contains offers and their decision ticks in supplied order. The register represents a checkpoint after a prefix of that log.

| Result | Meaning |
| --- | --- |
| `resume` | Processing the remaining offers from that checkpoint gives the same register as processing the concatenated list. |
| `carry` | Every finite sequence preserves the review date, service deadline, objections, losses, call restriction and access requirements. |
| `exact_tenure` | A successful service check binds the approval to the supplied observation in this tenure, made no earlier than its start. |
| `retirement` | On a qualifying handoff an approval from the preceding tenure fails even with a newly supplied observation. |
| `disappearance_without_cover` | A current verified loss without a designated substitute yields an explicit gap. |
| `coordination_is_not_dispatch` | Routing follow-up to a coordinator blocks reliance on the unavailable office’s service papers. |

The restart result is a law of sequential processing. A wrong checkpoint or omitted entry can give a wrong answer consistently. It proves nothing about SQLite durability, authenticity, concurrent writers or whether a scheduler will run at the review date.

**Two clocks.** The ride mandate must remain live through the finish, including its last tick. Approval for starting and the coordinator’s appointment expire at the beginning of the stated expiry tick. The approval is bound to one service and observation. A changed proposal must receive a different revision. The model assumes that the approval and observation are genuine and still applicable. A fresh observation can report a failure.

**Two responsibilities.** The register preserves custody history. The routing check answers who can seek a substitute now. Supply one verified, still applicable absence report for the current act and tenure. Silence, an outage or loss of one vehicle alone cannot establish that the office is gone. The coordinator must be different, designated by the time of the reported loss, accepted by the inquiry time and still commissioned. With no usable cover the result is uncovered. The model never appoints an office or transfers funds.

Use `readyNow` when checking the ordinary route. `serviceEvidence` alone ignores disappearance. Neither check can confirm delivery. The code handles one open service, assumes an ordered log and uses externally supplied current evidence. It does not resolve competing appointments, rehabilitate an office, detect a duplicate dispatch or prove eventual rescue.

Run `bash formal/check.sh` from the repository root.
