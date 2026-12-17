"""GR-002. Run against the pinned GeometricReasoner and its small English parser."""
import argparse
from itertools import permutations, product
from pathlib import Path
import sys
import unittest

TEXT = {
    "rule": "If Rae Kim received the notice, the clerk may release the car.",
    "key": "Rae Kim, the editor, arrived.",
    "yes": "The editor received the notice.",
    "no": "The editor did not receive the notice.",
    "direct": "Rae Kim received the notice.",
    "deny": "Rae Kim did not receive the notice.",
    "rival": "Jane Kim, the editor, arrived.",
}


def trial(ids, origins=None):
    rows = [dict(id=k, text=TEXT[k], origin=(origins or {}).get(k, k))
            for k in ("rule", *ids)]
    graph = construct(rows)
    events = {e["id"]: e for e in graph["events"]}
    guard, = [g for e in events.values() for g in e["guards"]]
    path, = graph["paths"].values()

    # Count all recorded licensing spans conservatively within each route.
    # This fixture has only direct witnesses and a single role lookup.
    def roots(event):
        sources = {event["source"]}
        for alias in event["proposition"]["bindings"]:
            sources.update(s for s, _, _ in graph["aliases"][alias]["spans"])
        return {graph["origins"][s] for s in sources}

    separate = set()
    for a, b in product(guard["for"], guard["against"]):
        x, y = events[a], events[b]
        if x["passage"] != y["passage"] and roots(x).isdisjoint(roots(y)):
            separate.add((x["source"], y["source"]))
    return path["status"], guard["separate_origins"], separate, graph


class Witnesses(unittest.TestCase):
    def test_withdraw(self):
        base = ("key", "yes", "no")
        self.assertEqual(trial(base[:2])[0], "Active")
        self.assertEqual(trial(base)[:3], ("Conflict", False, set()))
        for ids in (base[1:], (*base, "rival")):
            status, _, pairs, graph = trial(ids)
            self.assertEqual((status, pairs), ("Unknown", set()))
            self.assertTrue(any(f["status"] == "Conflict" for f in graph["findings"].values()))
        self.assertEqual(trial((*base[1:], "direct"))[0], "Active")
        self.assertEqual(trial(("direct", "deny"))[:3],
                         ("Conflict", True, {("direct", "deny")}))

    def test_one_independent_account(self):
        status, pooled, pairs, _ = trial(("key", "yes", "no", "direct"))
        self.assertEqual((status, pooled, pairs), ("Conflict", False, {("direct", "no")}))
        self.assertEqual(trial(("key", "yes", "no", "direct"), {"direct": "key"})[2], set())

    def test_order(self):
        flags = []
        for ids in permutations(("yes", "no", "direct", "deny")):
            status, pooled, pairs, graph = trial(("key", *ids))
            self.assertEqual((status, pooled), ("Conflict", False))
            self.assertEqual(pairs, {("yes", "deny"), ("direct", "no"), ("direct", "deny")})
            finding, = [f for f in graph["findings"].values() if f["status"] == "Conflict"]
            flags.append(finding["disjoint_conflict"])
        self.assertEqual((sum(flags), len(flags)), (18, 24))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    sys.path.insert(0, str(parser.parse_args().checkout.resolve()))
    from discovery.context import construct
    unittest.main(argv=[sys.argv[0]], verbosity=2)
