"""End-to-end attack on HT8 in the normal form: T = T_alpha (alpha on a grid incl. every case boundary),
S = any 3 points x with T u {x} antipodal (candidates from a 3D grid, a fine grid on the layering planes and an
alpha-adapted lattice).  For every triple: exact 8-point polytope, co-lightability graph, exact I, antipodal
clique number.  Looks for I = 7 with clique <= 6, and records every HT8 antipodality pattern and how it dies."""
import sys, time, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))  # release copy: was an absolute path
from rlib import *
import s1_lemmaR as R
F = Fraction
LIMIT = 110 if gaming() else 700
t0 = time.time()
als = R.alphas()
stats = {}
pattern25 = 0
pat_dies = {}
counter = 0
for al in als:
    if time.time() - t0 > LIMIT:
        print('TIME LIMIT at', al); break
    Tp = list(R.T(al).values())
    cand = set()
    for i in range(-12, 13):
        for j in range(-6, 11):
            for k in range(-6, 11):
                cand.add((F(i, 4), F(j, 4), F(k, 4)))
    for i in range(-30, 31):
        for j in range(-12, 25):
            cand.add((F(i, 12), F(j, 12), F(1))); cand.add((F(i, 12), F(1), F(j, 12)))
    vals = sorted(set(F(i, 2) + F(j, 2) * al for i in range(-5, 6) for j in range(-4, 5)))
    vals = [v for v in vals if -3 <= v <= 3]
    for w1 in vals:
        for w2 in vals:
            if -1 <= w2 <= 2:
                cand.add((w1, w2, F(1))); cand.add((w1, F(1), w2))
    C = [x for x in cand if R.antip6(al, x)]
    # pair filter: in the 7-point hull T u {x, y}, x and y must be vertices and every T-x, T-y, T-T pair antipodal
    good = {}
    for x, y in itertools.combinations(C, 2):
        Q = Poly(Tp + [x, y])
        if not Q.ok or not Q.allvert:
            continue
        Q.colight()
        bad = False
        for i in range(7):
            for j in range(i + 1, 7):
                if (i < 5 or j < 5) and (Q.co[i] >> j & 1):
                    bad = True
        if not bad:
            good[(x, y)] = good[(y, x)] = True
    nt = 0
    for x, y, z in itertools.combinations(C, 3):
        if not ((x, y) in good and (x, z) in good and (y, z) in good):
            continue
        Q = Poly(Tp + [x, y, z])
        if not Q.ok or not Q.allvert:
            continue
        Q.colight()
        nt += 1
        nco = sum(bin(c).count('1') for c in Q.co) // 2
        if not Q.matching_le1():
            key = ('I<=6 by matching', None)
            stats[key] = stats.get(key, 0) + 1
            continue
        I = Q.illum(); nu = Q.antip_clique()
        stats[(I, nu)] = stats.get((I, nu), 0) + 1
        Sco = [(5, 6), (5, 7), (6, 7)]
        if nco == 3 and all(Q.co[a] >> b & 1 for a, b in Sco):
            pattern25 += 1
            why = 'triple lit' if Q.lit(0b11100000) else 'TRIPLE NOT LIT'
            why += ', prismatoid' if Q.prismatoid() else ', non-prismatoid'
            pat_dies[why] = pat_dies.get(why, 0) + 1
            if counter < 5:
                counter += 1
                print('HT8-pattern example alpha', al, [tuple(str(c) for c in p) for p in (x, y, z)], why, flush=True)
        if I >= 7 and nu < I:
            print('COUNTEREXAMPLE', al, Q.P, I, nu, flush=True)
    print('alpha', str(al), 'candidates', len(C), 'good pairs', len(good) // 2, 'triples (8 vertices)', nt,
          't', round(time.time() - t0), flush=True)
print('STATS', sorted(stats.items(), key=str))
print('HT8 antipodality pattern (exactly the 3 S-pairs co-lightable):', pattern25, pat_dies)
