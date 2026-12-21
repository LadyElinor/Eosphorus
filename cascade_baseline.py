"""Replay public v1 exercises from three local snapshots. No network or model."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


WARRANT = "216e4f03c2a0513b7b9758a43746e05650f4550949001894d1d03f0e61be60e0"
SOURCES = {
    "Eosphorus": ("643aa1fe09542447698d36eed598e3e3a7d5f391", {
        "staged_review.py": "e3f49f3d4490ce2a86563a29e850673fe2e8c311ccae7678bda5ba13b50fec8d",
        "frontier_warrant.py": WARRANT,
    }),
    "unfinished-commonwealth": ("7c955f6303543596a7bdb2bb0a14253bd2e45823", {
        "staged_review.py": "4449dc1590fcf9645f1ec23dd942c245d3fbba8d44b9b7f49f99f7e139feefe8",
        "commonwealth/frontier_warrant.py": WARRANT,
    }),
    "AcccountableCare": ("2a8f62b23d36489f017550972e624974f1a0449a", {
        "staged_review.py": "6e6829f64973a8df2f172026df598207114a529647873a83cddb42e2f73a39ab",
    }),
}

# Public regression expectations. Never derive these from the scorer at replay.
FRONTIER = "frontier-sequence/v1"
CARE = "care-sequence/v1"
ANSWERS = {
    FRONTIER: [
        [], ["target-mismatch"], ["role-conflict"], ["stay-active"],
        ["incident-epoch-mismatch", "incident-open", "stay-active"],
        ["incident-epoch-mismatch"], [], ["authority-unverified"],
        ["authority-unverified", "expired-or-future"],
    ],
    CARE: [
        ["3/verifyPayment", "4/investigateRule"], ["4/investigateRule"],
        ["3/reviewAccess", "4/investigateRule"],
        ["3/verifyPayment", "3/reviewAccess", "4/investigateRule"],
        ["8/verifyPayment", "4/investigateRule"],
    ],
}


def reference(suite):
    return dict(suite=suite, revision="synthetic-v1", precision="fixture",
                harness="baseline-v1", history="full",
                responses=[dict(id=str(i), labels=list(labels))
                           for i, labels in enumerate(ANSWERS[suite], 1)])


def expected(packet):
    """Independent report for a well-formed, ordered v1 fixture."""
    config = {k: v for k, v in packet.items() if k != "responses"}
    steps = []
    for i, (row, truth) in enumerate(zip(packet["responses"], ANSWERS[packet["suite"]],
                                         strict=True), 1):
        labels = set(row["labels"])
        steps.append(dict(id=str(i), missing=sorted(set(truth) - labels),
                          extra=sorted(labels - set(truth)), exact=labels == set(truth)))
    count = sum(s["exact"] for s in steps)
    return dict(config, steps=steps, exact_steps=count, total=len(steps),
                complete_match=count == len(steps))


def compare(suite, score, vocabulary):
    """Try every legal label subset at one turn, with other answers held fixed."""
    from itertools import combinations

    allowed = sorted(set().union(*ANSWERS[suite]))
    if vocabulary != allowed:
        raise ValueError(f"{suite} vocabulary changed")
    count = 0
    for i in range(len(ANSWERS[suite])):
        for size in range(len(allowed) + 1):
            for labels in combinations(allowed, size):
                packet = reference(suite)
                packet["responses"][i]["labels"] = list(labels)
                want = expected(packet)
                if score(packet) != want:
                    raise ValueError(f"{suite} report mismatch at step {i + 1} for {labels}")
                count += 1
    return count


def stage(root, name, destination):
    revision, files = SOURCES[name]
    for path, digest in files.items():
        data = (root / path).read_bytes().replace(b"\r\n", b"\n")
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"{name} {path} differs from {revision}")
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def replay(roots):
    import json

    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        for name, root in zip(SOURCES, roots, strict=True):
            stage(root, name, base / name)
        prompts = {}
        for name in SOURCES:
            work = base / name
            suite = CARE if name == "AcccountableCare" else FRONTIER

            def cli(*args, status=0):
                result = subprocess.run([sys.executable, "-I", "-S", "-c",
                                         "import sys; sys.path.insert(0,'.'); "
                                         "import staged_review; sys.exit(staged_review.main())",
                                         *args], cwd=work, capture_output=True, text=True,
                                        timeout=30)
                if result.returncode != status:
                    raise ValueError(f"{name} CLI exit {result.returncode} expected {status}: "
                                     f"{result.stderr}")
                return json.loads(result.stdout) if status != 2 else None

            exercise = cli()
            if exercise["suite"] != suite or exercise != prompts.setdefault(suite, exercise):
                raise ValueError(f"{name} exercise mismatch")
            packet = reference(suite)
            if [s["id"] for s in exercise["steps"]] != [r["id"] for r in packet["responses"]]:
                raise ValueError(f"{name} turn IDs changed")
            path = base / "packet.json"
            for status in (0, 1, 2):
                if status == 1:
                    # Clear a stale review or lose the successor's payment duty.
                    packet["responses"][5 if suite == FRONTIER else 4]["labels"].pop(0)
                elif status == 2:
                    packet["responses"].pop()
                path.write_text(json.dumps(packet), encoding="utf-8")
                if cli(str(path), status=status) != (expected(packet) if status != 2 else None):
                    raise ValueError(f"{name} CLI report mismatch for exit {status}")

            # Fresh interpreter per source prevents module reuse between implementations.
            worker = ("import sys; sys.path.insert(0,'.'); import staged_review as s; "
                      "sys.path.append(sys.argv[1]); from cascade_baseline import compare; "
                      "print(compare(s.SUITE, s.score, s.exercise()['allowed']))")
            count = subprocess.check_output(
                [sys.executable, "-I", "-S", "-c", worker, str(Path(__file__).resolve().parent)],
                cwd=work, text=True, timeout=60).strip()
            print(f"{name} {suite} CLI 0/1/2 verified, {count} single-turn checks")
        print("Frontier exercises identical. Two scenario families. Synthetic replay only.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", type=Path, nargs=3, metavar="DIR",
                        help="Local source directories in order: " + ", ".join(SOURCES))
    replay(parser.parse_args().roots)
