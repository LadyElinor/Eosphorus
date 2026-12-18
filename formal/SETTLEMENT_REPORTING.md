# Settlement and its projection

[SettlementReporting.lean](SettlementReporting.lean) isolates an event
projection that sets a flag and increments a counter. A repeated observation
leaves the flag unchanged but increases the count again. A projection
that checks event receipt before incrementing is idempotent for that event.
The premise is correct durable identity of the event; the model does not
authenticate a chain, handle reorganizations or implement transactional storage.

A separate, Boolean guard model follows the pinned demo's rules for accepted,
completed, settled and expired. An accepted, unfinished, unsettled, expired
job can satisfy both completion and refund guards. Completion disables refund;
refund disables completion. The next accepted transition matters. This is
not a Solidity verification, assurance of payment, or an argument that a
particular deadline rule is just. The Python test and [source checkpoint](../integration/notes/ESCROW-001.md)
distinguish the observed projection from on-chain settlement and real service.
