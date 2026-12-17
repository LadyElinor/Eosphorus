"""Small executable model of detector-family counting.

This does not import or score EthicsCouncil. It isolates one inspected rule:
counting only a receipt's primary family can split receipts whose recorded
family sets overlap. Empty family sets remain unknown, not independent.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Receipt:
    lens: str
    primary_family: str = "unclassified"
    all_families: tuple[str, ...] = ()


def primary_bucket(receipt: Receipt) -> str:
    """Reproduce the inspected primary-family/unclassified-lens grouping."""
    if receipt.primary_family == "unclassified":
        return f"unclassified::{receipt.lens}"
    return receipt.primary_family


def primary_count(receipts: tuple[Receipt, ...]) -> int:
    return len({primary_bucket(receipt) for receipt in receipts})


def family_component_count(receipts: tuple[Receipt, ...]) -> int:
    """Count components using every recorded family.

    Receipts without a recorded family stay separate. The result corrects a
    known shared-family split but makes no inference about missing lineage.
    """
    remaining = set(range(len(receipts)))
    components = 0
    while remaining:
        frontier = {remaining.pop()}
        while frontier:
            current = frontier.pop()
            families = set(receipts[current].all_families)
            if not families:
                continue
            joined = {
                other for other in remaining
                if families.intersection(receipts[other].all_families)
            }
            remaining.difference_update(joined)
            frontier.update(joined)
        components += 1
    return components


def comparison() -> dict[str, int]:
    receipts = (
        Receipt("institutional", "consent", ("consent", "surveillance")),
        Receipt("care", "surveillance", ("surveillance",)),
    )
    return {
        "primary_family_count": primary_count(receipts),
        "all_family_component_count": family_component_count(receipts),
    }


if __name__ == "__main__":
    print(comparison())
