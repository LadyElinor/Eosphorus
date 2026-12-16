"""Compare a trusted local Commonwealth checkout with a minute-by-minute oracle."""
from copy import deepcopy
from hashlib import sha256
from itertools import product, groupby
import json
from pathlib import Path
import sys


def check(value, expected):
    if value != expected:
        raise ValueError((value, expected))


def oracle(minutes, spans):
    free = [not any(a <= t < b for a, b in spans) for t in range(minutes)]
    lengths = [len(list(run)) for available, run in groupby(free) if available]
    return dict(nominal=minutes, usable=sum(free), longest=max(lengths, default=0))


def main(root):
    module = root / "commonwealth/outcomes_v1.py"
    packet = root / "examples/outcomes-v1.json"
    check(sha256(module.read_bytes()).hexdigest(),
          "1cf4b3fcedbef7d70e57292483978e18de44576ab5b819dabbebac8c0af705dc")
    check(sha256(packet.read_bytes()).hexdigest(),
          "24b2d403709e0d72cf8b39cc04d824b558a6258694810b442dc1dbfc07f7eea6")
    sys.path.insert(0, str(root))
    from commonwealth import outcomes_v1 as api
    check(Path(api.__file__).resolve(), module.resolve())

    count = 0
    for minutes in range(1, 9):
        spans = [[a, b] for a in range(minutes) for b in range(a + 1, minutes + 1)]
        for size in range(3):
            for blocked in product(spans, repeat=size):
                check(api.temporal_autonomy(dict(minutes=minutes, unavailable=list(blocked))),
                      oracle(minutes, blocked))
                count += 1
    print("Minute comparisons passed", count)
    original = json.loads(packet.read_text(encoding="utf-8"))
    base = api.lived_outcome_review(original)
    check(base["delivery_timing"], "late")
    check(base["labor"]["change_by_party"], dict(carer=1200, desk=-600, other=None))
    check(base["correction"], dict(rota="steps-reported", attendance="reconsider",
                                   eligibility="verify-receipt"))
    check(base["duties_without_discharge_evidence"], ["replacement-visit"])
    check(original["duties"][0]["owner"], "duty-office")
    check(original["duties"][0]["due"], 650)
    for blocked, total, longest in [
        ([[0, 240]], 0, 0), (None, None, None), ([], 240, 240),
        ([[60, 120], [180, 210]], 150, 60), ([[0, 90]], 150, 150),
        ([[150, 240]], 150, 150),
    ]:
        case = deepcopy(original)
        carer = case["people"][1]
        carer["window"]["unavailable"] = blocked
        before = api.lived_outcome_review(case)
        check(before["time"]["carer"], dict(nominal=240, usable=total, longest=longest))
        carer["interpretation"] = "Satisfied."
        after = api.lived_outcome_review(case)
        check(after["supplied"]["people"][1]["account"], original["people"][1]["account"])
        check(before["packet_digest"] != after["packet_digest"], True)
        for key in before.keys() - {"supplied", "packet_digest"}:
            check(after[key], before[key])
        print("Usable and longest", total, longest)
    for before, after, net in [(700, 0, -100), (0, 0, 600)]:
        case = deepcopy(original)
        case["people"][2].update(before=before, after=after)
        labor = api.lived_outcome_review(case)["labor"]
        check(labor["added_minutes_known"] - labor["saved_minutes_known"], net)
    print("Synthetic labor completions and interpretation checks passed")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
