#!/usr/bin/env python3
"""Recount the pinned GeometricReasoner evaluation receipts without importing it."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path


PIN = "67c5a7c32acedb708e578b62ca008ab54d75cb86"
BLOBS = {
    "bench/regression.jsonl": "965e02ec5c8bcfa2813b9d4dc89d4bb8beb0d90b",
    "cases/pentagon/PROTOCOL.md": "fa824f5732d7bdd2667ecb75f79fdd4d15237023",
    "discovery/nixon/REFERENCE.md": "4c3017780922e8d62772e8cddd62d6c6c08a8701",
    "discovery/review/judge1.json": "a79dad248b81dfaa44beb44666a22006a024da4dd",
    "discovery/review/judge2.json": "de7e494adcbff1f24ea8e369fbbd67739dd0cee3",
    "discovery/review/pairs.json": "f399c1bd5261ff0792af70ade1cf198fc11802bcc",
    "discovery/similarity/PROTOCOL.md": "50ba7096560486b3064298051fdb6dc966b18c81",
    "discovery/similarity/controls.json": "83357e496118933b9ed529d2f0e341e6e8a8515d",
}


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def load_checked(root: Path, name: str) -> bytes:
    data = (root / name).read_bytes()
    if blob_sha(data) != BLOBS[name]:
        raise ValueError(f"{name} differs from the pinned Git object")
    return data


def summarize(root: Path) -> dict:
    raw = {name: load_checked(root, name) for name in BLOBS}
    rows = [json.loads(line) for line in raw["bench/regression.jsonl"].splitlines()]
    regression = {}
    wrong_answers = 0
    for condition in sorted({row["condition"] for row in rows}):
        selected = [row for row in rows if row["condition"] == condition]
        exact = sum(row["expected"] == row["phase4b"] for row in selected)
        wrong = sum(a != b for row in selected for a, b in
                    zip(row["expected"], row["phase4b"], strict=True))
        regression[condition] = {"pairs": len(selected), "exact_pairs": exact,
                                 "wrong_answers": wrong}
        wrong_answers += wrong

    judges = [json.loads(raw[f"discovery/review/judge{i}.json"]) for i in (1, 2)]
    pairs = json.loads(raw["discovery/review/pairs.json"])
    if any(set(judge) != set(pairs) or any(not reason for _, reason in judge.values())
           for judge in judges):
        raise ValueError("review judgments do not cover the worksheet with reasons")
    disagreements = [key for key in pairs if judges[0][key][0] != judges[1][key][0]]

    controls = json.loads(raw["discovery/similarity/controls.json"])
    seen: set[str] = set()
    for split in ("fit", "protect", "validation", "test"):
        verbs = {word for row in controls[split] for word in row[1:4]}
        if verbs & seen:
            raise ValueError("similarity control verbs cross a split")
        seen |= verbs

    protocols = {
        "pentagon_exposed": b"No independent annotator or unseen evaluation is claimed"
        in raw["cases/pentagon/PROTOCOL.md"],
        "nixon_selected": b"selected event anchors" in raw["discovery/nixon/REFERENCE.md"],
        "similarity_authored": b"One author chose all examples"
        in raw["discovery/similarity/PROTOCOL.md"],
    }
    if not all(protocols.values()):
        raise ValueError("a declared evaluation limit disappeared")

    return {
        "pin": PIN,
        "regression": {"pairs": len(rows), "wrong_answers": wrong_answers,
                       "conditions": regression},
        "review": {
            "pairs": len(pairs),
            "cases": dict(Counter(value[0] for value in pairs.values())),
            "judge_labels": [dict(Counter(value[0] for value in judge.values()))
                             for judge in judges],
            "exact_agreement": len(pairs) - len(disagreements),
            "disagreements": disagreements,
        },
        "similarity": {"split_rows": {key: len(value) for key, value in controls.items()},
                       "verb_splits_disjoint": True},
        "declared_limits": protocols,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    args = parser.parse_args()
    report = summarize(args.checkout)
    expected = {
        "pairs": 272, "wrong_answers": 144, "review_pairs": 67,
        "agreement": 60, "disagreements": ["p11", "p24", "p28", "p41", "p51", "p59", "p62"],
    }
    if (report["regression"]["pairs"], report["regression"]["wrong_answers"],
            report["review"]["pairs"], report["review"]["exact_agreement"],
            report["review"]["disagreements"]) != tuple(expected.values()):
        raise ValueError("receipt totals differ from the reviewed checkpoint")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
