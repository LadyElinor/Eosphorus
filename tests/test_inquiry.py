from dataclasses import replace
from itertools import product
from unittest import TestCase

from inquiry import (
    BACKUP, BOTH, EARLY, LATE, QUIET, RECORDS, History, Status, assess, hearing, minimum_message_menu, options,
)


class Accounts(TestCase):
    def test_copy_adds_no_origin(self):
        self.assertEqual(assess(BACKUP, RECORDS[:1]), assess(BACKUP, RECORDS[:2]))

    def test_competing_report_leaves_both_sides(self):
        f = assess(BACKUP, RECORDS)
        self.assertIs(f.status, Status.CONFLICT)
        self.assertEqual(f.support, {"staff schedule"})
        self.assertEqual(f.opposition, {"clerk's call"})
        self.assertEqual(f, assess(BACKUP, tuple(reversed(RECORDS))))

    def test_withdrawal_reaches_the_copy(self):
        self.assertIs(assess(BACKUP, RECORDS, frozenset({"staff schedule"})).status,
                      Status.OPPOSE)
        self.assertIs(assess(BACKUP, RECORDS[:2], frozenset({"staff schedule"})).status,
                      Status.UNKNOWN)

    def test_scope_is_exact(self):
        for name in ("subject", "verb", "object", "occasion"):
            other = replace(BACKUP, **{name: "different"})
            self.assertIs(assess(other, RECORDS).status, Status.UNKNOWN)

    def test_missing_identities_do_not_match(self):
        for name in ("subject", "verb", "object", "occasion"):
            with self.assertRaises(ValueError):
                replace(BACKUP, **{name: "  "})

    def test_inconsistent_input(self):
        with self.assertRaises(ValueError):
            assess(BACKUP, RECORDS + RECORDS[:1])
        with self.assertRaises(ValueError):
            assess(BACKUP, RECORDS, frozenset({"misspelled"}))


class Hearing(TestCase):
    def run_case(self, **changes):
        return hearing(**({"ask": False, "silence": True, "reports": RECORDS[:2]} | changes))

    def test_silence_removes_guarantee_at_one_credit(self):
        known = self.run_case(ask=True, budget=1, silence=False)
        self.assertEqual(known, {"early": (EARLY,), "late": (LATE,)})
        self.assertEqual(self.run_case(ask=True, budget=1), {**known, QUIET: ()})

    def test_common_offer_can_preserve_privacy(self):
        self.assertEqual(self.run_case(), {QUIET: (BOTH,)})
        self.assertEqual(self.run_case(budget=1), {QUIET: ()})

    def test_missing_history_and_disputed_staffing(self):
        for change in (dict(add_absent=True), dict(reports=RECORDS), dict(reports=())):
            self.assertEqual(self.run_case(**change), {QUIET: ()})

    def test_deadlines_and_authority(self):
        self.assertEqual(self.run_case(decision_at=10), {QUIET: (BOTH,)})
        self.assertEqual(self.run_case(decision_at=11, authority_until=12), {QUIET: ()})
        self.assertEqual(self.run_case(authority_until=8), {QUIET: ()})
        with self.assertRaises(ValueError):
            self.run_case(budget=True)

    def test_unknown_is_not_permission(self):
        for value in ("unknown", 1, None, "false"):
            with self.assertRaises(ValueError):
                options((History("a", frozenset({"ok"})),), ("b",), lambda *_: value)
            with self.assertRaises(ValueError):
                self.run_case(silence=value)

    def test_asking_can_consume_the_last_hour(self):
        # A delayed true answer no longer buys an available booking.
        self.assertEqual(self.run_case(ask=True, silence=False, decision_at=11),
                         {"early": (), "late": ()})
        self.assertEqual(self.run_case(decision_at=10), {QUIET: (BOTH,)})

    def test_reject_vacuous_inputs(self):
        for rows in ((), (History("a", frozenset()),), (History("x", {"ok"}),) * 2):
            with self.assertRaises(ValueError):
                options(rows, ("act",), lambda *_: True)

    def test_exhaustive_small_inquiries(self):
        # 9 nonempty reply patterns x 256 feasibility tables. Compare the
        # intersection algorithm with direct enumeration of total plans.
        acts, replies, worlds = ("a", "b"), ("yes", "quiet"), ("one", "two")
        subsets = (replies[:1], replies[1:], replies)
        cells = tuple(product(worlds, replies, acts))
        for first, second in product(subsets, repeat=2):
            rows = (History("one", frozenset(first)), History("two", frozenset(second)))
            for bits in product((False, True), repeat=len(cells)):
                table = dict(zip(cells, bits))
                result = options(rows, acts, lambda *k: table[k])
                actual = {p for p in product(acts, repeat=2)
                          if all(p[replies.index(q)] in allowed for q, allowed in result.items())}
                expected = {p for p in product(acts, repeat=2)
                            if all(table[h.name, q, p[i]] for h in rows
                                   for i, q in enumerate(replies) if q in h.replies)}
                self.assertEqual(actual, expected)


class SharedCapacity(TestCase):
    def test_the_same_two_slots(self):
        # Index a booking by resident then time. Each bit is one exclusive hold.
        residents = times = (0, 1)
        cells = tuple(product(residents, times))
        books = []
        for bits in product((False, True), repeat=4):
            book = dict(zip(cells, bits))
            if all(sum(book[p, t] for p in residents) <= 1 for t in times):
                books.append(book)
        self.assertEqual(len(books), 9)
        schedules = ((0, 1), (1, 0))
        for p in residents:
            self.assertTrue(any(all(b[p, w[p]] for w in schedules) for b in books))
        for w in schedules:
            self.assertTrue(any(all(b[p, w[p]] for p in residents) for b in books))
        self.assertFalse(any(all(b[p, w[p]] for p in residents for w in schedules)
                             for b in books))


class MessageMenu(TestCase):
    def test_pairwise_overlap_still_needs_two_messages(self):
        acts = ("library", "market", "school")
        rows = ((True, True, False), (False, True, True), (True, False, True))
        self.assertEqual(minimum_message_menu(acts, rows), ("library", "market"))

    def test_improved_offer_can_remove_the_need_to_distinguish(self):
        rows = ((True, False, True), (False, True, True))
        self.assertEqual(minimum_message_menu(("east", "west", "either"), rows),
                         ("either",))

    def test_uncovered_history_and_empty_case(self):
        self.assertIsNone(minimum_message_menu(("a", "b"), ((True, False), (False, False))))
        for acts, rows in (((), ((True,),)), (("a",), ()), (("a", "a"), ((True, True),)),
                           (("a",), ((True, False),)), (("a",), ((1,),)), ((" ",), ((True,),))):
            with self.subTest(acts=acts, rows=rows):
                with self.assertRaises(ValueError):
                    minimum_message_menu(acts, rows)

    def test_exhaustive_three_by_three_against_decoder_enumeration(self):
        acts = ("a", "b", "c")
        for bits in product((False, True), repeat=9):
            rows = tuple(bits[i:i+3] for i in range(0, 9, 3))
            # Enumerate arbitrary decoders with k labels, even repeated images.
            feasible = [k for k in range(1, 4)
                        if any(all(any(row[a] for a in decoder) for row in rows)
                               for decoder in product(range(3), repeat=k))]
            menu = minimum_message_menu(acts, rows)
            if not feasible:
                self.assertIsNone(menu)
            else:
                self.assertIsNotNone(menu)
                self.assertEqual(len(menu), min(feasible))
                self.assertTrue(all(any(row[acts.index(a)] for a in menu) for row in rows))
