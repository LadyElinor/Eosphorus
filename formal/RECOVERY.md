# Recovering a record without recovering permission

[Book II · The sealed drawer](../book/II/06-recovery.md) · [Definitions and proofs](Recovery.lean) · [Worked cases](RecoveryCases.lean) · [AD-001 comparison](../integration/notes/AD-001.md)

The model separates an archive from the grant used by one audience to read it. A store contains an observation, objection and receipt plus an authority generation. Revocation advances that generation. Restart means reopening the same store and does not alter it.

| Declaration | Conclusion |
| --- | --- |
| `restart_preserves_archive`, `restart_preserves_generation` | Reopening the same store changes neither its archive nor its authority generation. |
| `revocation_preserves_archive` | Revocation does not erase the historical record. |
| `old_grant_dies`, `restart_does_not_revive` | A grant bound to the prior generation cannot read after revocation, including after restart. |
| `fresh_generation` | Any grant live after revocation names the new generation. |
| `custody_is_not_permission` | The custodian can retain the same archive while the old policy audience receives nothing. |

The six examples include a live old grant, revocation, restart, a fresh grant and expiry at the boundary. Run `bash formal/check.sh` from the repository root.

## Where the proof stops

The supplied generation is assumed to be authoritative. The archive is assumed durable and accurate. `operatorRecord` represents a separately trusted custodian and does not justify who should hold that role. A compromised host, forged credential, truncated database or unlawful retention lies outside the model. The proof establishes no consent to contact a person, no right to reuse evidence for another purpose and no adequacy of repair.
