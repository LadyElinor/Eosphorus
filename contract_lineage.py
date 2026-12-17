"""Separate current contract acceptance from historical reviewability.

The predicates here are deliberately structural.  They do not authenticate a
digest, supply a decoder, establish that a historical claim was true, or grant
authority under either contract version.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class ContractReceipt:
    contract_version: str
    archive_digest: str
    payload_digest: str
    verified_by_version: str
    retained: bool


def _present(value: str) -> bool:
    return isinstance(value, str) and bool(value.strip())


def current_accepts(
    receipt: ContractReceipt,
    *,
    expected_version: str,
    expected_archive_digest: str,
) -> bool:
    """Whether an exact receipt meets one supplied current contract."""

    return (
        _present(expected_version)
        and _present(expected_archive_digest)
        and _present(receipt.payload_digest)
        and receipt.contract_version == expected_version
        and receipt.verified_by_version == expected_version
        and receipt.archive_digest == expected_archive_digest
    )


def historically_reviewable(
    receipt: ContractReceipt, available_decoders: Iterable[str]
) -> bool:
    """Whether the retained receipt can be read under its own named contract.

    A decoder label is supplied evidence, not proof that the decoder is correct
    or that its output deserves belief.
    """

    decoders = frozenset(available_decoders)
    return (
        receipt.retained
        and _present(receipt.contract_version)
        and _present(receipt.archive_digest)
        and _present(receipt.payload_digest)
        and receipt.contract_version in decoders
        and receipt.verified_by_version == receipt.contract_version
    )


def same_payload(first: ContractReceipt, second: ContractReceipt) -> bool:
    """Compare retained payload identity without claiming archive identity."""

    return (
        _present(first.payload_digest)
        and first.payload_digest == second.payload_digest
    )

