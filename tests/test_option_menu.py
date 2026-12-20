import itertools
import unittest

from option_menu import Status, assess


class OptionMenuTests(unittest.TestCase):
    def test_observed_denial_does_not_identify_grant(self):
        self.assertEqual(assess("deny", "grant", [{"deny"}]), Status.EXCLUDED)
        self.assertEqual(assess("deny", "grant", [{"deny", "grant"}]), Status.NECESSARY)
        self.assertEqual(assess("deny", "grant", [{"deny"}, {"deny", "grant"}]),
                         Status.POSSIBLE)

    def test_witnessed_outcome_is_present_in_every_compatible_menu(self):
        self.assertEqual(assess("deny", "deny", [set(), {"grant"}, {"deny"}]),
                         Status.NECESSARY)

    def test_incompatible_worlds_are_not_used(self):
        self.assertEqual(assess("deny", "grant", [{"grant"}, {"deny"}]),
                         Status.EXCLUDED)

    def test_inconsistency_is_not_a_vacuous_result(self):
        for menus in ([], [set()], [{"grant"}]):
            self.assertEqual(assess("deny", "grant", menus), Status.INCONSISTENT)

    def test_multiplicity_does_not_measure_probability(self):
        self.assertEqual(assess("deny", "grant", [{"deny"}] * 100 + [{"deny", "grant"}]),
                         Status.POSSIBLE)

    def test_all_families_of_two_outcome_menus(self):
        menus = [set(), {"deny"}, {"grant"}, {"deny", "grant"}]
        for bits in itertools.product((False, True), repeat=4):
            family = [menu for menu, selected in zip(menus, bits) if selected]
            expected = {(False, False): Status.INCONSISTENT,
                        (True, False): Status.EXCLUDED,
                        (False, True): Status.NECESSARY,
                        (True, True): Status.POSSIBLE}[bits[1], bits[3]]
            self.assertEqual(assess("deny", "grant", family), expected)

    def test_malformed_identifiers(self):
        for menus in (["deny"], [{"deny", ""}], [{" grant"}], [{1}]):
            with self.assertRaises(ValueError):
                assess("deny", "grant", menus)
        with self.assertRaises(ValueError):
            assess("", "grant", [])
