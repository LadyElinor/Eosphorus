"""A small temporal boundary for authority records.

The records in this module are invented.  They model one narrow requirement:
a record inserted later must not erase the grant that was active at an earlier
query time.  The module does not authenticate records, confer authority, or
decide whether a grant was legitimate.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class GrantInterval:
    grant_id: str
    ref: str
    inserted_at: int
    revoked_at: int | None = None
    expires_at: int | None = None

    def active_at(self, tick: int) -> bool:
        return (
            self.inserted_at <= tick
            and (self.revoked_at is None or tick < self.revoked_at)
            and (self.expires_at is None or tick < self.expires_at)
        )


def resolve_at(
    records: tuple[GrantInterval, ...], ref: str, tick: int
) -> GrantInterval | None:
    """Return the unique record active for ``ref`` at ``tick``.

    An overlap is rejected instead of selecting whichever record happens to
    sort last.  Absence is kept distinct from a grant.
    """
    active = tuple(record for record in records if record.ref == ref and record.active_at(tick))
    if len(active) > 1:
        raise ValueError("multiple active grants for one reference at query time")
    return active[0] if active else None
