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
