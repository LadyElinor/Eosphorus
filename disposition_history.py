"""Record procedural disposition separately from merits history.

Events are externally verified, ordered and bound to a single question.
The model neither decides legal effect nor supplies authority to close a case.
"""
from dataclasses import dataclass, replace
from enum import Enum


class Finding(Enum):
    SUPPORTS = "supports"
    REJECTS = "rejects"


class Action(Enum):
    CLOSE = "procedural-close"
    REOPEN = "procedural-reopen"
    SUPPORT = "merits-support"
    REJECT = "merits-reject"
    SET_ASIDE = "set-aside"


@dataclass(frozen=True)
class State:
    scope: str
    procedure_open: bool = True
    history: tuple[Finding, ...] = ()
    standing_finding: Finding | None = None

    def __post_init__(self):
        if not self.scope.strip():
            raise ValueError("scope must be specified")


@dataclass(frozen=True)
class Event:
    scope: str
    action: Action


def apply(state: State, event: Event) -> State:
    """Apply a stipulated event, not a determination of its legal meaning."""
    if event.scope != state.scope:
        raise ValueError("event scope differs from state scope")
    match event.action:
        case Action.CLOSE:
            return replace(state, procedure_open=False)
        case Action.REOPEN:
            return replace(state, procedure_open=True)
        case Action.SET_ASIDE:
            return replace(state, standing_finding=None)
        case Action.SUPPORT | Action.REJECT:
            finding = (Finding.SUPPORTS if event.action is Action.SUPPORT
                       else Finding.REJECTS)
            return replace(state, history=state.history + (finding,),
                           standing_finding=finding)
        case _:
            raise ValueError("unrecognized action")
