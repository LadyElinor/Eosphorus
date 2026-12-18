# Can two approvals spend one remainder?

[Case](../cases/reservation.md) · [Definitions and proofs](Reservation.lean) · [19 examples](ReservationCases.lean) · [Mutation probes](check_reservation.py)

The model covers one indivisible remainder. A slot names an award, including its revision and recipient, and the outstanding amount. The destination is deliberately absent from the key. In the [selection case](SELECTION.md), 51 and 83 compete for the same forty.

A request carries the case, the route file available at reservation, the earlier choice, the time of the attempt and an optional approval. The approval must bind the exact choice, including the cited evidence. The model assumes an external authority checked the commission. Choice ≤ approval ≤ attempt ≤ expiry. Revocation takes effect at its recorded tick. The earlier comparison must still stand.

| Result | Scope |
| --- | --- |
| `no_approval` | A request without approval cannot acquire a hold. |
| `accepted_has_current_basis` | An acceptance names the chosen instruction, belongs to the slot and passes the comparison at the attempt. |
| `held_blocks_batch` | Starting with a hold prevents every subsequent request in that batch from acquiring another. |
| `at_most_one` | Starting empty, a sequential batch admits at most one instruction, including across retries and changes of destination. |

The last proof works by induction. Rejection leaves the remaining requests to consider. Acceptance leaves the slot occupied for the rest of the batch. A system using this argument must serialize the check and reservation, persist the hold across restart and share it across desks. The split-register example accepts twice. The model supplies no distributed implementation.

## What can defeat this design?

- Reversing two eligible requests changes the winner. The bound says nothing about priority or fairness.
- A new revision or amount creates a different key. Reconcile any earlier hold before opening a replacement. Installments, releases, returns and cancellation require a richer history.
- A lost acknowledgment leaves execution unknown. The hold can persist forever. The proof establishes no deadline for resolution and no evidence of a credit.
- An invalidated administration needs an explicit terminal rule for every
  pending hold. Merely recording that the administration is invalid does not
  say whether its cases are released, permanently burned or forbidden from
  later transmission. A later burn must also be idempotent. These lifecycle
  rules are outside the present two-state occupancy proof.

Run `bash formal/check.sh` from the root. After compiling the proofs, the check extracts the production definitions and fixtures into temporary Lean files. It removes the occupancy check or the exact choice check, one at a time. Each baseline proposition must evaluate to true and the corresponding weakened proposition to false. A compile error fails the check. The test uses Python and the same Lean compiler as the proof suite.
