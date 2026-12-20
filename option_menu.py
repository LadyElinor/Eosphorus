"""Finite compatibility exercise for a witnessed outcome and alternative options.

A menu contains practically feasible outcomes at one specified occasion.
The caller supplies the candidate menus, not probabilities or legal grants.
An empty compatible family is inconsistent, not evidence of necessity.
"""
from collections.abc import Iterable
from enum import Enum


class Status(Enum):
    NECESSARY = "present in every compatible menu"
    POSSIBLE = "present in some but not all compatible menus"
    EXCLUDED = "absent from every compatible menu"
    INCONSISTENT = "no compatible menu"


def assess(observed: str, alternative: str,
           menus: Iterable[Iterable[str]]) -> Status:
    """Condition on the observed outcome, holding the occasion fixed.

    All supplied menus must refer to that same actor, object, occasion
    and meaning of practical feasibility. No completeness claim is made.
    """
    def identifier(value):
        return isinstance(value, str) and bool(value.strip()) and value == value.strip()

    if not identifier(observed) or not identifier(alternative):
        raise ValueError("outcomes require exact nonblank identifiers")
    compatible = []
    for menu in menus:
        if isinstance(menu, (str, bytes)):
            raise ValueError("each menu must be a collection of outcomes")
        options = tuple(menu)
        if not all(identifier(option) for option in options):
            raise ValueError("invalid outcome identifier")
        if observed in options:
            compatible.append(alternative in options)
    if not compatible:
        return Status.INCONSISTENT
    if all(compatible):
        return Status.NECESSARY
    if any(compatible):
        return Status.POSSIBLE
    return Status.EXCLUDED
