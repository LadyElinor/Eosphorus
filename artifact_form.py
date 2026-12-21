"""Scoped form receipts for an exact packet revision and requested form.

A checked component may establish that a form occurs within the packet;
a title or navigation label is not a checked component.
"""
from dataclasses import dataclass
from typing import Iterable, Literal

Disposition = Literal["established", "checked-absent", "unknown"]


@dataclass(frozen=True)
class ComponentObservation:
    packet_revision: str
    component: str
    requested_form: str
    contains_form: bool | None  # None = not established either way


def assess(packet_revision: str, requested_form: str,
           observations: Iterable[ComponentObservation] = (), *,
           complete_roster: bool = False) -> Disposition:
    """Premises: checked component identities and scoped semantic observations.

    Complete roster means independently established exhaustive enumeration,
    not a page count, title, collection label, or asserted attachment list.
    The result neither authenticates the contents nor proves execution.
    """
    if any(not isinstance(s, str) or not s.strip()
           for s in (packet_revision, requested_form)):
        raise ValueError("nonblank packet revision and form required")
    if type(complete_roster) is not bool:
        raise TypeError("complete_roster must be boolean")
    seen = set()
    values = []
    for obs in observations:
        if not isinstance(obs, ComponentObservation):
            raise TypeError("component observation required")
        if (obs.packet_revision, obs.requested_form) != (packet_revision, requested_form):
            raise ValueError("observation is out of scope")
        if not isinstance(obs.component, str) or not obs.component.strip():
            raise ValueError("nonblank component required")
        if obs.component in seen:
            raise ValueError("duplicate or conflicting component observation")
        seen.add(obs.component)
        if obs.contains_form is not None and type(obs.contains_form) is not bool:
            raise TypeError("observation must be true, false or unknown")
        values.append(obs.contains_form)
    if any(v is True for v in values):
        return "established"
    if complete_roster and all(v is False for v in values):
        return "checked-absent"
    return "unknown"
