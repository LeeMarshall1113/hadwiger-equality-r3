# Hostile referee test of Theorem ESC (AR-ESCAPE.md). Own code only (rlib.py in this folder).
# usage: python esc_test.py SEED SECONDS [LAM] [EXACT_FRACTION]
import sys, time, random, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import to_int_points, int_dir, hull, illum, lights_all, maximal_lit_sets, min_cover

seed = int(sys.argv[1]); LIMIT = float(sys.argv[2])
LAM = Fr(sys.argv[3]) if len(sys.argv) > 3 else Fr(1, 2)
EXACT_P = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
if os.path.exists(os.environ.get('GAMING_FLAG_PATH', '')):
    LIMIT = min(LIMIT, 100)
rng = random.Random(seed)
T0 = time.time()

C0 = (Fr(0), Fr(0), Fr(0)); C1 = (Fr(0), Fr(1), Fr(0))
CUBE = [(Fr(a), Fr(b), Fr(c)) for a in (0, 1) for b in (0, 1) for c in (0, 1)]


def Xs(s):
    return [(Fr(0), Fr(0), Fr(1)), (Fr(1), Fr(0), Fr(1)), (Fr(0), Fr(1), Fr(1)), (Fr(1), Fr(1), Fr(1)),
            (Fr(0), s, Fr(0)), (Fr(1), Fr(0), Fr(0)), (Fr(1), Fr(1), Fr(0))]


def rq(den=8):
    return Fr(rng.randint(0, den), den)


ADV = len(sys.argv) > 5 and sys.argv[5] == 'adv'


def rand_R(s):
    R = []
    k = rng.randint(6, 14) if ADV else rng.randint(0, 6)
    for _ in range(k):
        t = rng.random()
        c = C0 if rng.random() < 0.5 else C1
        if ADV: t = 0.4 + 0.4 * rng.random()
        if t < 0.15:
            R.append((rq(), rq(), rq()))
        elif t < 0.3:  # on a face
            p = [rq(), rq(), rq()]; p[rng.randint(0, 2)] = Fr(rng.randint(0, 1)); R.append(tuple(p))
        elif t < 0.4:  # on an edge
            p = [Fr(rng.randint(0, 1)) for _ in range(3)]; p[rng.randint(0, 2)] = rq(16); R.append(tuple(p))
        elif t < 0.6:  # near a missing corner, possibly on its faces / edges
            eps = rng.choice([Fr(1, 1000), Fr(1, 100), Fr(1, 10), Fr(1, 3), Fr(2, 3)])
            off = [eps * rq(4) for _ in range(3)]
            nz = rng.randint(0, 3)
            for idx in rng.sample(range(3), 3 - nz if nz < 3 else 0):
                pass
            # set some offsets to zero (stay on faces / edges through c)
            for idx in range(3):
                if rng.random() < 0.35: off[idx] = Fr(0)
            if off == [0, 0, 0]: off[rng.randint(0, 2)] = eps
            sg = [1, 1 if c == C0 else -1, 1]
            R.append(tuple(c[l] + sg[l] * off[l] for l in range(3)))
        elif t < 0.8:  # rational sphere points round the corner (curved cap approximation)
            a = Fr(rng.randint(1, 9), 10); b = Fr(rng.randint(1, 9), 10)
            if a*a + b*b >= 1: a, b = a/2, b/2
            D = 1 + a*a + b*b
            u = (2*a/D, 2*b/D, (1 - a*a - b*b)/D)
            u = [u[l] for l in rng.sample(range(3), 3)]
            r = rng.choice([Fr(1, 100), Fr(1, 10), Fr(1, 3), Fr(1, 2), Fr(9, 10)])
            sg = [1, 1 if c == C0 else -1, 1]
            R.append(tuple(c[l] + sg[l] * r * u[l] for l in range(3)))
        elif t < 0.9:
            R.append(c)
        else:  # points close to E
            R.append((Fr(rng.randint(0, 3), 100), rq(16), Fr(rng.randint(0, 3), 100)))
    return R


