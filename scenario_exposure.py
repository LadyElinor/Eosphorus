"""Conditional arithmetic for additive, nonnegative exposures in supplied joint scenarios.

This is not a valuation, a probability model, or authority to commit funds.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Scenario:
    name: str
    amounts: dict[str, int]


def _label(value):
    return type(value) is str and bool(value) and value.strip() == value


def compare(components, scenarios):
    """Return separate peaks, joint peak, and witnesses within a supplied table.

    Components must be a nonempty, unique tuple of compatible additive
    measures, with one amount per component in each named scenario.
    Comparability, completeness and feasibility are external premises.
    """
    if (type(components) is not tuple or not components
            or not all(_label(x) for x in components)
            or len(set(components)) != len(components)):
        raise ValueError("declare unique components")
    rows = tuple(scenarios)
    if not rows:
        raise ValueError("no supplied scenarios")
    names = set()
    for row in rows:
        if (type(row) is not Scenario or not _label(row.name)
                or row.name in names or type(row.amounts) is not dict
                or set(row.amounts) != set(components)
                or any(type(x) is not int or x < 0 for x in row.amounts.values())):
            raise ValueError("invalid, duplicate, or incomplete scenario")
        names.add(row.name)
    peaks = {c: max(r.amounts[c] for r in rows) for c in components}
    totals = {r.name: sum(r.amounts[c] for c in components) for r in rows}
    separate = sum(peaks.values())
    joint = max(totals.values())
    return {
        "component_peaks": peaks,
        "sum_of_component_peaks": separate,
        "maximum_supplied_joint_total": joint,
        "gap": separate - joint,
        "maximizing_scenarios": sorted(k for k, v in totals.items() if v == joint),
        "simultaneous_peak_scenarios": sorted(
            r.name for r in rows if all(r.amounts[c] == peaks[c] for c in components)),
        "scenario_totals": totals,
        "scope": "supplied scenarios only",
    }
