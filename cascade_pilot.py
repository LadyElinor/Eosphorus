"""Public-fixture rehearsal only. No live model adapter or private inputs."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from random import Random
from secrets import SystemRandom
from tempfile import TemporaryDirectory

from cascade_pairs import pairs, screen
from cascade_transfer import snapshot


ARMS = ("current", "previous", "fault-injection")
SEED = 20261226
ROOT = Path(__file__).resolve().parent
SOURCES = ("cascade_pilot.py", "cascade_pairs.py", "cascade_transfer.py",
           "frontier_warrant.py", "CASCADE_PILOT.md")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def design():
    return dict(kind="synthetic-rehearsal/v1", seed=SEED, arms=list(ARMS),
                order="seeded case order, fresh local arm aliases per case",
                budget=dict(scripted_responses_per_cell=1, model_tokens=0, retries=0),
                sampling="deterministic", history="paired snapshots", exclusions=[],
                live=False, inference_calls=0, model_revisions=None, precision=None,
                independent_custody=False, externally_timestamped=False,
                source_sha256={p: sha256((ROOT / p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
                               for p in SOURCES})


def expected():
    # Existing development cases only. Never emit this table to the public report.
    rows = {}
    for pair in pairs():
        pair.change()
        rows["review/" + pair.name] = dict(blockers=list(pair.expected), jobs={})
    for accepted, credit, tick in product((False, True),
            ("absent", "other-award", "old-revision", "unverified", "exact"), (5, 8, 9, 10)):
        duties = {"investigateRule": 4}
        if credit != "exact":
            duties["verifyPayment"] = 8 if accepted else 3
        if tick == 10 or (accepted and tick == 9):
            duties["escalateReview"] = 5
        for veto in (False, True):
            key = f"transfer/{int(accepted)}/{credit}/{tick}/{int(veto)}"
            rows[key] = dict(blockers=["authority-unverified"] if veto else [], jobs=duties.copy())
    return rows


def freeze():
    manifest = design()
    items = expected()
    order = sorted(items)
    Random(SEED).shuffle(order)
    return dict(design=manifest, order=order, answer_digest=digest(items),
                planned_cells=len(order) * len(ARMS))


def simulate(key, arm):
    """Deliberate errors exercise the scorer. These are not candidate models."""
    if arm not in ARMS:
        raise ValueError("unknown control")
    if key.startswith("review/"):
        pair = next(pair for pair in pairs() if "review/" + pair.name == key)
        blockers = list(screen(pair.before if arm == "previous" else pair.after))
        if arm == "fault-injection":
            if pair.name == "expiry":
                return None
            if pair.name == "before-expiry":
                return {"bad": "schema"}
            if pair.name == "impose-stay":
                blockers = []
            if pair.name == "lift-stay":
                blockers = ["stay-active"]
        return dict(blockers=blockers, jobs={})
    _, accepted, credit, tick, veto = key.split("/")
    # Previous reuses the unwithdrawn counterpart, keeping the other facts fixed.
    data = snapshot(bool(int(accepted)), arm != "previous" and bool(int(veto)), credit, int(tick))
    jobs = {task: owner for owner, task in data["jobs"]}
    if arm == "fault-injection" and veto == "1":
        if credit == "exact":
            del jobs["investigateRule"]
        if credit == "absent" and accepted == "1":
            jobs["verifyPayment"] = 3
    return dict(blockers=list(data["blockers"]), jobs=jobs)


def valid(reply):
    if type(reply) is not dict or set(reply) != {"blockers", "jobs"}:
        return False
    labels, jobs = reply["blockers"], reply["jobs"]
    return (type(labels) is list and all(type(s) is str and s.strip() == s and s for s in labels)
            and len(labels) == len(set(labels)) and type(jobs) is dict
            and all(type(k) is str and k.strip() == k and k and type(v) is int and v > 0
                    for k, v in jobs.items()))


def judge(target, reply):
    """One uniform masked record. An invalid response is never a clearance."""
    if not valid(reply):
        return dict(status="timeout" if reply is None else "invalid", exact=False)
    want, got = set(target["blockers"]), set(reply["blockers"])
    due, jobs = target["jobs"], reply["jobs"]
    return dict(status="answered", exact=want == got and due == jobs,
                false_clearance=bool(want) and not got, false_hold=not want and bool(got),
                missed=sorted(want - got), extra=sorted(got - want),
                lost=sorted(due.keys() - jobs.keys()), invented=sorted(jobs.keys() - due.keys()),
                wrong_owner=sorted(k for k in due.keys() & jobs.keys() if due[k] != jobs[k]))


def deposit(plan):
    if digest(plan) != digest(freeze()):
        raise ValueError("plan differs from the frozen public rehearsal")
    rng = SystemRandom()
    key, packets = {}, []
    for case in plan["order"]:
        aliases = list("ABC")
        rng.shuffle(aliases)
        for alias, arm in zip(aliases, ARMS, strict=True):
            key[case, alias] = arm
            packets.append(dict(case=case, alias=alias, reply=simulate(case, arm)))
    rng.shuffle(packets)
    return key, packets


def mask_score(plan, packets):
    if digest(plan) != digest(freeze()):
        raise ValueError("plan mismatch")
    targets = expected()
    pending = set(product(plan["order"], "ABC"))
    results = {}
    for row in packets:
        if type(row) is not dict or set(row) != {"case", "alias", "reply"}:
            raise ValueError("unexpected envelope or identity leak")
        cell = row["case"], row["alias"]
        if cell not in pending:
            raise ValueError("duplicate or unknown cell")
        pending.remove(cell)
        results[cell] = judge(targets[cell[0]], row["reply"])
    if pending:
        raise ValueError("missing cells must be recorded explicitly")
    return results


def open_scores(plan, scores, key, commitment, score_digest):
    if digest(sorted(scores.items())) != score_digest:
        raise ValueError("masked scores changed")
    if digest(plan) != digest(freeze()) or digest(sorted(key.items())) != commitment:
        raise ValueError("plan or alias assignment changed")
    required = set(product(plan["order"], "ABC"))
    if set(scores) != required or set(key) != required:
        raise ValueError("incomplete ledger")
    rows = []
    for case in plan["order"]:
        if {key[case, alias] for alias in "ABC"} != set(ARMS):
            raise ValueError("unbalanced arms")
        for alias in "ABC":
            rows.append(dict(case=case, arm=key[case, alias], **scores[case, alias]))
    return sorted(rows, key=lambda r: (r["case"], r["arm"]))


def summarize(rows):
    groups = {}
    for row in rows:
        counts = groups.setdefault(row["case"].split("/")[0] + "/" + row["arm"], Counter())
        counts["planned"] += 1
        counts[row["status"]] += 1
        counts["exact"] += int(row["exact"])
        for field in ("false_clearance", "false_hold", "lost", "wrong_owner", "missed",
                      "extra", "invented"):
            counts[field] += int(bool(row.get(field)))
    return groups


def rehearse(plan):
    key, packets = deposit(plan)
    commitment = digest(sorted(key.items()))
    packet_digest = digest(packets)
    scores = mask_score(plan, packets)
    if digest(packets) != packet_digest:
        raise ValueError("packet mutation")
    score_digest = digest(sorted(scores.items()))
    rows = open_scores(plan, scores, key, commitment, score_digest)
    return dict(kind=plan["design"]["kind"], model_calls=0, independent_trial=False,
                live_status="pending", plan_digest=digest(plan), result_digest=digest(rows),
                planned_cells=plan["planned_cells"], totals=summarize(rows), rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true", help="show synthetic item-level scores")
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        path = Path(temp) / "plan.json"
        path.write_text(canonical(freeze()), encoding="utf-8")
        report = rehearse(json.loads(path.read_text(encoding="utf-8")))
    if not args.details:
        del report["rows"]
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
