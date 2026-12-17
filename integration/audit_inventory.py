"""Check pinned Git trees against the inventory. Never changes reading status."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent


def entries(folder, revision):
    def git(*args):
        return subprocess.check_output(["git", "--no-replace-objects", "-C", str(folder), *args])
    if git("rev-parse", "--verify", revision + "^{commit}").decode().strip() != revision:
        raise ValueError(f"unexpected commit in {folder}")
    for row in git("ls-tree", "-rz", "-l", revision).split(b"\0"):
        if row:
            header, name = row.split(b"\t", 1)
            mode, kind, oid, size = header.decode().split()
            yield name.decode(), kind, oid, size


def audit(parent, inventory):
    blobs = defaultdict(list)
    links, gaps, counts = [], [], {}
    for repo, item in inventory.items():
        folder = parent / repo
        if not folder.is_dir():
            raise FileNotFoundError(folder)
        actual = set()
        for path, kind, oid, size in entries(folder, item["revision"]):
            if kind == "commit":
                links.append([repo, path, oid])
                continue
            if kind != "blob":
                raise ValueError(kind)
            actual.add(path)
            blobs[oid].append((repo, path, int(size)))
        expected = set(item["paths"])
        if actual != expected:
            gaps.append([repo, sorted(expected - actual), sorted(actual - expected)])
        counts[repo] = len(actual)
    return dict(files=sum(counts.values()), repositories=counts, unique_blob_ids=len(blobs),
                cross_repository_groups=sum(len({r for r, _, _ in uses}) > 1 for uses in blobs.values()),
                zero_bytes=sum(n == 0 for uses in blobs.values() for _, _, n in uses),
                gitlinks=links, differences=gaps)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parent", type=Path, help="directory of local repositories named as in inventory.json")
    result = audit(parser.parse_args().parent, json.loads((ROOT / "inventory.json").read_text()))
    print(json.dumps(result, indent=2))
    if result["differences"]:
        raise SystemExit(1)
