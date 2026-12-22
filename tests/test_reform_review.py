import itertools
import unittest
from dataclasses import replace

from reform_review import Review, continuous, screen


READY = Review(2, 3, 2, 5, True, True, True, True, True, None, True)


class ReformReviewTests(unittest.TestCase):
    def test_both_can_pass_without_selecting(self):
        self.assertEqual(screen(READY), {
            "ordinary_act": True, "bounded_wait": True,
            "temporary_preservation": False,
        })

    def test_neither_and_independent_bridge(self):
        neither = replace(READY, assumptions_checked=None, next_review=4)
        self.assertFalse(any(screen(neither).values()))
        bridge = replace(neither, preservation_warrant=True)
        self.assertEqual(screen(bridge), {
            "ordinary_act": False, "bounded_wait": False,
            "temporary_preservation": True,
        })

    def test_boundary_and_no_backdating(self):
        self.assertTrue(screen(replace(READY, now=5))["ordinary_act"])
        self.assertFalse(screen(replace(READY, now=6))["ordinary_act"])
        self.assertTrue(screen(READY)["bounded_wait"])
        for kwargs in ({"next_review": 2}, {"review_duration": 0},
                       {"next_review": 4}, {"interim_continuity": None}):
            self.assertFalse(screen(replace(READY, **kwargs))["bounded_wait"])

    def test_each_gate_independently_blocks_its_own_path(self):
        all_ready = replace(READY, preservation_warrant=True)
        groups = {
            "ordinary_act": ("act_authority", "assumptions_checked", "transition_continuity"),
            "bounded_wait": ("wait_basis", "interim_continuity"),
            "temporary_preservation": ("preservation_warrant", "preservation_feasible"),
        }
        for target, fields in groups.items():
            for field in fields:
                for v in (None, False):
                    with self.subTest(field=field, v=v):
                        result = screen(replace(all_ready, **{field: v}))
                        self.assertEqual(result, {key: key != target for key in groups})

    def test_all_three_valued_findings(self):
        for values in itertools.product((None, False, True), repeat=7):
            r = Review(2, 3, 2, 5, *values)
            expected = tuple(all(v is True for v in part) for part in
                             (values[:3], values[3:5], values[5:]))
            self.assertEqual(tuple(screen(r).values()), expected)

    def test_small_clock_against_enumeration(self):
        for now, next_review, duration, last in itertools.product(range(5), repeat=4):
            r = replace(READY, now=now, next_review=next_review,
                        review_duration=duration, last_start=last)
            # Review must occupy every one of its consecutive ticks before
            # (not including) the last permissible start.
            ticks = list(range(next_review, next_review + duration))
            valid = next_review in range(now + 1, last + 1) and bool(ticks) and all(
                tick in range(now + 1, last) for tick in ticks
            )
            self.assertEqual(screen(r)["bounded_wait"], valid)

    def test_total_is_not_continuity(self):
        self.assertEqual(sum((1, 1)), sum((0, 2)))
        self.assertTrue(continuous(1, 1, 1))
        self.assertFalse(continuous(1, 0, 2))
        for floor, a, b in itertools.product(range(5), repeat=3):
            if continuous(floor, a, b):
                self.assertGreaterEqual(a + b, 2 * floor)

    def test_malformed_not_coerced(self):
        for kw in ({"now": -1}, {"review_duration": True},
                   {"last_start": 1.5}, {"wait_basis": 1},
                   {"assumptions_checked": "true"}):
            with self.assertRaises(ValueError):
                replace(READY, **kw)
        with self.assertRaises(ValueError):
            continuous(1, -1, 3)
