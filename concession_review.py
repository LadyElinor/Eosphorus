"""Advisory concession review; claims are supplied, not authenticated.

All currency values are nonnegative integer minor units except signed,
comparable risk-adjusted NPV differences. No discount model is inferred.
Clock ticks in the cash audit are integers with a shared [start, end) window.
"""
from dataclasses import dataclass
from fractions import Fraction
from math import prod

DIMENSIONS = (
    "baseline", "valuation", "risk", "flexibility", "generations",
    "incidence", "governance", "exit",
)
GATES = (
    "independent_baseline", "comparable_valuation", "sensitivity",
    "adaptability", "safeguards", "authority",
)


def natural(value, name):
    if type(value) is not int or value < 0:
        raise ValueError(f"{name} must be a nonnegative integer")


def nullable_natural(value, name):
    if value is not None:
        natural(value, name)


def finding(value, name):
    if value is not None and type(value) is not bool:
        raise ValueError(f"{name} must be true, false or None")


@dataclass(frozen=True)
class Review:
    grades: tuple[int | None, ...]
    independent_baseline: bool | None
    comparable_valuation: bool | None
    sensitivity: bool | None
    adaptability: bool | None
    safeguards: bool | None
    authority: bool | None
    risk_adjusted_delta: int | None
    revision: int
    audited_revision: int | None

    def __post_init__(self):
        if type(self.grades) is not tuple or len(self.grades) != len(DIMENSIONS):
            raise ValueError("exactly eight grades in DIMENSIONS order required")
        for grade in self.grades:
            if grade is not None and (type(grade) is not int or grade not in (0, 1, 2)):
                raise ValueError("grades must be 0, 1, 2 or None (unresolved)")
        for name in GATES:
            finding(getattr(self, name), name)
        if self.risk_adjusted_delta is not None and type(self.risk_adjusted_delta) is not int:
            raise ValueError("risk_adjusted_delta must be a signed integer or None")
        natural(self.revision, "revision")
        nullable_natural(self.audited_revision, "audited_revision")


def assess(review: Review) -> dict:
    known = sum(g for g in review.grades if g is not None)
    unknown = sum(g is None for g in review.grades)
    total = None if unknown else known
    band = None if total is None else (
        "reject" if total <= 8 else "renegotiate" if total <= 12 else "guardrails"
    )
    blockers = []
    if unknown:
        blockers.append("incomplete_grades")
    elif band != "guardrails":
        blockers.append("score_below_proceed_band")
    if 0 in review.grades:
        blockers.append("failed_dimension")
    if review.grades[0] != 2:
        blockers.append("baseline_not_strong")
    if review.grades[1] != 2:
        blockers.append("valuation_not_strong")
    blockers.extend(name for name in GATES if getattr(review, name) is not True)
    if review.risk_adjusted_delta is None or review.risk_adjusted_delta <= 0:
        blockers.append("advantage_not_positive_and_known")
    if review.audited_revision != review.revision:
        blockers.append("amendment_audit_not_current")
    if total is None:
        disposition = "withhold_incomplete"
    elif band == "reject":
        disposition = "reject_as_submitted_evaluate_public_path"
    elif blockers:
        disposition = "conditional_or_renegotiate"
    else:
        disposition = "eligible_for_guardrailed_review"
    return {
        "score": total, "score_interval": (known, known + 2 * unknown),
        "band": band, "disposition": disposition, "blockers": tuple(blockers),
    }


def comparison_delta(concession: int, public_value: int) -> int:
    """Same scope and signed risk-adjusted present-value units supplied."""
    if type(concession) is not int or type(public_value) is not int:
        raise ValueError("both NPVs must be signed integers")
    return concession - public_value


@dataclass(frozen=True)
class ValuationScenario:
    label: str
    concession_toll_growth_bps: int
    public_toll_growth_bps: int
    concession_discount_bps: int
    public_discount_bps: int
    concession_npv: int
    public_npv: int

    def __post_init__(self):
        if self.label not in ("low", "base", "high"):
            raise ValueError("scenario must be low, base or high")
        for name in ("concession_toll_growth_bps", "public_toll_growth_bps",
                     "concession_npv", "public_npv"):
            if type(getattr(self, name)) is not int:
                raise ValueError(f"{name} must be a signed integer")
        for name in ("concession_discount_bps", "public_discount_bps"):
            natural(getattr(self, name), name)


