from dataclasses import replace
from datetime import date
import unittest

from remembrance import Duty, Receipt, coverage_bounds, outstanding


class Remembrance(unittest.TestCase):
    def test_bounds_against_enumeration(self):
        for a in range(6):
            for b in range(6):
                for hi in range(min(a, b)+1):
                    for lo in range(hi+1):
                        sizes = [len(set(range(a)) | set(range(a-k, a-k+b)))
                                 for k in range(lo, hi+1)]
                        self.assertEqual(coverage_bounds(a,b,lo,hi), (min(sizes),max(sizes)))

    def test_unseen_people(self):
        observed = {1,2,3}
        for population in (observed, observed | {4,5}):
            self.assertEqual(coverage_bounds(len(population & {1,2}),
                                             len(population & {2,3}),1,1), (3,3))

    def test_bad_overlap(self):
        for args in [(2,3,0,3),(1,1,1,0),(0,1,-1,0)]:
            with self.assertRaises(ValueError):
                coverage_bounds(*args)

    def test_no_substitution(self):
        now = date(2026,1,1)
        check = Duty("A","inspect water","town",2,date(2025,12,31))
        memorial = replace(check, act="restore marker")
        paid = replace(check, act="pay award")
        receipt = Receipt(check,now,"log-4",True)
        other = [replace(receipt,duty=d) for d in (
            memorial, paid, replace(check,case="B"), replace(check,revision=1),
            replace(check,owner="former custodian"))]
        other += [replace(receipt,reviewed=False), replace(receipt,evidence=" "),
                  replace(receipt,completed=date(2026,1,2))]
        duties = [memorial, paid, check]
        self.assertEqual(outstanding(duties,other,now), {check})
        self.assertFalse(outstanding(duties,other+[receipt],now))
