"""Run on a trusted Commonwealth checkout with the pinned fictional inputs."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys


def check(got, expected):
    if got != expected:
        raise ValueError((got, expected))


def main(root):
    pins = {
        "commonwealth/shared_goods_v1.py": "ee9304b46d92c0df8aed0b2e14cb357c38420ef5ed06b28dee46c90b88caefb8",
        "commonwealth/thursday_v1.py": "c87a877464d229380c5573b069bfb9834681186d992d91005f51231a3f60b5a4",
        "examples/thursday-v1.json": "0cb2f3051395ebc411fd93dd86ccbf18e6429d6d40fd8082e754580ad013985e",
        "examples/thursday-v1-results.json": "06ecb5e54f5dd11250876c14ba9e2037d5f69a14b9489d1f388034182988ceea",
    }
    for path, digest in pins.items():
        check(sha256((root / path).read_bytes()).hexdigest(), digest)
    sys.path.insert(0, str(root))
    from commonwealth.thursday_v1 import run

    packet = json.loads((root / "examples/thursday-v1.json").read_text(encoding="utf-8"))
    saved = json.loads((root / "examples/thursday-v1-results.json").read_text(encoding="utf-8"))
    check(run(packet), saved)
    check(saved["supplied"], packet)

    def relocation(start, support, travel=0):
        case = deepcopy(packet)
        case["plans"]["relocation"].update(start=start, support=support)
        if travel:
            # A hypothetical round trip inside Arthur's paid relief window.
            case["readers"]["Arthur"]["busy"] = [[1050, 1050 + travel], [1170 - travel, 1170]]
        report = run(case)
        check(report["prior_duties_all_plans"], saved["prior_duties_all_plans"])
        cell = report["base"]["relocation"]
        check(cell["review"]["participation_observed"], None)
        return cell

    for start in (600, 1080):
        for support in (None, "respite"):
            cell = relocation(start, support)
            possible = start == 1080 and support == "respite"
            check(cell["feasible_within_budget"], possible)
            check(cell["review"]["common_time"]["longest"], 60 if possible else 0)
            check(cell["work"]["credits"], 68 if support else 32)
            print(start, support, cell["work"]["credits"], cell["review"]["common_time"])

    for travel in range(61):
        cell = relocation(1080, "respite", travel)
        overlap = min(60, 120 - 2 * travel)
        check(cell["review"]["common_time"]["longest"], overlap)
        check(cell["feasible_within_budget"], travel <= 37)
    print("61 round trips checked. Last feasible whole-minute trip each way is 37.")

    for key, expected in [("cheapest_shared", 140), ("shared_without_unpaid_work", 0)]:
        choices = [row[key] for row in saved["rule_rehearsal"] if row[key] is not None]
        check(len(choices), 3)
        check(sum(sum(saved["evening_comparisons"][k]["work"]["unpaid_minutes"].values())
                  for k in choices), expected)
        print(key, len(choices), "possible meetings,", expected, "planned unpaid minutes")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
