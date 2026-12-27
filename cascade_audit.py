"""Retrospective audit of one frozen public synthetic rehearsal only."""
from collections import defaultdict
from itertools import combinations, product
import json

import cascade_pilot as pilot


PLAN = "40af0676a7b7bf3e6c9ac5a06ab4636507f9f93a75c3acec893090e40538201d"
RESULT = "b613c52f9b86ccfa33ca4962450ca5a3784234e0ad8e9d87aa2e7fe4c4fe48f2"
ARMS = ("current", "previous", "fault-injection")


def recount(case, arm, target):
    """Recompute the discrepancy from a fresh deterministic reply without judge()."""
    reply = pilot.simulate(case, arm)
    row = dict(case=case, arm=arm)
    if reply is None:
        return dict(row, status="timeout", exact=False)
    if set(reply) != {"jobs", "blockers"}:
        return dict(row, status="invalid", exact=False)
    expected, observed = target["jobs"], reply["jobs"]
    need, got = target["blockers"], reply["blockers"]
    return dict(row, status="answered",
                exact=sorted(need) == sorted(got) and expected == observed,
                false_clearance=len(need) > 0 and len(got) == 0,
                false_hold=len(need) == 0 and len(got) > 0,
                missed=sorted(x for x in need if x not in got),
                extra=sorted(x for x in got if x not in need),
                lost=sorted(x for x in expected if x not in observed),
                invented=sorted(x for x in observed if x not in expected),
                wrong_owner=sorted(x for x in expected if x in observed
                                   and expected[x] != observed[x]))


def paired(cases, index, a, b):
    """Ties contribute zero. Drop both members of a transfer pair together."""
    groups = defaultdict(list)
    for case in cases:
        unit = case.rsplit("/", 1)[0] if case.startswith("transfer/") else case
        groups[unit].append(int(index[case, a]["exact"]) - int(index[case, b]["exact"]))
    size = 2 if cases[0].startswith("transfer/") else 1
    if any(len(values) != size for values in groups.values()):
        raise ValueError("incomplete paired unit")
    values = [v for group in groups.values() for v in group]
    net, n = sum(values), len(values)
    sensitivity = [(net - sum(group)) / (n - size) for group in groups.values()]
    return dict(first=a, second=b, items=n, units=len(groups), wins=values.count(1),
                ties=values.count(0), losses=values.count(-1), net=net,
                difference_pp=round(100 * net / n, 3),
                omit_one_unit_pp=[round(100 * f(sensitivity), 3) for f in (min, max)])


def audit(report):
    plan = pilot.freeze()
    if pilot.digest(plan) != PLAN or report["plan_digest"] != PLAN:
        raise ValueError("plan drift")
    rows = report["rows"]
    if report["result_digest"] != RESULT or pilot.digest(rows) != RESULT:
        raise ValueError("decoded results differ from the registered regression digest")
    metadata = dict(kind="synthetic-rehearsal/v1", model_calls=0,
                    independent_trial=False, live_status="pending", planned_cells=276)
    if pilot.canonical({k: report[k] for k in metadata}) != pilot.canonical(metadata):
        raise ValueError("inconsistent evidence label or denominator")
    targets = pilot.expected()
    index = {(r["case"], r["arm"]): r for r in rows}
    if len(index) != len(rows) or set(index) != set(product(targets, ARMS)):
        raise ValueError("incomplete or duplicate cells")
    for (case, arm), row in index.items():
        if row != recount(case, arm, targets[case]):
            raise ValueError(f"discrepancy at {case} for {arm}")
    if pilot.canonical(report["totals"]) != pilot.canonical(pilot.summarize(rows)):
        raise ValueError("inconsistent totals")
    families = {}
    for family in ("review", "transfer"):
        cases = sorted(k for k in targets if k.startswith(family + "/"))
        totals = {}
        for arm in ARMS:
            all_rows = [index[case, arm] for case in cases]
            answered = [r for r in all_rows if r["status"] == "answered"]
            blocked = sum(bool(targets[r["case"]]["blockers"]) for r in answered)
            counts = {k: sum(bool(r[k]) for r in answered) for k in (
                "exact", "false_clearance", "false_hold", "missed", "extra",
                "lost", "invented", "wrong_owner")}
            totals[arm] = dict(counts, planned=len(cases), answered=len(answered),
                               answered_blocked=blocked, answered_clear=len(answered)-blocked,
                               timeout=sum(r["status"] == "timeout" for r in all_rows),
                               invalid=sum(r["status"] == "invalid" for r in all_rows))
        families[family] = dict(totals=totals, paired=[
            paired(cases, index, a, b) for a, b in combinations(ARMS, 2)])
    failures = [r for r in rows if not r["exact"]]
    return dict(metadata, families=families, failures=failures, unmeasured=[
        "population uncertainty", "model latency", "inference price", "reviewer agreement"])


if __name__ == "__main__":
    print(json.dumps(audit(pilot.rehearse(pilot.freeze())), indent=2, sort_keys=True))
