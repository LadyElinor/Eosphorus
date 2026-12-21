"""Separate successful retrieval from full review of a specified target.

Identity and reading coverage are externally established premises, not
conclusions derived from a URL, a title, or a server response.
"""
from dataclasses import dataclass
from enum import Enum


class Route(Enum):
    DIRECT = "direct"
    REDIRECT = "redirect"
    MIRROR = "mirror"
    RELATED = "related"
    UNKNOWN = "unknown"


class Coverage(Enum):
    NONE = "none"
    METADATA = "metadata"
    PARTIAL = "partial"
    FULL = "full"


@dataclass(frozen=True)
class Target:
    key: str
    revision: str

    def __post_init__(self):
        if not self.key.strip() or not self.revision.strip():
            raise ValueError("target key and revision must be specified")


@dataclass(frozen=True)
class RetrievalReceipt:
    requested: Target
    returned: Target | None
    route: Route
    identity_checked: bool
    coverage: Coverage

    @property
    def target_reviewed(self) -> bool:
        return (self.route in (Route.DIRECT, Route.REDIRECT, Route.MIRROR)
                and self.returned == self.requested
                and self.identity_checked is True
                and self.coverage is Coverage.FULL)

    @property
    def related_body_read(self) -> bool:
        """Contextual reading, not proof of independence or source truth."""
        return (self.route is Route.RELATED
                and self.coverage in (Coverage.PARTIAL, Coverage.FULL))
