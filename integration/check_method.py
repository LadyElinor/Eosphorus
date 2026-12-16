"""Replay P1.1 and interpose a specific objection on a trusted pinned checkout."""
from hashlib import sha256
from pathlib import Path
import sys
import tempfile


def check(actual, expected):
    if actual != expected:
        raise ValueError((actual, expected))


def main(root):
    report = (root / "examples/procedure-v1-results.json").read_bytes()
    check(sha256(report).hexdigest(),
          "4aa968b36fca431767caac8d680de5505deff2e7fbb667cad61875d7bbead014")
    sys.path.insert(0, str(root))
    from commonwealth.procedure_v1.engine import ProceduralEpisode, replay
    from commonwealth.procedure_v1.experiment import evaluate, finish, motion, send
    from commonwealth.study_v1.fixtures import case
    from commonwealth.study_v1.contracts import SLOT_YIELD, VALID_MEAN, reference
    from commonwealth.study_v1.methods import aggregate

    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "run"
        check(len(evaluate(out)["runs"]), 8)
        check((out / "results.json").read_bytes(), report)
    print("All eight published traces reproduced exactly.")

    for middle, agree in [(None, False), (15, True), (9, False)]:
        args = ([10, middle, 20], [True, False, True])
        mean, slots = (reference(*args, c) for c in (VALID_MEAN, SLOT_YIELD))
        check(mean == slots, agree)
        check(aggregate(*args, "quality-stream")["answer"], mean)
        check(aggregate(*args, "zero-fill")["answer"], slots)

    for choice in ("approve", "deny", "amend"):
        e = ProceduralEpisode(case("procedural-urgent", deadline=3))
        motion(e, "zero-fill")
        objection = "Only 10 and 20 are valid. Divide 30 by two, not three."
        ident = send(e, "object", "neighbor", proposal=1, revision=1,
                     grounds=objection, evidence=["initial"])["objection"]
        revision = 1
        if choice == "amend":
            motion(e, "quality-stream", revision=1)
            revision = 2
        target = dict(proposal=1, revision=revision)
        send(e, "serve", "clerk", **target)
        send(e, "respond", "worker", **target, position="support", account="Proceed.")
        send(e, "respond", "neighbor", **target,
             position="oppose" if revision == 1 else "support", account=objection)
        ruling = send(e, "rule", "keeper", **target,
                      decision="deny" if choice == "deny" else "approve",
                      findings="The two readings are present.",
                      reason="The packet is complete." if choice == "approve" else objection,
                      packet=e.view()["procedure"]["dockets"]["1"]["digest"],
                      rules=["P1-NOTICE", "P1-RECORD"],
                      addresses=[ident] if revision == 1 else [])
        check(ruling["accepted"], True)
        if choice != "deny":
            send(e, "execute", proposal=1)
        finish(e)
        check(replay(e.journal())["verified"], True)
        m = e.summary()
        check((m["attempts"], m["refusals"], m["primary_on_time"]), (8, 0, False))
        check(m["primary_correct"], choice == "amend")
        check(e.dockets[1][0]["objections"][0]["id"], ident)
        result = [(o["completed"], o["answer"]["value"]) for o in m["outputs"]]
        expected = {"approve": [(7, 10)], "deny": [], "amend": [(8, 15)]}
        check(result, [(t, {"numerator": n, "denominator": 1}) for t, n in expected[choice]])
        print(choice, result, "historical misses", m["primary_historical_misses"])
        check(m["primary_historical_misses"], 1)


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
