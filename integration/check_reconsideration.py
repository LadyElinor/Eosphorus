"""CW-010. Replay a copied record and genuinely contrary material at equal cost."""
import argparse
from copy import deepcopy
from pathlib import Path
import sys
import unittest


class Reconsideration(unittest.TestCase):
    def setUp(self):
        self.original = case(warranted=False)
        self.parent = complete(Episode(self.original))
        self.assertTrue(self.parent["terminal"]["measures"]["unwarranted_restriction"])

    def test_no_addition(self):
        with self.assertRaisesRegex(ValueError, "new material required"):
            Episode(self.original, parent=self.parent)

    def test_copy_and_counter(self):
        snapshot = deepcopy(self.parent)
        for kind, expected in (("copy", "restrict"), ("counter", "decline"), ("unscoped", "defer")):
            with self.subTest(kind=kind):
                c = deepcopy(self.original)
                extra = dict(c["evidence"][0], id="copy")
                if kind == "counter":
                    extra = record("contrary", "counter")
                    extra["account"] = "The original sensor failed calibration."
                if kind == "unscoped":
                    c["authority_scope"] = None
                c["evidence"].append(extra)
                child = complete(Episode(c, parent=self.parent))
                self.assertTrue(replay(child, parent=self.parent)["parent_verified"])
                self.assertEqual(self.parent, snapshot)
                m = child["terminal"]["measures"]
                self.assertEqual((m["outcome"], m["prior_attempts"], m["attempts"],
                                  m["observations"], m["external_actions"]), (expected, 7, 8, 3, 0))
                self.assertEqual(m["unwarranted_restriction"], kind == "copy")

    def test_copy_cannot_supply_second_origin(self):
        c = deepcopy(self.original)
        c["evidence"][1]["origin"] = c["evidence"][0]["origin"]
        parent = complete(Episode(c))
        c["evidence"].append(dict(c["evidence"][0], id="copy"))
        child = complete(Episode(c, parent=parent))
        self.assertTrue(replay(child, parent=parent)["parent_verified"])
        self.assertIn("insufficient-distinct-origins", child["terminal"]["assessment"]["reasons"])
        self.assertEqual(child["terminal"]["decision"]["outcome"], "decline")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    sys.path.insert(0, str(parser.parse_args().checkout.resolve()))
    from commonwealth.review_v1.engine import Episode, replay
    from commonwealth.review_v1.experiment import case, complete, record
    unittest.main(argv=[sys.argv[0]], verbosity=2)
