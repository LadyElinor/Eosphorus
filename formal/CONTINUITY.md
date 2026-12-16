# Continuity of responsibility

[Book II · Who owes the ride?](../book/II/02-ride.md) · [Definitions and proofs](Continuity.lean) · [Worked cases](Ride.lean) · [Book I proofs](README.md)

An office may owe a response after it has lost the means or authority to perform the service. This model asks who must follow up, what the available evidence says about delivery, and when to examine the backup. These questions have different answers.

Run `bash formal/check.sh` at the repository root with the pinned Lean 4.19.0 toolchain. The script builds the modules in order in a temporary directory, treats warnings as errors and checks the axiom reports for `sorryAx`. The 21 new named results below are in `Eosphorus.Continuity`. The 50 `example` declarations in `Eosphorus.Ride` include both computations and a proof covering every start time.

## One open promise

Book I's `Office.pass` updates a work item using a supplied Boolean. In Book II, use `transfer`. It calls the earlier operation only after the offer qualifies. A duty has one current owner for follow-up. Having a unique, continuing office is an assumption built into this representation. Several offices may still owe separate duties.

For a transfer at tick **t**, name the proposed successor and supply the following evidence.

| Check | Required on the supplied record |
| --- | --- |
| Acceptance | A different successor accepts this officer–matter–revision assignment from the current owner, naming its current tenure number. The record falls between that tenure's start and t. |
| Authority | The grant has been recorded by t. The named act is covered from t through t + service. Expiry is inclusive. A revocation takes effect immediately. |
| Capacity | Staff are confirmed by t and committed through the finish. Any known loss must fall strictly after it. Every listed dispatch requirement has a matching access interval known by t and covering t. |
| Time | The tenure has begun. Service and backup durations are positive. Starting the entire service at t permits completion by the original deadline, inclusive. |

The backup need not still be feasible for a transfer to qualify. A two-tick primary can qualify at 8 for a deadline of 10 even though a four-tick backup has already expired. That exposure is a reason to examine the fallback **earlier**.

### What survives a sequence of transfers?

| Declaration | Conclusion |
| --- | --- |
| `live_iff`, `authority_through_finish` | The Boolean mandate check agrees with Book I's `InForce`. Both endpoints suffice for each intervening tick because this grant is one interval with at most one permanent revocation. |
| `accepted_scope`, `four_conditions`, `owner_changes_iff` | Acceptance supplies the scoped record. Qualification is exactly the conjunction in the table. Exactly a qualifying offer changes the owner. |
| `sender_retains`, `no_late_transfer`, `lost_capacity_blocks` | Any failed condition preserves the entire duty. Finishing late and a known staffing loss at or before finish each suffice for failure. |
| `shared_dispatch`, `disjoint_windows` | Each required key has a witness at the chosen common time. If all matching windows for one key end by a cut and all for another begin after it, no time can transfer the duty under that offer. |
| `chain_preserves_work`, `chain_preserves_limits` | Across any finite list of attempts the matter, revision, due time, objections, losses, durations, dispatch requirements and call restriction survive. Tenure number and tenure start never decrease. |
| `no_replay`, `failed_reassignment_keeps_successor` | After a successful transfer the same offer cannot move the duty again, even after a return to its first owner. A failed next transfer leaves the successor responsible. |

**Why remember a tenure?** Let local send to regional at 5, and regional back to local at 6. At 7 the original sender, proposed recipient, work, deadline and grant can all match again. The old acceptance names tenure 0. The local office is now in tenure 2. Each success adds one and a rejection leaves the number alone. This proves the obstruction for an arbitrary intervening chain. A rejected offer has not been consumed and may be reconsidered while still current.

**Why require a common time?** In the two-key case one key ends at 5 and the other starts at 6. Every candidate tick lies on one side of that cut. Either the second key is unavailable or the first has gone. Each key separately has a usable time. Extending access to the first key makes 6 work in the example with the vehicle still present.

## Review the current owner's position

At each review supply the current resources and, if available, a single receiving record. `delivery` accepts only the same matter and revision with arrival ≤ recording ≤ review time. Classify by **arrival**. An arrival at 10 reported at 12 counts as on time when read at 12. At 11 the same record yields `unknown`. A late report can document timely delivery.

`followUp` returns the first applicable answer below. It has no side effects.

| Situation | Answer |
| --- | --- |
| Review before the tenure began, or zero backup duration | `invalid` |
| An admissible record of on-time or late arrival | `checkLoss` |
| Last possible backup start | `reviewBackup` even if the primary appears viable |
| Earlier than that | `monitor` if viable, otherwise `reviewBackup` |
| Later than that | `primaryOnly` if viable, otherwise `escalate` |

| Declaration | Conclusion |
| --- | --- |
| `last_backup_check`, `lost_backup_escalates` | At a valid review with unknown delivery, review the backup at its boundary. Afterward escalate if the primary is also unviable. |
| `future_receipt_is_unknown`, `transfer_cannot_change_delivery` | A future record cannot establish arrival at this review. Changing the responsible office cannot change the classification of the same receipt at a fixed time. |
| `stop_commutes`, `refusal_keeps_review`, `no_calls_after_handoffs` | With the other inputs fixed, stopping calls before or after transfer gives the same duty. Review is unchanged. The phone consent check stays false across any finite chain after a stop. |

In the worked ride the regional office qualifies at 5. At 6 it loses the van. At 7 the fallback would be late. At 12 the arrival record confirms a late trip. The recorded objection and loss are still on the file. The rider who declined calls retains the review at 6. A successful phone consent check alone never authorizes a call.

## Where the proof stops

- **Inputs.** Assume reliable identities, a unique promise per matter and revision, one clock, ordered observations and honest evidence available at each review. Supply only losses and revocations already known, including announced future changes. The program cannot reconstruct what a desk actually knew. A receipt is assumed authentic and about a real event. Conflicting reports need a separate inquiry.
- **Capacity.** Access means availability at dispatch. Enter continuing needs in the staffing commitment. A missing requirement goes unchecked. Duplicate key identifiers can share a witness. No reservation prevents two cases from claiming one vehicle. See [Book I's competing promises](../cases/hearing.md#the-promise-made-twice).
- **Contact.** A supplied consent is scoped to office, matter, revision and interval. It can still match a returning office within that interval unless calls were stopped. Only acceptance has a tenure number. The model has no re-consent, alternative channel or emergency exception. It cannot stop somebody using an outside phone.
- **Time and performance.** Each review assumes the full task remains to do. Include decision and setup time in the estimates. There is no timer, dispatch, partial progress, new grant, automatic repair or closure. The checks do not ensure anyone will review on time, that the backup exists or that delivery restored the lost opportunity.
- **Responsibility.** Transfers preserve what was already recorded. Adding losses, dissolving offices, protecting an appeal after a deadline, or distributing responsibility among several parties requires further rules. A name can remain on a file indefinitely while nothing is done.

The [source note](../SOURCES.md#book-ii) distinguishes this proposal from the earlier Commonwealth example. No equivalence between implementations is assumed.

[What if two receiving records disagree?](CARE.md) The payment case keeps a dispute open across a transfer.

[Succession](SUCCESSION.md) adds a separate review date, approval bound to the current tenure, and a response to verified disappearance. The register can retain the last owner while the current coordination role is uncovered.
