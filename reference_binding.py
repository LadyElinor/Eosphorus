"""Toy direct-reference receipt; identity is not evidence authenticity."""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from typing import Iterable


@dataclass(frozen=True)
class Record:
    identifier: str
    claim: str
    sources: tuple[str, ...]


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def record_digest(record: Record) -> str:
    return _digest([record.identifier, record.claim, record.sources])


def bound_digest(record: Record, sources: Iterable[tuple[str, str]]) -> str:
    """Bind exact text for each direct ID, rejecting unresolved/ambiguous IDs.

    Reference order is retained as part of the record. Unreferenced source
    bodies are not covered; nested references are not followed.
    """
    if len(set(record.sources)) != len(record.sources) or any(not s for s in record.sources):
        raise ValueError("blank or repeated reference")
    index: dict[str, str] = {}
    for key, body in sources:
        if key in index:
            raise ValueError("duplicate source identity")
        index[key] = body
    if any(key not in index for key in record.sources):
        raise ValueError("unresolved reference")
    return _digest([record_digest(record), [(key, index[key]) for key in record.sources]])


def status_index(rows: Iterable[tuple[str, str]]) -> dict[str, str]:
    """Return explicit statuses by unique identity in one supplied register.

    This is neither a historical transition rule nor proof the register is
    authoritative or complete. A missing key remains unknown; no status is
    assigned from row position. Reject duplicates, even agreeing ones.
    """
    index: dict[str, str] = {}
    for key, status in rows:
        if not isinstance(key, str) or not key.strip() or key in index:
            raise ValueError("blank or duplicate subject identity")
        if status not in ("listed", "removed", "context"):
            raise ValueError("unrecognized status")
        index[key] = status
    return index


def listed_ids(rows: Iterable[tuple[str, str]]) -> frozenset[str]:
    """The explicitly listed subjects, not an exhaustive list of all subjects."""
    return frozenset(key for key, status in status_index(rows).items()
                     if status == "listed")


@dataclass(frozen=True)
class ProceedingKey:
    authority: str
    entity: str
    instrument: str
    scope: str

    def __post_init__(self) -> None:
        if any(not isinstance(s, str) or not s.strip()
               for s in (self.authority, self.entity, self.instrument, self.scope)):
            raise ValueError("each canonical proceeding coordinate must be supplied")


@dataclass(frozen=True)
class TerminationObservation:
    key: ProceedingKey
    available: int
    kind: str
    source: str


def termination_evidence(
    key: ProceedingKey, cutoff: int, observations: Iterable[TerminationObservation]
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Return separate supplied report and instrument source IDs as of cutoff.

    Only observations independently classified as terminal-disposition
    evidence belong here. An empty result is not evidence of continuation,
    and a nonempty result is not a finding of current legal effect.
    """
    if not isinstance(key, ProceedingKey) or type(cutoff) is not int or cutoff < 0:
        raise ValueError("expected canonical key and nonnegative exact cutoff")
    reports: set[str] = set()
    instruments: set[str] = set()
    for row in observations:
        if (not isinstance(row.key, ProceedingKey)
                or type(row.available) is not int or row.available < 0
                or row.kind not in ("report", "instrument")
                or not isinstance(row.source, str) or not row.source.strip()):
            raise ValueError("invalid observation")
        if row.key == key and row.available <= cutoff:
            (reports if row.kind == "report" else instruments).add(row.source)
    return tuple(sorted(reports)), tuple(sorted(instruments))
