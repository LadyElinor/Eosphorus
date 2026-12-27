"""Independent small-world checks. Each experiment compares outcomes with a bound."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
B = (False, True)
N = range(5)


def assign(signal):
    return any(all(rule[signal[w]] == w for w in B)
               for rule in product(B, repeat=3))


def longest(l, r):
    return max(map(len, ("."*l + "#" + "."*r).split("#")))


class Second(unittest.TestCase):
    def test_rankings(self):
        for a,b,k in product(N,repeat=3):
            if a+1 < b and k>1:
                u,v = (a+1,b),(a,b+k)
                self.assertTrue(min(u)>min(v) and sum(u)<sum(v))
            if k and a+k<=b:
                u,v = (a+k,b),(a,b+k)
                self.assertTrue(sum(u)==sum(v) and min(u)>min(v))

    def test_silence(self):
        for p,q,r,s in product(N,repeat=4):
            if not p+q:
                continue
            delta = Fraction(p,p+q)-Fraction(p+r,p+q+r+s)
            self.assertEqual((delta<0,delta==0),(p*s<r*q,p*s==r*q))

    def test_future(self):
        for r,c,f in product(N,repeat=3):
            if c<r:
                active = [k for k in range(10) if r-c+f-k>0]
                self.assertEqual(max(active),r+f-c-1)
        self.assertFalse(4-3+1-2>0)

    def test_two_goods(self):
        for s,t,l,h,f,g in product(range(3),repeat=6):
            feasible = [(x,y) for x,y in product(N,repeat=2)
                        if s+x-l>=f and t+y-h>=g]
            least = max(0,f+l-s),max(0,g+h-t)
            self.assertIn(least,feasible)
            self.assertTrue(all(x>=least[0] and y>=least[1] for x,y in feasible))

    def test_warrant(self):
        for a,b,r,x,y,z in product(N,repeat=6):
            parent = set(range(a,b))-set(range(r,5))
            child = set(range(x,y))-set(range(z,5))
            self.assertEqual(parent & child,set(range(max(a,x),min(b,r,y,z))))
        self.assertFalse(2 in set(range(0,2)) & set(range(1,4)))

    def test_signal(self):
        for sig in product(range(3),repeat=2):
            self.assertEqual(assign(sig),len(set(sig))==2)
        for n in range(11):
            self.assertLessEqual(min(Fraction(n,10),1-Fraction(n,10)),Fraction(1,2))

    def test_parallel_and_sequential(self):
        for t,x,y,d in product(N,repeat=4):
            serial = [e for e in range(13) if d+e-t>=x+y]
            self.assertEqual(min(serial),max(0,t+x+y-d))
            self.assertEqual(t+max(x,y)<=d, t+x<=d and t+y<=d)

    def test_fragments(self):
        for l,r,q in product(N,repeat=3):
            if max(l,r)<q<=l+r:
                moves = [n for n in range(min(l,r)+1)
                         if longest(max(l,r)+n,min(l,r)-n)>=q]
                self.assertEqual(min(moves),q-max(l,r))

    def test_joint_repairs(self):
        for t,x,y,d,l,r,q in product(range(3),repeat=7):
            if max(l,r)<q<=l+r:
                good = [(a,b) for a,b in product(range(7),range(min(l,r)+1))
                        if t+x+y<=d+a and longest(max(l,r)+b,min(l,r)-b)>=q]
                self.assertEqual(min(good),(max(0,t+x+y-d),q-max(l,r)))

    def test_speech_channel(self):
        # Sanction assessed on the old procedure. The message is a chosen hour or blank.
        count = 0
        for r,c,d,m,k,z in product(range(4),repeat=6):
            if not (c<r<=d and k+z<m):
                continue
            for fine,helped,on_time,rested in product(N,N,B,B):
                signal = (0,1) if r>max(0,d-helped) else (2,2)
                outcome = (m-k-z-fine<=0 and assign(signal) and on_time and rested)
                bound = fine>=m-k-z and helped>=d-r+1 and on_time and rested
                self.assertEqual(outcome,bound)
                count += 1
        self.assertEqual(count,10000)

    def test_shared_clock(self):
        for t,x,y,d,l,b,q in product(N,repeat=7):
            if b>=q:
                continue
            can = any(t+x+y<=d+e and longest(l-e,b)>=q for e in range(l+1))
            self.assertEqual(can,max(0,t+x+y-d)+q<=l)
        self.assertFalse(any(e>=10 and 35-e>=30 for e in range(36)))

    def test_proof_index(self):
        book = (ROOT/'book/geometry/second/README.md').read_text()
        ids = re.findall(r'^### ([IVX]+[0-9]+) ·',book,re.M)
        self.assertEqual((len(ids),len(set(ids)),book.count('**Demonstration.**')),(40,40,40))
        sources = [(ROOT/'formal'/name).read_text() for name in ('Geometry.lean','GeometrySecond.lean')]
        for label in ('theorem','#print axioms'):
            self.assertCountEqual(ids,re.findall('^'+label+r' (\w+)', '\n'.join(sources),re.M))
