"""Random exact attack inside the regions of Lemma R, with heavy weight on boundaries (edges and vertices of
Delta1/Delta2, the edge sigma = 1, b1 = 1 + alpha, alpha -> -1, 0), plus the square-pyramid cross (case SP).
For each 8-point set: exact I, antipodal clique, and the HT8 pattern count.  usage: s4 seed"""
import sys, time, random, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))  # release copy: was an absolute path
from rlib import *
import s1_lemmaR as R
F = Fraction
LIMIT = 110 if gaming() else 690
t0 = time.time()
rng = random.Random(int(sys.argv[1]))


def rfrac(den=60):
    return F(rng.randint(0, den), den)


def pt_in_tri(tri):
    u = rng.random()
    if u < 0.2:
        return rng.choice(tri)
    if u < 0.6:
        a, b = rng.sample(tri, 2); t = rfrac()
        return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
    l = [rfrac() for _ in range(3)]
    s = sum(l) or 1
    l = [x / s for x in l]
    return tuple(sum(l[i] * tri[i][c] for i in range(3)) for c in range(2))


def sample_alpha():
    u = rng.random()
    if u < 0.15:
        return -1 + F(1, rng.choice([100, 1000, 10000]))
    if u < 0.3:
        return -F(1, rng.choice([100, 1000, 10000]))
    return -F(rng.randint(1, 59), 60)


def sample_x(al):
    D1 = [(F(1), F(0)), (1 + al, F(1)), (1 + al, -al)]
    w = pt_in_tri(D1)
    if rng.random() < 0.5:
        w = (al - w[0], 1 - w[1])          # Delta2
    if rng.random() < 0.5:
        return (w[0], w[1], F(1))
    return (w[0], F(1), w[1])


stats = {}
pat = {}
n8 = 0
counter = 0
while time.time() - t0 < LIMIT * 0.75:
    al = sample_alpha()
    Tp = list(R.T(al).values())
    S = [sample_x(al) for _ in range(3)]
    # half of the time force the Case II(i) edge: a, c on sigma = 1 in Delta1, b with b1 = 1 + alpha
    if rng.random() < 0.3:
        t1, t2 = sorted([rfrac(), rfrac()])
        a = (1 + al * t1, t1, F(1)); c = (1 + al * t2, t2, F(1))
        b = (1 + al, F(1), -al + rfrac() * (1 + al))
        S = [a, b, c]
    if len(set(S)) < 3 or not all(R.antip6(al, x) for x in S):
        continue
    Q = Poly(Tp + S)
    if not Q.ok or not Q.allvert:
        continue
    Q.colight(); n8 += 1
    if not Q.matching_le1():
        stats['I<=6 (matching>=2)'] = stats.get('I<=6 (matching>=2)', 0) + 1
    else:
        I = Q.illum(); nu = Q.antip_clique()
        stats[(I, nu)] = stats.get((I, nu), 0) + 1
        if I >= 7 and nu < I:
            print('COUNTEREXAMPLE', al, Q.P, flush=True)
    nco = sum(bin(c).count('1') for c in Q.co) // 2
    nS = sum(1 for a, b in [(5, 6), (5, 7), (6, 7)] if Q.co[a] >> b & 1)
    key = (nco, nS)
    pat[key] = pat.get(key, 0) + 1
print('caseII samples (8 vertices):', n8, 'stats', sorted(stats.items(), key=str))
print('(# co-lightable pairs, # of them inside S) histogram', sorted(pat.items())[:30])

# SP: square pyramid Q = (+-1,+-1,0), apex (0,0,1); S-vertices on the cross at H = -1 or on the H = 1 segments
stats2 = {}
n2 = 0
apexsq = [(1, 1, 0), (1, -1, 0), (-1, 1, 0), (-1, -1, 0), (0, 0, 1)]
def sp_point():
    u = rng.random()
    v = F(rng.randint(-24, 24), 12) if rng.random() < 0.7 else rng.choice([F(-2), F(2), F(0), F(1), F(-1)])
    if u < 0.35:
        return (v, F(0), F(-1))
    if u < 0.7:
        return (F(0), v, F(-1))
    s = rng.choice([-2, 2])
    return (v, F(s), F(1)) if u < 0.85 else (F(s), v, F(1))
while time.time() - t0 < LIMIT:
    S = [sp_point() for _ in range(3)]
    if len(set(S)) < 3:
        continue
    Q = Poly(apexsq + S)
    if not Q.ok or not Q.allvert:
        continue
    Q.colight(); n2 += 1
    if not Q.matching_le1():
        k = 'I<=6'
    else:
        I = Q.illum(); nu = Q.antip_clique(); k = (I, nu)
        if I >= 7 and nu < I:
            print('COUNTEREXAMPLE SP', Q.P, flush=True)
    stats2[k] = stats2.get(k, 0) + 1
print('SP samples', n2, sorted(stats2.items(), key=str))
print('time', round(time.time() - t0))
