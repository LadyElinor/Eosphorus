"""GR-001. Run against the pinned GeometricReasoner checkout. See notes/GR-001.md."""
import argparse
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def controls():
    from discovery.transfer.naming import grouping, naming

    names = {p: ["name:" + n + " stone"] for p, n in zip("ABC", ("ada", "bea", "cy"))}
    people = dict(zip("abcdef", "AABBCC"))
    gold = {d: [{"span": [0, 5], "person": p}] for d, p in people.items()}
    mentions = {d + ":0:5": {"surface": "stone", "source": d} for d in people}
    histogram = Counter()
    for order in permutations(names):
        label = dict(zip(names, order))
        choices = {d + ":0:5": {"key": names[label[p]][0], "basis": "context"}
                   for d, p in people.items()}
        scores = grouping(gold, {"mentions": mentions, "decisions": choices})["scores"]
        result = naming(gold, choices, names)
        fixed = sum(p == label[p] for p in names)
        require(scores["macro_f1"] == scores["pair_f1"] == 1, order)
        require(result["totals"]["correct"] == 2 * fixed and
                result["totals"]["wrong"] == 6 - 2 * fixed, order)
        histogram[fixed] += 1
    require(histogram == {0: 2, 1: 3, 3: 1}, histogram)
    print("Correct groups by name out of three, frequency", dict(sorted(histogram.items())))

    # The fourth person appears once. Keep them in the naming denominator.
    gold["g"] = [{"span": [0, 5], "person": "D"}]
    names["D"] = ["name:dee stone"]
    choices = {d + ":0:5": {"key": names[p][0]} for d, p in people.items()}
    choices["e:0:5"] = choices["f:0:5"] = {"key": "spelling:stone"}
    result = naming(gold, choices, names)
    require(result["macro"] == dict(correct=.5, wrong=0, unresolved=.25, missed=.25), result)
    print("Equal person weights", result["macro"])
    try:
        naming(gold, choices, {**names, "D": names["A"]})
    except ValueError as exc:
        require(str(exc) == "ambiguous reference name", exc)
    else:
        raise ValueError("shared reference name accepted")


def recount(report):
    rows = list(report["people"].values())
    for arm in ("previous", "detection", "context", "combined"):
        expected = report["scores"][arm]
        scores = []
        ends = 0
        for row in rows:
            r = row[arm]
            ends += r["wrong"]
            if r["gold"]:
                scores.append(Fraction(2*r["correct"], r["gold"]+r["correct"]+r["wrong"]))
        require(ends == 2 * expected["wrong"] and len(scores) == expected["eligible"]
                and round(float(sum(scores)/len(scores)), 8) == expected["macro_f1"], arm)
    print(report["case"], len(rows), len(scores), expected["macro_f1"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--xml", type=Path, help="also replay four pinned volumes")
    args = parser.parse_args()
    root = args.checkout.resolve()
    sys.path.insert(0, str(root))
    controls()
    folder = root / "reports/identity"
    for case in ("china", "economy", "energy", "panama"):
        report = json.loads((folder / (case + ".json")).read_text())
        recount(report)
        if args.xml:
            from discovery.induce import parse_text
            from discovery.transfer import guarded_eval, identity_eval, label_audit
            path = args.xml / (case + ".xml")
            require(identity_eval.run(case, path) == report, case)
            if case in ("china", "economy"):
                print(guarded_eval.run(case, path))
            audit = json.loads((folder / "label-audit.json").read_text())
            require(label_audit.audit(case, path) == audit[case], case)
            parse_text.cache_clear()


if __name__ == "__main__":
    main()