def rand_v():
    while True:
        pat = [rng.choice('-0+') for _ in range(3)]
        if ADV and rng.random() < 0.7:
            pat = [rng.choice('-0'), '0', rng.choice('-0')]
        if pat != ['0', '0', '0']: break
    v = []
    for ch in pat:
        if ch == '0':
            r = rng.random()
            v.append(Fr(rng.randint(0, 1)) if r < 0.25 else Fr(rng.randint(1, 99), 100) if r < 0.6 else rq(8))
        else:
            t = rng.choice([Fr(1, 1000), Fr(1, 100), Fr(1, 20), Fr(1, 4), Fr(1), Fr(3), Fr(10), Fr(100)])
            t = t * Fr(rng.randint(1, 9), rng.randint(1, 9))
            v.append(-t if ch == '-' else 1 + t)
    return tuple(v), ''.join(pat)


def sigma(w): return tuple(2*c - 1 for c in w)


def directions(s, M, v, i, lam):
    bey = [max(v[l] - 1, -v[l], Fr(0)) for l in range(3)]
    B = max(bey)
    tow = 1 if v[i] > 1 else -1
    e = 1 if tow == 1 else 0
    delta = bey[i] / (5 * (1 + B))
    dirs = []
    for g1 in CUBE:
        if g1[i] != 1 - e: continue  # far vertex
        g = list(g1); g[i] = Fr(e); g = tuple(g)
        D = [-c for c in sigma(g1)]
        D[i] = tow * delta
        if g not in M:
            for c in M:
                diff = [l for l in range(3) if c[l] != g[l]]
                if len(diff) == 1 and diff[0] != i and c[i] == e:
                    D[diff[0]] *= lam
        dirs.append(tuple(D))
    X = Xs(s)
    z = tuple(sum(p[l] for p in X) / 7 for l in range(3))
    dirs.append(tuple(z[l] - v[l] for l in range(3)))
    if len(M) == 2 and i != 1:
        dirs.append((Fr(1), Fr(0), Fr(1)))
    return dirs


stats = {}
fails = []
n = 0; nexact = 0
Ihist = {}
while time.time() - T0 < LIMIT:
    s = rng.choice([Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1)])
    R = rand_R(s)
    if rng.random() < 0.03:
        R = list(R) + [C0, C1]
    K0 = Xs(s) + R
    M = [c for c in (C0, C1) if c not in K0]
    v, pat = rand_v()
    pts = K0 + [v]
    ipts, L = to_int_points(pts)
    try:
        verts, facets, inc = hull(ipts)
    except ValueError:
        continue
    n += 1
    resid = (len(M) == 2 and 0 <= v[1] <= 1)
    bey = [max(v[l] - 1, -v[l], Fr(0)) for l in range(3)]
    axes = [l for l in range(3) if bey[l] > 0]
    if len(M) == 2 and bey[1] > 0:
        axes_rule = [1]
    else:
        axes_rule = axes
    # test every admissible axis (rule axes: theorem's count; others with D_W: 6-direction variant)
    for i in axes:
        dirs = [int_dir(d) for d in directions(s, M, v, i, LAM)]
        ok, m = lights_all(dirs, verts, facets, inc)
        key = (len(M), len(dirs), i in axes_rule)
        st = stats.setdefault(key, [0, 0]); st[0] += 1
        if not ok:
            st[1] += 1
            if len(fails) < 30:
                unl = [tuple(Fr(c, L) for c in verts[k]) for k in range(len(verts)) if not m >> k & 1]
                fails.append((str(s), [tuple(map(str, r)) for r in R], tuple(map(str, v)), i, [tuple(map(str, u)) for u in unl]))
    if rng.random() < EXACT_P:
        sets = maximal_lit_sets(facets, inc)
        I = min_cover(len(verts), sets)
        nexact += 1
        hk = (len(M), resid, pat if False else None, I)
        Ihist[(len(M), resid, I)] = Ihist.get((len(M), resid, I), 0) + 1
        if I >= 7 or (I >= 6 and not resid):
            fails.append(("I-CLAIM", str(s), [tuple(map(str, r)) for r in R], tuple(map(str, v)), I))
print("seed", seed, "lam", LAM, "instances", n, "exact I computed", nexact, "time", round(time.time() - T0, 1))
print("direction tests (|M|, #dirs, rule-axis): [tests, failures]")
for k in sorted(stats): print(" ", k, stats[k])
print("exact I histogram (|M|, residual, I): count")
for k in sorted(Ihist): print(" ", k, Ihist[k])
print("failures:", len(fails))
for f in fails[:30]: print(" ", f)
