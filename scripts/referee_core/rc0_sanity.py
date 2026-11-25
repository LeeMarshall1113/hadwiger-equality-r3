"""Sanity checks of rc1's own routines on bodies with known I, and a negative control:
the untilted directions (lam = 1) and over-tilted lam must FAIL on some sandwiched bodies."""
import sys, random, itertools
sys.argv = ['x', '0', '0']
import rc1_exact as R
from fractions import Fraction as F

def I_of(P):
    fac, v, nc = R.structure(P)
    return R.illum_number(fac, v, nc), len(v)

cube = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
tests = {
 'tetra(4)': [(0,0,0),(1,0,0),(0,1,0),(0,0,1)],
 'octa(6)': [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],
 'cube(8)': cube,
 'sq pyramid(5)': [(0,0,0),(2,0,0),(0,2,0),(2,2,0),(1,1,3)],
 'tri prism(6)': [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,1),(0,1,1)],
 'cube-minus-vertex(7)': [c for c in cube if c != (0,1,0)],
 'X_1/2 doubled (7)': [(0,0,2),(2,0,2),(0,2,2),(2,2,2),(0,1,0),(2,0,0),(2,2,0)],
 'bipyramid tri(5?)': [(0,0,0),(2,0,0),(0,2,0),(1,1,2),(1,1,-2)],
}
for k, P in tests.items(): print(k, I_of(P))

# negative control: proof directions with lam = 1 (no tilt) or lam >> dist on near-corner bodies
rng = random.Random(5)
fail_lam1 = fail_big = tot = 0
for trial in range(400):
    s = F(1, 2)
    X = [(0,0,1),(1,0,1),(0,1,1),(1,1,1),(0,s,0),(1,0,0),(1,1,0)]
    dl = F(1, 20)
    R_ = [(dl*rng.randint(1,4)/4, 1 - dl*rng.randint(1,4)/4, dl*rng.randint(1,4)/4) for _ in range(3)]
    R_ += [(dl*rng.randint(1,4)/4, dl*rng.randint(1,4)/4, dl*rng.randint(1,4)/4) for _ in range(3)]
    pts = list(dict.fromkeys([tuple(F(c) for c in p) for p in X + R_]))
    L = 1
    from math import gcd
    for p in pts:
        for c in p: L = L * c.denominator // gcd(L, c.denominator)
    P = [tuple(int(c*L) for c in p) for p in pts]
    fac, v, nc = R.structure(P)
    Mi = [(0,0,0),(0,L,0)]
    cubeL = [(i,j,k) for i in (0,L) for j in (0,L) for k in (0,L)]
    for lam, key in ((F(1), 'one'), (F(1,2), 'big')):
        q, pn = lam.denominator, lam.numerator
        dirs = []
        for w in cubeL:
            if w in Mi: continue
            sig = [1 if w[i] == L else -1 for i in range(3)]
            d = [-sig[i]*q for i in range(3)]
            for c in Mi:
                diff = [i for i in range(3) if w[i] != c[i]]
                if len(diff) == 1: d[diff[0]] = -sig[diff[0]]*pn
            dirs.append(tuple(d))
        dirs.append((1,0,1))
        ok = all(any(R.lights(d, nc[i]) for d in dirs) for i in range(len(v)))
        if not ok:
            if key == 'one': fail_lam1 += 1
            else: fail_big += 1
    tot += 1
print('negative control: bodies', tot, 'lam=1 fails', fail_lam1, 'lam=1/2 (> dist) fails', fail_big)