def scenario_matrix(rows: list[ValuationScenario], *, common_basis: bool | None) -> dict:
    """Check a matched supplied matrix, not the underlying NPV calculations.

    common_basis is an independently reviewed shared service, time, currency,
    scope and risk convention. Discount rates and toll-growth assumptions
    remain separate inputs. Scenario deltas do not supply a risk-weighted NPV.
    """
    finding(common_basis, "common basis")
    if len(rows) != 3 or {r.label for r in rows} != {"low", "base", "high"}:
        raise ValueError("one row each for low/base/high required")
    by_name = {r.label: r for r in rows}
    ordered = [by_name[label] for label in ("low", "base", "high")]
    for name in ("concession_toll_growth_bps", "public_toll_growth_bps"):
        growth = [getattr(r, name) for r in ordered]
        if growth != sorted(growth):
            raise ValueError("toll growth scenarios must be ordered")
    differences = ({r.label: comparison_delta(r.concession_npv, r.public_npv)
                    for r in ordered} if common_basis is True else None)
    return {"rows": tuple(ordered), "comparable_deltas": differences,
            "sign_reversal": (min(differences.values()) < 0 < max(differences.values())
                              if differences is not None else None)}


@dataclass(frozen=True)
class Payment:
    identity: str
    tick: int
    amount: int | None
    status: str   # received, committed, unresolved

    def __post_init__(self):
        if not isinstance(self.identity, str) or not self.identity.strip():
            raise ValueError("payment identity required")
        natural(self.tick, "payment tick")
        nullable_natural(self.amount, "payment amount")
        if self.status not in ("received", "committed", "unresolved"):
            raise ValueError("invalid payment status")
        if self.status == "received" and self.amount is None:
            raise ValueError("received payment requires known amount")


@dataclass(frozen=True)
class TollSpan:
    start: int
    end: int
    gross: int | None

    def __post_init__(self):
        natural(self.start, "span start")
        natural(self.end, "span end")
        if self.start >= self.end:
            raise ValueError("toll span must be nonempty")
        nullable_natural(self.gross, "gross toll receipts")


def audit_cash(start: int, end: int, payments: list[Payment], spans: list[TollSpan],
               *, cash_roster_checked: bool | None,
               toll_scope_checked: bool | None) -> dict:
    """Same currency, roadway, parties and [start,end) cutoff; supplied checks.

    Each consolidated operator toll span must partition the entire interval.
    Payments are canonical events, not invoice/receipt duplicate rows.
    Later obligations are reported separately. A gross toll sum is not profit,
    NPV, a taxpayer loss or a finding about the original transaction.
    """
    natural(start, "audit start")
    natural(end, "audit end")
    if start >= end:
        raise ValueError("audit interval must be nonempty")
    finding(cash_roster_checked, "cash roster")
    finding(toll_scope_checked, "toll scope")
    if len({p.identity for p in payments}) != len(payments):
        raise ValueError("duplicate payment identity")
    if any(p.tick >= end and p.status == "received" for p in payments):
        raise ValueError("future receipt is outside as-of cutoff")
    inside = [p for p in payments if start <= p.tick < end]
    received = sum(p.amount for p in inside if p.status == "received")
    committed = [p for p in payments if p.status == "committed" and p.tick >= start]
    open_rows = [p for p in inside if p.status == "unresolved" or p.status == "committed"]
    cash_total = received if cash_roster_checked is True and not open_rows else None
    cursor = start
    partition = True
    for span in sorted(spans, key=lambda s: s.start):
        if span.start < cursor or span.start < start or span.end > end:
            raise ValueError("overlapping or out-of-window toll span")
        if span.start != cursor:
            partition = False
        cursor = span.end
    partition = partition and cursor == end
    toll_total = (sum(s.gross for s in spans) if partition and toll_scope_checked is True
                  and all(s.gross is not None for s in spans) else None)
    return {
        "known_received_subtotal": received,
        "received_total": cash_total,
        "gross_toll_total": toll_total,
        "open_payment_ids": tuple(p.identity for p in open_rows),
        "outstanding_commitments": tuple((p.identity, p.tick, p.amount) for p in committed),
    }


def floor_factor(floors_bps: tuple[int, ...]) -> Fraction:
    """Exact nominal compound factor for stipulated minimum tariff changes."""
    for bps in floors_bps:
        natural(bps, "floor basis points")
    return prod((Fraction(10000 + bps, 10000) for bps in floors_bps), start=Fraction(1))


@dataclass(frozen=True)
class Project:
    identity: str
    completed: bool | None
    lease: int | None
    federal_formula: int | None
    other: int | None

    def __post_init__(self):
        if not isinstance(self.identity, str) or not self.identity.strip():
            raise ValueError("project identity required")
        finding(self.completed, "completion")
        for name in ("lease", "federal_formula", "other"):
            nullable_natural(getattr(self, name), name)


def funding_tag(project: Project) -> str:
    if project.completed is not True:
        return "completion_unverified" if project.completed is None else "not_completed"
    l, f, o = project.lease, project.federal_formula, project.other
    if None in (l, f, o) or l + f + o == 0:
        return "unresolved"
    if l > 0:
        return "cofunded" if f + o > 0 else "lease_only"
    return "federal_formula_only" if o == 0 else "other_nonlease"


def attribution(projects: list[Project]) -> dict:
    """Exactly one descriptive tag per canonical supplied project, not causality."""
    if len({p.identity for p in projects}) != len(projects):
        raise ValueError("duplicate project identity")
    return {p.identity: funding_tag(p) for p in projects}
