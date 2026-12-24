import unittest

from disclosure_incentives import compare, exposed_grid


class DisclosureIncentivesTests(unittest.TestCase):
    def test_boundary_and_tie(self):
        self.assertEqual(compare(2, 1, 6, 1, 2), "tie")
        self.assertEqual(compare(2, 1, 7, 1, 2), "prompt-correction-cheaper")
        self.assertEqual(compare(2, 1, 5, 1, 2), "concealment-cheaper")

    def test_no_discovery_or_benefit(self):
        self.assertEqual(compare(1, 0, 8, 0, 1), "concealment-cheaper")
        self.assertEqual(compare(0, 0, 0, 0, 1), "tie")
        self.assertEqual(compare(1, 1, 8, 1, 1), "prompt-correction-cheaper")

    def test_unknown_does_not_decide(self):
        base = [2, 1, 6, 1, 2]
        for i in range(len(base)):
            unknown = base[:]
            unknown[i] = None
            self.assertEqual(compare(*unknown), "unresolved")

    def test_invalid_is_not_unknown(self):
        for bad in [(-1, 1, 6, 1, 2), (2, 1, 6, 3, 2),
                    (2, 1, 6, 0, 0), (True, 1, 6, 1, 2),
                    (None, 1, 6, 3, 2), (2, 1, 6, 0.5, 2)]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                compare(*bad)

    def test_independent_fraction_grid(self):
        result = exposed_grid()
        self.assertEqual(sum(result.values()), 4500)
        self.assertTrue(all(v > 0 for v in result.values()))
