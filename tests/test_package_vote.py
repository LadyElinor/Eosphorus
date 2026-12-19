import itertools
import unittest

from package_vote import witness


class PackageVoteTests(unittest.TestCase):
    def test_all_profiles_through_five_voters(self):
        for n in range(6):
            profiles = list(itertools.product((False, True), repeat=n))
            for package in profiles:
                for component in profiles:
                    values = witness(package, component)
                    self.assertEqual(len(values), n)
                    self.assertEqual(tuple(a + b for a, b in values),
                                     tuple(1 if p else -1 for p in package))
                    self.assertEqual(tuple(a > 0 for a, _ in values), component)
                    self.assertEqual(tuple(a + b > 0 for a, b in values), package)

    def test_unanimous_package_opposed_component(self):
        self.assertEqual(witness((True,) * 3, (False,) * 3), ((-1, 2),) * 3)

    def test_unanimous_component_rejected_package(self):
        self.assertEqual(witness((False,) * 3, (True,) * 3), ((1, -2),) * 3)

    def test_invalid(self):
        for p, c in [((True,), ()), ((1,), (True,)), ((False,), (None,))]:
            with self.assertRaises(ValueError):
                witness(p, c)
