"""Independent finite challenges to the book's assumptions. Run with unittest."""
import unittest
from itertools import product
from pathlib import Path
import re

bits = (False, True)
small = range(5)

class GeometryTests(unittest.TestCase):
    def test_silence_and_power(self):
        worlds = list(product(bits, bits, small)) # pain, report, power
        silent = [w for w in worlds if not w[1]]
        self.assertEqual({w[0] for w in silent}, set(bits))
        # Removing equal consideration admits a rank-weighted rule.
        weights = [lambda w: int(w[0]), lambda w: int(w[0])+w[2]]
        for weight, expected in zip(weights, bits):
            self.assertEqual(any(a[0]==b[0] and a[2]>b[2] and weight(a)>weight(b)
                                 for a,b in product(worlds,repeat=2)),expected)

    def test_echo(self):
        for f in product(bits,repeat=2):
            self.assertTrue(any(f[report]!=pain for pain,report in product(bits,repeat=2)))
            # Restricting the possible worlds to perfect reporters changes II.
            self.assertEqual(all(f[p]==p for p in bits), f==bits)

    def test_fear(self):
        for r,c,d in product(small,repeat=3):
            if c<=d:
                self.assertFalse(r<=c and r>d)
                self.assertEqual((r>c and r<=d), r in range(c+1,d+1))
        self.assertTrue(3<=3 and 4>3) # a one-unit rise in relief restores speech
        self.assertTrue(2<=3 and 5>4) # relief changed along with cost

    def test_refusal(self):
        for s,l,f in product(small,repeat=3):
            safe = s-l>=f
            self.assertEqual(safe,f+l<=s)
            if f<=s and not safe:
                self.assertTrue(s-0>=f)
        self.assertFalse(0>=1) # removal alone cannot repair initial poverty

    def test_mandate(self):
        for live,yes,permit,same,s,l,f in product(bits,bits,bits,bits,small,small,small):
            gates = (same and live,yes,permit and f+l<=s)
            veto = not live or not same or not yes or not permit or s-l<f
            self.assertEqual(all(gates),not veto)
        self.assertFalse(all([True,True,False])) # signature with unsafe exit

    def test_profit(self):
        for r,c,d,m,k,z in product(small,repeat=6):
            before = m if r>c else 0
            after = k+z+(m if r>d else 0)
            self.assertEqual(before>after, c<r<=d and m>k+z)
            if before>after:
                self.assertEqual(after+(m-k-z),before)
                self.assertLessEqual(r,d)

    def test_room(self):
        sets = [set(i for i in bits if mask>>i&1) for mask in range(4)]
        def fit(a,b):
            return any(i!=j for i,j in product(a,b))
        for a,b,c,d in product(sets,repeat=4):
            if a<=c and b<=d and fit(a,b):
                self.assertTrue(fit(c,d))
        self.assertFalse(fit({0},{0}))
        self.assertTrue(fit({0},{0,1}))

    def test_handoff(self):
        for accept,ready in product(bits,repeat=2):
            owner = 'B' if accept and ready else 'A'
            self.assertEqual(owner=='A', not accept or not ready)
        # A transfer on receipt alone strands the case when B lacks capacity.
        self.assertEqual([(a,b) for a,b in product(bits,repeat=2) if a and not b],
                         [(True,False)])

    def test_evening(self):
        for day,w,c,r,q in product(small,repeat=5):
            if day-w-c-r>=q:
                self.assertGreaterEqual(day-w-c,q+r)
                for yes in bits:
                    self.assertEqual(yes and w+c+q+r<=day,yes)
        # Parallel duties invalidate the additive inference about time saved.
        self.assertEqual(max(3,2)-max(3,0),0)

    def test_index(self):
        root = Path(__file__).resolve().parents[1]
        lean = (root/'formal/Geometry.lean').read_text()
        book = (root/'book/geometry/README.md').read_text()
        ids = [n+str(i) for n in 'I II III IV V VI VII VIII IX'.split() for i in (1,2)]
        self.assertEqual(re.findall(r'^theorem (\w+)',lean,re.M),ids)
        self.assertEqual(re.findall(r'^#print axioms (\w+)',lean,re.M),ids)
        self.assertEqual(re.findall(r'^### ([IVX]+[0-9]+) ·',book,re.M),ids)
