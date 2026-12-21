import itertools
import unittest

from artifact_form import ComponentObservation, assess


def obs(key, value, packet="p@1", form="order"):
    return ComponentObservation(packet, key, form, value)


class ArtifactFormTests(unittest.TestCase):
    def test_reference_in_cover_letter_not_containment(self):
        self.assertEqual(assess("p@1", "order", [obs("letter", False)]), "unknown")
        self.assertEqual(assess("p@1", "order", [obs("letter", False)],
                                complete_roster=True), "checked-absent")

    def test_mixed_packet(self):
        self.assertEqual(assess("p@1", "order", [obs("letter", False), obs("attachment", True)]),
                         "established")

    def test_unread_component(self):
        self.assertEqual(assess("p@1", "order", [obs("attachment", None)],
                                complete_roster=True), "unknown")

    def test_scope_and_conflict(self):
        for records in ([obs("x", True, packet="p@0")], [obs("x", True, form="letter")],
                        [obs("x", True), obs("x", False)], [obs("", True)]):
            with self.assertRaises(ValueError):
                assess("p@1", "order", records)

    def test_invalid_types(self):
        with self.assertRaises(TypeError):
            assess("p@1", "order", [obs("x", 1)])
        with self.assertRaises(TypeError):
            assess("p@1", "order", complete_roster=1)
        with self.assertRaises(ValueError):
            assess("", "order")

    def test_all_finite_compatible_worlds(self):
        for n in range(4):
            for state in itertools.product((True, False, None), repeat=n):
                for complete in (False, True):
                    worlds = []
                    for bits in itertools.product((True, False), repeat=n):
                        if all(s is None or s == b for s, b in zip(state, bits)):
                            for hidden in ([False] if complete else [False, True]):
                                worlds.append(any(bits) or hidden)
                    result = assess("p@1", "order", [obs(str(i), s) for i, s in enumerate(state)],
                                    complete_roster=complete)
                    expected = ("established" if all(worlds) else
                                "checked-absent" if not any(worlds) else "unknown")
                    self.assertEqual(result, expected)
