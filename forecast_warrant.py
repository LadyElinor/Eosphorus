"""Scope bound estimate claims and advisory review of consequential commitments.

Identities and findings are stipulated inputs. No proof of accuracy, source
independence, legal authority or exhaustive actual risks is inferred.
"""
from dataclasses import dataclass
from service_reform import nat, finding, keys


@dataclass(frozen=True)
class Scope:
    subject: int
    revision: int
    kind: str
    horizon: int
    accounting_basis: int

    def __post_init__(self):
        for value in (self.subject, self.revision, self.horizon, self.accounting_basis):
            nat(value)
        if self.kind not in ("appropriation", "lifecycle"):
            raise ValueError("unknown estimate kind")


def supports_scope(estimated: Scope, claimed: Scope):
    return estimated == claimed


@dataclass(frozen=True)
class Scenario:
    key: int
    adverse: bool
    cost: int
    independently_examined: bool | None

    def __post_init__(self):
        nat(self.key)
        nat(self.cost)
        if type(self.adverse) is not bool:
            raise ValueError("invalid scenario kind")
        finding(self.independently_examined)


@dataclass(frozen=True)
class Review:
    scope: Scope
    reviewed_scope: Scope
    now: int
    available_at: int
    valid_through: int
    limit: int
    required_scenarios: tuple[int, ...]
    scenarios: tuple[Scenario, ...]
    assumptions_challenged: bool | None
    roster_verified: bool | None
    lifecycle_complete: bool | None
    dissent_preserved: bool | None
    objections_resolved: bool | None
    exposure_authority: bool | None

    def __post_init__(self):
        if type(self.scope) is not Scope or type(self.reviewed_scope) is not Scope:
            raise ValueError("invalid scope")
        for v in (self.now, self.available_at, self.valid_through, self.limit):
            nat(v)
        keys(self.required_scenarios)
        if type(self.scenarios) is not tuple or any(type(s) is not Scenario for s in self.scenarios):
            raise ValueError("invalid scenarios")
        keys(tuple(s.key for s in self.scenarios))
        for v in (self.assumptions_challenged, self.roster_verified,
                  self.lifecycle_complete, self.dissent_preserved,
                  self.objections_resolved, self.exposure_authority):
            finding(v)


def screen(r: Review):
    scope_current = (supports_scope(r.reviewed_scope, r.scope)
                     and r.scope.kind == "lifecycle"
                     and r.available_at <= r.now <= r.valid_through)
    scenario_review = (r.roster_verified is True
                       and tuple(s.key for s in r.scenarios) == r.required_scenarios
                       and any(s.adverse for s in r.scenarios)
                       and any(not s.adverse for s in r.scenarios)
                       and all(s.independently_examined is True for s in r.scenarios))
    exposure = scenario_review and all(s.cost <= r.limit for s in r.scenarios)
    ordinary = (scope_current and exposure
                and all(v is True for v in (r.assumptions_challenged,
                                            r.lifecycle_complete, r.dissent_preserved,
                                            r.objections_resolved, r.exposure_authority)))
    return {"scope_current": scope_current, "scenario_review": scenario_review,
            "within_limit": exposure, "commitment_review": ordinary}
