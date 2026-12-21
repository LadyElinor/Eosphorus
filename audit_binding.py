"""Bind a supplied audit to exact occurrences in one declared snapshot.

This is a structural receipt. The caller supplies canonical occurrence IDs,
content fingerprints and an independently warranted audit-rule identity.
No audit conclusion is recomputed; matching is not authentication.
"""
from dataclasses import dataclass
from collections.abc import Iterable


def _identifier(value: str) -> bool:
    return isinstance(value, str) and bool(value) and value.strip() == value


@dataclass(frozen=True)
class RecordKey:
    snapshot: str
    occurrence: str
    body: str  # exact canonical content or independently checked fingerprint

    def __post_init__(self) -> None:
        if not all(_identifier(x) for x in (self.snapshot, self.occurrence, self.body)):
            raise ValueError("missing or malformed record coordinate")


@dataclass(frozen=True)
class AuditRow:
    key: RecordKey
    rule: str
    scaffold: bool
    source_gap: bool


def bind_audit(records: Iterable[RecordKey], audit: Iterable[AuditRow],
               *, snapshot: str, rule: str) -> tuple[AuditRow, ...]:
    """Return audit rows in input order, only for exact one-to-one coverage.

    Missing, duplicate, surplus, wrong-body, wrong-snapshot or wrong-rule
    rows are rejected. A duplicate occurrence with a new body is not a
    second record in this declared snapshot. An empty declared packet may
    close structurally; it is never evidence about an unobserved population.
    """
    if not _identifier(snapshot) or not _identifier(rule):
        raise ValueError("declare snapshot and audit rule")
    records = tuple(records)
    by_occurrence: dict[str, RecordKey] = {}
    for key in records:
        if not isinstance(key, RecordKey) or key.snapshot != snapshot:
            raise ValueError("record outside snapshot")
        if key.occurrence in by_occurrence:
            raise ValueError("duplicate declared occurrence")
        by_occurrence[key.occurrence] = key
    checked: dict[str, AuditRow] = {}
    for row in audit:
        if not isinstance(row, AuditRow) or not isinstance(row.key, RecordKey):
            raise ValueError("invalid audit row")
        if (row.rule != rule or type(row.scaffold) is not bool
                or type(row.source_gap) is not bool):
            raise ValueError("wrong rule or invalid flags")
        occurrence = row.key.occurrence
        if occurrence in checked:
            raise ValueError("duplicate audit occurrence")
        if by_occurrence.get(occurrence) != row.key:
            raise ValueError("audit does not bind declared record")
        checked[occurrence] = row
    if checked.keys() != by_occurrence.keys():
        raise ValueError("unaccounted declared record")
    return tuple(checked[k.occurrence] for k in records)
