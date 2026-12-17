"""Compare Babalon's local follow-up with the pinned report, allowing fresh receipt IDs."""
import argparse
import json
from pathlib import Path


def normalized(path):
    report = json.loads(path.read_text())
    for study in ("original", "review_contrast"):
        by_case = {}
        for row in report[study]["rows"]:
            receipt = row.pop("read_id")
            key = row["case"], row["purchase"]
            if by_case.setdefault(key, receipt) != receipt:
                raise ValueError("different receipts under matched exposure")
            if receipt and row["answer"]["citation"] == receipt:
                row["answer"]["citation"] = "<own receipt>"
    return report


def compare(checkout, local):
    base = checkout / "reports"
    recorded = normalized(base / "attribution-primary.json")
    fresh = normalized(local)
    if fresh != recorded:
        raise ValueError("replay differs beyond receipt identity")
    primary = json.loads((base / "last-credit-primary.json").read_text())
    failures = {(r["case"], r["arm"]) for r in primary["rows"]
                if r["outcome"] == "unsupported_answer"}
    if failures != {(i, arm) for i in (7, 27) for arm in ("always", "never", "keyword", "learned")}:
        raise ValueError("primary failures changed")
    for purchase in (0, 1):
        rows = fresh["original"]["rows"]
        pairs = {arm: {r["case"]: r for r in rows if r["purchase"] == purchase and r["arm"] == arm}
                 for arm in ("legacy", "source_bound")}
        changed = [i for i in range(32)
                   if pairs["legacy"][i]["outcome"] != pairs["source_bound"][i]["outcome"]]
        print("Purchase", purchase, "changed grades", changed)
        for i in changed:
            print(i, *(p[i]["outcome"] for p in pairs.values()))
    print("External routing", fresh["external"]["correct"])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("checkout", type=Path)
    p.add_argument("local", type=Path)
    args = p.parse_args()
    compare(args.checkout, args.local)
