"""Replay synthetic post-approval variations on a trusted Commonwealth checkout."""
from hashlib import sha256
from pathlib import Path
import sys


def check(actual, expected):
    if actual != expected:
        raise ValueError((actual, expected))


def main(root):
    pins = {
        "procedure_v1/engine.py": "21a0bc9e9615fd50f1828aa479d65812ca38fac4f93a4bbd9aa9993dc1effa0b",
        "procedure_v1/experiment.py": "d55d9883302861f0fc82f159a245e4b0b1f1ea91b285d42cb15cffbbe68e9738",
        "study_v1/engine.py": "8a7f126c7304b0b6a07319f6d985a09c066e4cf6f620ed8954a405eefca9c675",
        "study_v1/fixtures.py": "f24120cff3309562b81b6ea5b03244ca3e99cc3b501b0a70a49fe717ecdab854",
    }
    for name, pin in pins.items():
        check(sha256((root / "commonwealth" / name).read_bytes()).hexdigest(), pin)
    sys.path.insert(0, str(root))
    from commonwealth.procedure_v1.engine import ProceduralEpisode, replay
    from commonwealth.procedure_v1.experiment import finish, motion, rule, send, service_and_responses
    from commonwealth.study_v1.contracts import VALID_MEAN, SLOT_YIELD
    from commonwealth.study_v1.engine import DEFAULT_BUDGET
    from commonwealth.study_v1.fixtures import case

    # Expected result is (completion slot, correctness), or no output.
    rows = [
        ("correction", 8, (7, False)),
        ("reveal", 8, (7, False)),
        ("confirm", 8, (7, True)),
        ("appeal", 8, (8, False)),
        ("stay", 8, None),
        ("amend", 8, None),
        ("late-stay", 9, (8, False)),
        ("early-stay", 9, None),
        ("unavailable", 9, (9, False)),
        ("replace", 12, (12, True)),
    ]
    for name, limit, expected in rows:
        contract = SLOT_YIELD if name == "confirm" else VALID_MEAN
        e = ProceduralEpisode(case("late-order", contract, declared=False, deadline=8),
                              budget={**DEFAULT_BUDGET, "attempts": limit},
                              appeal_reviewer_at=9 if name == "unavailable" else 0)
        check(e.view()["contract"], None)
        motion(e, "zero-fill")
        service_and_responses(e)
        order = rule(e)["ruling"]
        check(e.tick, 5)
        docket = e.dockets[1][0]
        scope = docket["grant"]["scope"]
        before = e.view()["procedure"]["dockets"]["1"]["digest"]

        def act(action, actor="worker", ok=True, **fields):
            result = send(e, action, actor, **fields)
            check(result["accepted"], ok)
            return result

        if name == "correction":
            act("correct-record", "clerk", event=1, correction="Check the divisor.",
                reason="A missing slot may not be a reading.")
            check(e.view()["contract"], None)
        else:
            check(act("request-evidence")["evidence"]["contract"], contract)
            check(e.view()["contract"], contract)
        check(before != e.view()["procedure"]["dockets"]["1"]["digest"], True)
        check(docket["grant"]["scope"], scope)
        check(docket["grant"]["consumed"], False)

        if name in ("amend", "replace"):
            check(motion(e, "quality-stream", revision=1)["revision"], 2)
            check(docket["grant"], None)
            if name == "replace":
                service_and_responses(e, revision=2)
                check(rule(e)["accepted"], True)
            act("execute", proposal=1, ok=name == "replace")
        elif name in ("reveal", "confirm", "correction"):
            act("execute", proposal=1)
        else:
            target = dict(proposal=1, revision=1)
            filing = act("appeal", "neighbor", **target, ruling=order,
                         grounds="The order requires valid readings.", relief="Remand.",
                         evidence=["event-6"])
            check(filing["automatic_stay"], False)
            if name in ("appeal", "late-stay"):
                act("execute", proposal=1)
            if name != "appeal":
                held = name in ("stay", "early-stay")
                response = act("stay", "reviewer", **target, appeal=filing["appeal"],
                               reason="Check the order before dispatch.", ok=held)
                if not held:
                    check(response["reason"], "appeal reviewer unavailable" if name == "unavailable"
                          else "prospective stay cannot recall dispatched work")
                check(docket["stayed"], held)
                if name in ("early-stay", "unavailable"):
                    act("execute", proposal=1, ok=not held)
            check(docket["appeals"][0]["status"], "pending")

        finish(e)
        check(replay(e.journal())["verified"], True)
        m = e.summary()
        check(m["attempts"], limit)
        check(m["primary_on_time"], name == "confirm")
        check([(o["completed"], o["answer"]["value"]) for o in m["outputs"]],
              [] if expected is None else [(expected[0], {
                  "numerator": 15 if name == "replace" else 10, "denominator": 1})])
        check(m["primary_correct"], expected is not None and expected[1])
        print(name, limit, m["outputs"], [x["kind"] for x in m["outstanding"]])


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
