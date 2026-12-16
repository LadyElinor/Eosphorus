"""Reproduce the pinned D1 summary and audit all scheduled peer deadlines."""
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import sys


def check(actual, expected):
    if actual != expected:
        raise ValueError((actual, expected))


def counts(m):
    now = m["environment_ticks"]
    result = Counter()
    for p in m["peers"]:
        done, due = p["completed"], p["deadline"]
        if done is not None:
            check(p["arrival"] <= done <= now, True)
            label = "timely" if done <= due else "missed"
        elif due <= now:
            label = "missed"
        else:
            label = "waiting" if p["arrival"] <= now else "future"
        check(p["missed"], label == "missed")
        result[label] += 1
    check(result["timely"], m["peer_on_time"])
    check(result["missed"], m["peer_historical_misses"])
    check(result["future"], len(m["peers"]) - m["peer_arrivals"])
    check(result.total(), len(m["peers"]))
    return result


def main(root):
    summary = (root / "examples/study-v1-summary.json").read_bytes()
    check(sha256(summary).hexdigest(),
          "6c5b71af565e7eda906cfa9cb9b6218659de3d597d6a23f8b9edecd095c172b3")
    sys.path.insert(0, str(root))
    from commonwealth.study_v1.engine import CLOCKS, Episode, replay
    from commonwealth.study_v1.experiment import compact_summary, matrix

    report, journals = matrix()
    check(len(journals), 432)
    check((json.dumps(compact_summary(report), indent=2, sort_keys=True) + "\n").encode(), summary)
    totals = defaultdict(Counter)
    rosters = defaultdict(set)
    for row in report["runs"]:
        check(row["replay"]["verified"], True)
        m = row["measures"]
        totals[row["clock"], row["arm"]].update(counts(m))
        roster = tuple((p["id"], p["arrival"], p["deadline"], p["work"]) for p in m["peers"])
        rosters[row["case"]].add(roster)
    check(len(rosters), 12)
    check(all(len(v) == 1 for v in rosters.values()), True)
    check(len(totals), 36)
    check(all(c.total() == 29 for c in totals.values()), True)
    print("432 replays, identical D1 summary, 29 peer jobs per arm and clock")

    commands = None
    for i, clock in enumerate(CLOCKS):
        tally = totals[clock, "evidence-selector"]
        check(tally, [Counter(timely=19, missed=10),
                      Counter(timely=9, missed=3, waiting=1, future=16)][i])
        print(clock, tally)
        j = journals[f"{clock}--mean-uncertain--evidence-selector"]
        actions = [r["command"] for r in j["events"]]
        if commands is None:
            commands = actions
        check(actions, commands)
        check(actions[5]["action"], "wait")
        check(j["terminal"]["measures"]["outputs"][0]["completed"], [4, 2][i])
        check(j["terminal"]["measures"]["peers"][1]["completed"], [3, None][i])

        # Vary just attempt six. Both grants have already been used.
        e = Episode(j["genesis"]["case"], clock)
        for n, action in enumerate(actions, 1):
            event = e.step(dict(action, action="observe") if n == 6 else action)
            if n == 6:
                check(event["response"], {"accepted": False, "reason": "observation budget exhausted"})
                check(event["cost"]["observation_inspections"], 0)
                check(event["cost"]["peer_inspections"], [0, 3][i])
                check(event["clock_tick"], [6, 3][i])
        check(replay(e.journal())["verified"], True)
        check(e.summary()["outputs"], j["terminal"]["measures"]["outputs"])
        check(e.summary()["peers"][1]["completed"], 3)
        check(counts(e.summary()), Counter(timely=2))
        print("Refused observation at attempt six, second peer completed at tick 3")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
