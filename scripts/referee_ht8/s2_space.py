"""Lemma T(i) + Lemma R in space: every x (3D grid, and an alpha-adapted lattice on the layering planes) with
T_alpha u {x} antipodal must satisfy the claims of HT8-PROOF 2.2-2.3 (incl. square-pyramid form, alpha in {0,-1},
and the cube case alpha in {1,-2}).  Direct 3D antipodality only."""
import sys, time, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))  # release copy: was an absolute path
from rlib import *
import s1_lemmaR as R
F = Fraction
LIMIT = 110 if gaming() else 690
t0 = time.time()


def phi(x):
    return (1 - x[0] - x[1] - x[2], x[1], x[2])


def claim(al, x):
    if al == -1:
        return claim(F(0), phi(x))
    if al == -2:
        return claim(F(1), phi(x))
    if al == 0:
        X, Y_, Z_ = x
        Y, Z, H = 2 * Y_ - 1 + X, 2 * Z_ - 1 + X, X
        if H == 1:
            return (abs(Z) == 2 and abs(Y) <= 2) or (abs(Y) == 2 and abs(Z) <= 2)
        if H == -1:
            return (Z == 0 and abs(Y) <= 2) or (Y == 0 and abs(Z) <= 2)
        return False
    if al == 1:
        return x in ((1, 0, 1), (0, 1, 1), (1, 1, 0))
    ok = False
    if x[2] == 1 and R.predicted_z1(al, x[0], x[1]):
        ok = True
    if x[1] == 1 and R.predicted_z1(al, x[0], x[2]):
        ok = True
    return ok


tested = anti = viol = 0
als = R.alphas()
# part 1: 3D grid step 1/4 on [-3,3] x [-1.5,2.5]^2
for al in als:
    if time.time() - t0 > LIMIT * 0.6:
        print('TIME LIMIT part1 at', al); break
    for i in range(-12, 13):
        for j in range(-6, 11):
            for k in range(-6, 11):
                x = (F(i, 4), F(j, 4), F(k, 4))
                tested += 1
                if R.antip6(al, x):
                    anti += 1
                    if not claim(al, x):
                        viol += 1; print('VIOL part1', al, [str(c) for c in x], flush=True)
    print('p1 alpha', str(al), tested, anti, viol, round(time.time() - t0), flush=True)
# part 2: alpha-adapted lattice on the planes z = 1 and y = 1: coords (i + j alpha)/2, |i|,|j| <= 4
for al in als:
    if time.time() - t0 > LIMIT:
        print('TIME LIMIT part2 at', al); break
    vals = sorted(set(F(i, 2) + F(j, 2) * al for i in range(-5, 6) for j in range(-4, 5)))
    vals = [v for v in vals if -3 <= v <= 3]
    for w1 in vals:
        for w2 in vals:
            if not (-1 <= w2 <= 2):
                continue
            for x in ((w1, w2, F(1)), (w1, F(1), w2)):
                tested += 1
                if R.antip6(al, x):
                    anti += 1
                    if not claim(al, x):
                        viol += 1; print('VIOL part2', al, [str(c) for c in x], flush=True)
    print('p2 alpha', str(al), tested, anti, viol, round(time.time() - t0), flush=True)
print('TOTAL tested', tested, 'antipodal', anti, 'violations', viol)
