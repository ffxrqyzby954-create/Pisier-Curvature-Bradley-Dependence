"""Finite checks of the forest argument and the covariance examples.

Python 3, standard library only. This is not a proof of the asymptotic
existence statement or of the interpolation bound.
"""
from itertools import product
from fractions import Fraction
from math import exp, log, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def cycle():
    # Use the even cycle C_18 with d=2, p=4 for the local estimate.
    # The girth exceeds twice the large-row bound, which is 8 in this model.
    n = 9
    options = [(0,1,2,3)]*n  # omit row, left, right, both columns
    masks, by_support = [], {}
    for choice in product(*options):
        if any(choice[i]&2 and choice[(i+1)%n]&1 for i in range(n)):
            continue
        support = sum(1 << i for i,v in enumerate(choice) if v)
        by_support.setdefault(support, choice)
        masks.append(choice)
    assert all(s in by_support for s in range(2**n-1))
    for u in range(n):
        assert any(b[u] == 3 for b in masks)
    def apply(choice,x):
        return [x[i]*int(bool(b&1))+x[(i+1)%n]*int(bool(b&2))
                for i,b in enumerate(choice)]
    tested = 0
    for x in product((-1,0,1),repeat=4):
        x = x + (0,0,0,0,0)
        h2 = sum(t*t for t in x)
        if not h2:
            continue
        s = sum(1 << i for i in range(n)
                if 2*(abs(x[i])+abs(x[(i+1)%n]))**2 > h2)
        assert s.bit_count() <= 8
        phi = apply(by_support[s],x)
        for b in masks:
            z = apply(b,x)
            err = sum((a-y)**4 for a,y,v in zip(z,phi,b) if v)
            assert err <= 81*h2**2
            assert sum(a*a for a in z) <= 2*h2
            tested += 1
    print("Cycle masks, simultaneous approximation tests:", len(masks), tested)

def signs():
    for m in range(1,10):
        signs = list(product((-1,1),repeat=m))
        assert all(sum(s[i] for s in signs)==0 for i in range(m))
        weights = [[1+b*s[i] for i in range(m) for b in (-1,1)] for s in signs]
        assert all(sum(row)==2*m for row in weights)
        assert all(sum(col)==2**m for col in zip(*weights))
        beta = Fraction(sum(abs(v-1) for row in weights for v in row),
                        2*len(signs)*2*m)
        assert beta == Fraction(1,2)
        assert all(sum(s[i]*s[j] for s in signs)==0
                   for i in range(m) for j in range(i))
    print("Uniform marginals, beta=1/2 and orthogonality checked for m=1,...,9.")

def scales():
    curves = [lambda x: x,lambda x: sqrt(x),lambda x: 1/(1-log(x)),lambda x: 1.]
    count = 0
    for j in range(1,65):
        d = 3**j+1
        p, a = 2+1/log(d),1/sqrt(d)
        assert Fraction(4*(d-1),d*d) <= Fraction(4,d)  # exact squares
        for curve in curves:
            t = curve(a)
            for idx in range(101):
                s = exp(-idx/2)
                upper = min(s*sqrt(1+d*t*t), s+s**(2/p)+3*t)
                assert upper <= 6*curve(s)
                count += 1
    print("Scale estimates across four sample curves:", count)

if __name__ == "__main__":
    cycle()
    signs()
    scales()
