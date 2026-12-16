"""Audit complete N1 and C1c reports from a trusted pinned Commonwealth checkout."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys
import tempfile


def check(actual, expected):
    if actual != expected:
        raise ValueError((actual, expected))


def compare(output, published, pin):
    data = published.read_bytes()
    check(sha256(data).hexdigest(), pin)
    check(output.read_bytes() == data, True)


def paired(rows, field):
    return Counter((pair["coin"][field], pair["ask-peer"][field])
                   for (due, reliability, *_), pair in rows.items()
                   if due == reliability == 3)


def audit_neighbors(directory):
    rows = defaultdict(dict)
    for line in (directory / "episodes.jsonl").read_text().splitlines():
        r = json.loads(line)
        key = tuple(r[k] for k in ("primary_due", "reliable_variants", "urgent", "variant", "coin"))
        check(r["policy"] in rows[key], False)
        rows[key][r["policy"]] = r
        end = r["primary_completed"]
        free = {2, 3, 4} - {end - 1, end}
        check(r["peer_completed"], min(free))
        for role, due in [("primary", key[0]), ("peer", 2 if key[2] else 4)]:
            late = max(0, r[role + "_completed"] - due)
            check((r[role + "_late_slots"], r[role + "_misses"]), (late, int(late > 0)))
    check(set(rows), set(product((2, 3, 4), (2, 3, 4), (False, True), range(4), (False, True))))
    for pair in rows.values():
        check(len(pair), 7)
        for k, v in pair["select-peer"].items():
            if k not in ("policy", "first_action"):
                check(v, pair["select-instrument"][k])
    check(paired(rows, "peer_late_slots"), Counter({(0, 0): 11, (1, 0): 3, (1, 2): 1, (0, 2): 1}))
    check(paired(rows, "primary_late_slots"), Counter({k: 4 for k in product(range(2), repeat=2)}))
    for role in ("peer", "primary"):
        for measure in ("late_slots", "completed"):
            field = role + "_" + measure
            print(field, sorted(paired(rows, field).items()))


def audit_workshop(report):
    check(len(report["workshop"]["runs"]), 15)
    totals = defaultdict(Counter)
    for r in report["workshop"]["runs"]:
        for a in r["charged"]:
            jobs = a["peer_jobs"]
            check([(j["release"], j["due"]) for j in jobs], [(1, 4), (5, 8), (9, 12), (13, 16)])
            check(a["outstanding_peer_inspections"], 0)
            lateness = [max(0, j["completed"] - j["due"]) for j in jobs]
            counts = totals[r["arm"], a["schedule"]]
            counts.update(misses=sum(t > 0 for t in lateness), late=sum(lateness),
                          timely=a["primary_correct_by_target"])
    for arm, expected in [("single", (3, 3, 7)), ("coached", (3, 12, 7)),
                          ("coached+casebook", (6, 18, 4))]:
        row = totals[arm, "shared-lane"]
        check((row["misses"], row["late"], row["timely"]), expected)
        print(arm, dict(row))
    check(sum(c["misses"] for (_, schedule), c in totals.items() if schedule == "independent-worker"), 0)
    external = report["external_study"]["cases"]
    check(len(external), 12)
    check(all(r["identical_journal"] and not r["different_measures"] for r in external), True)


def main(root):
    sys.path.insert(0, str(root))
    from commonwealth.measurement_v1 import neighbor
    from commonwealth.measurement_v1.__main__ import main as cli
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        n1, charged = base / "neighbor", base / "charged"
        neighbor.run(n1)
        compare(n1 / "results.json", root / "examples/neighbor-timing-results.json",
                "ca1b1d161906563202e197ae540d471b35827a9df14fb137c8e08b2ff9767f47")
        audit_neighbors(n1)
        argv = sys.argv
        try:
            sys.argv = ["measurement_v1", "run", str(charged), "--fixture-agent",
                        str(root / "examples/agent_profile_v1/python_agent.py")]
            check(cli(), 0)
        finally:
            sys.argv = argv
        compare(charged / "results.json", root / "examples/charged-workshop-results.json",
                "f4abb40a9ae0862ed78d4ca81c777a99f2e77bd1c619e9effbc7e179afdb510b")
        audit_workshop(json.loads((charged / "results.json").read_bytes()))


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
