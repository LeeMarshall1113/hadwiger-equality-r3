"""Referee check of AR-CORE Theorem CORE / Lemmas C7, C6 / Lemma R on random rational polytopes.
Own code, pure Python integers (points scaled to a common denominator). Nothing imported from arcore/.

For each K = conv(X_s u R), R random points of Q=[0,1]^3:
  * exact convex hull (facet planes by brute force over triples), vertices, facet normals per vertex;
  * exact I(K): candidate directions = solutions of u_i.d = u_j.d = u_k.d = -1 over all independent
    triples of facet normals (every maximal lit vertex set is lit by such a vertex of its polyhedron
    {d: u.d <= -1}); min set cover by iterative deepening;
  * the 21 pairs of X_s antipodal in K (general witness test: N_x(K) n -N_y(K) != 0, candidates =
    generators and pairwise plane intersections);
  * the proof's explicit 7 directions (C7 / C6) with lam = LB*(1-1/1000) and LB/2, LB = max over facets of
    the l_inf distance from the missing corner to the facet halfspace (LB <= dist_inf(c, K)), on every vertex.
Also a Lemma R (=>) attack: K with extra points just outside Q must break some pair.
usage: python rc1_exact.py SEED SECONDS
"""
import sys, time, random, itertools
from fractions import Fraction as F
from math import gcd

SEED = int(sys.argv[1]); TLIM = float(sys.argv[2])
rng = random.Random(SEED)
T0 = time.time()

def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def dot(a, b): return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def prim(n):
    g = gcd(gcd(abs(n[0]), abs(n[1])), abs(n[2]))
    return (n[0]//g, n[1]//g, n[2]//g)

def hull(P):
    """P: list of distinct int triples. returns facets {(n,h)} with n.x <= h on P."""
    fac = set(); N = len(P)
    for i, j, k in itertools.combinations(range(N), 3):
        n = cross(sub(P[j], P[i]), sub(P[k], P[i]))
        if n == (0, 0, 0): continue
        h = dot(n, P[i]); pos = neg = False
        for p in P:
            v = dot(n, p) - h
            if v > 0: pos = True
            elif v < 0: neg = True
            if pos and neg: break
        if pos and neg: continue
        if not pos and not neg: continue  # degenerate (all coplanar)
        if pos: n = (-n[0], -n[1], -n[2])
        n = prim(n); fac.add((n, dot(n, P[i])))
    return list(fac)

def rank(vs):
    vs = [v for v in vs if v != (0, 0, 0)]
    if not vs: return 0
    for a, b in itertools.combinations(vs, 2):
        c = cross(a, b)
        if c != (0, 0, 0):
            for w in vs:
                if dot(c, w) != 0: return 3
            r2 = True
    for a, b in itertools.combinations(vs, 2):
        if cross(a, b) != (0, 0, 0): return 2
    return 1

def structure(P):
    fac = hull(P)
    verts = []; ncone = []
    for p in P:
        ns = [n for (n, h) in fac if dot(n, p) == h]
        if ns and rank(ns) == 3:
            verts.append(p); ncone.append(ns)
    return fac, verts, ncone

def lights(d, ns): return all(dot(u, d) < 0 for u in ns)

def det3(a, b, c): return dot(a, cross(b, c))

def illum_number(fac, verts, ncone):
    U = [n for (n, h) in fac]
    nv = len(verts)
    masks = set()
    for a, b, c in itertools.combinations(U, 3):
        D = det3(a, b, c)
        if D == 0: continue
        # d = A^{-1}(-1,-1,-1); A rows a,b,c; A^{-1} = adj/D, adj columns = b x c, c x a, a x b
        bc, ca, ab = cross(b, c), cross(c, a), cross(a, b)
        d = tuple(-(bc[i] + ca[i] + ab[i]) for i in range(3))
        if D < 0: d = (-d[0], -d[1], -d[2])
        m = 0
        for i in range(nv):
            if lights(d, ncone[i]): m |= 1 << i
        if m: masks.add(m)
    masks = list(masks)
    # keep maximal
    masks.sort(key=lambda m: -bin(m).count('1'))
    maxi = []
    for m in masks:
        if not any((m | q) == q for q in maxi): maxi.append(m)
    full = (1 << nv) - 1
    cover_of = [[m for m in maxi if m >> i & 1] for i in range(nv)]
    def dfs(cov, k):
        if cov == full: return True
        if k == 0: return False
        i = 0
        while cov >> i & 1: i += 1
        for m in cover_of[i]:
            if dfs(cov | m, k - 1): return True
        return False
    for k in range(1, 10):
        if dfs(0, k): return k
    return None

def ncone_at(p, fac):
    return [n for (n, h) in fac if dot(n, p) == h]

def antipodal(x, y, fac, verts):
    """exists g != 0 with g.x = max_K g, g.y = min_K g (then automatically g.x > g.y unless g const)."""
    Gx = ncone_at(x, fac); Gy = [(-n[0], -n[1], -n[2]) for n in ncone_at(y, fac)]
    if not Gx or not Gy: return False
    cands = list(Gx) + list(Gy)
    px = [cross(a, b) for a, b in itertools.combinations(Gx, 2)]
    py = [cross(a, b) for a, b in itertools.combinations(Gy, 2)]
    for a in px:
        for b in py:
            c = cross(a, b)
            if c != (0, 0, 0): cands += [c, (-c[0], -c[1], -c[2])]
    for g in cands:
        gx, gy = dot(g, x), dot(g, y)
        if gx <= gy: continue
        if all(gy <= dot(g, w) <= gx for w in verts): return True
    return False

def run():
    stats = dict(n=0, Q=0, I7=0, I8=0, Ibad=0, antibad=0, dirbad=0, dirtests=0, M1=0, M2=0,
                 Rout=0, Routbad=0, maxv=0, minLB=None, sizes={})
    bad = []
    S_CHOICES = [F(0), F(1, 2), F(1), F(1, 3), F(1, 7), F(1, 1000), F(999, 1000), F(2, 3)]
    DELTAS = [F(1, 2), F(1, 10), F(1, 1000)]
    while time.time() - T0 < TLIM:
        s = rng.choice(S_CHOICES)
        X = [(F(0), F(0), F(1)), (F(1), F(0), F(1)), (F(0), F(1), F(1)), (F(1), F(1), F(1)),
             (F(0), s, F(0)), (F(1), F(0), F(0)), (F(1), F(1), F(0))]
        corners = [(F(0), F(0), F(0)), (F(0), F(1), F(0))]
        R = []
        outside_mode = rng.random() < 0.06
        for _ in range(rng.randint(0, 6)):
            t = rng.random(); den = rng.choice([3, 5, 7, 11, 16, 60])
            r = lambda: F(rng.randint(0, den), den)
            if t < 0.15: p = (r(), r(), r())
            elif t < 0.30:
                p = [r(), r(), r()]; p[rng.randrange(3)] = F(rng.randint(0, 1)); p = tuple(p)
            elif t < 0.42:
                p = [F(rng.randint(0, 1)) for _ in range(3)]; p[rng.randrange(3)] = r(); p = tuple(p)
            elif t < 0.85:  # near a corner on the edge E
                c = rng.choice(corners); dl = rng.choice(DELTAS)
                sg = (1, 1 if c[1] == 0 else -1, 1)
                u = [F(rng.randint(0, 8), 8) for _ in range(3)]
                kind = rng.random()
                if kind < 0.25: u[rng.randrange(3)] = F(0)          # on a facet through c
                elif kind < 0.4: u = [F(0), F(0), F(0)]; u[rng.randrange(3)] = F(1)  # on an edge through c
                if max(u) == 0: u[1] = F(1)
                m = max(u); u = [ui / m for ui in u]
                p = tuple(c[i] + sg[i] * dl * u[i] for i in range(3))
            elif t < 0.88:  # a single sharp point near a corner, roughly diagonal
                c = rng.choice(corners); dl = rng.choice(DELTAS)
                sg = (1, 1 if c[1] == 0 else -1, 1)
                u = [F(rng.randint(6, 10), 10) for _ in range(3)]
                p = tuple(c[i] + sg[i] * dl * u[i] for i in range(3))
            elif t < 0.94:  # on E
                p = (F(0), r(), F(0))
            else:
                p = rng.choice(corners)
            R.append(p)
        if outside_mode:
            # one point just outside Q
            q = [F(rng.randint(0, 12), 12) for _ in range(3)]
            i = rng.randrange(3); eps = rng.choice([F(1, 100), F(1, 10), F(1, 3)])
            q[i] = (F(1) + eps) if rng.random() < 0.5 else -eps
            R.append(tuple(q))
        pts = list(dict.fromkeys(X + R))
        L = 1
        for p in pts:
            for c in p: L = L * c.denominator // gcd(L, c.denominator)
        P = [tuple(int(c * L) for c in p) for p in pts]
        XI = P[:7] if len(set(P[:7])) == 7 else None
        fac, verts, ncone = structure(P)
        Xs = [tuple(int(c * L) for c in p) for p in X]
        anti = all(antipodal(x, y, fac, verts) for x, y in itertools.combinations(Xs, 2))
        if outside_mode:
            stats['Rout'] += 1
            if anti: stats['Routbad'] += 1; bad.append(('LemmaR=>', s, R))
            continue
        stats['n'] += 1
        stats['maxv'] = max(stats['maxv'], len(verts))
        I = illum_number(fac, verts, ncone)
        if not anti: stats['antibad'] += 1; bad.append(('anti', s, R))
        cube = [(i, j, k) for i in (0, L) for j in (0, L) for k in (0, L)]
        vset = set(P)
        # cube vertex in K iff it's one of the points (K subset Q, so a cube corner in K is extreme => a point)
        Mi = [c for c in cube if c not in vset]
        if not Mi:
            stats['Q'] += 1
            if I != 8: stats['Ibad'] += 1; bad.append(('I_cube', s, R, I))
            continue
        if I == 7: stats['I7'] += 1
        else: stats['Ibad'] += 1; bad.append(('I', s, R, I))
        # proof directions
        if len(Mi) == 1: stats['M1'] += 1
        else: stats['M2'] += 1
        assert len(Mi) <= 2 and all(c[0] == 0 and c[2] == 0 for c in Mi), (Mi, s)
        LB = None
        for c in Mi:
            best = None
            for (n, h) in fac:
                v = dot(n, c) - h
                if v > 0:
                    val = F(v, (abs(n[0]) + abs(n[1]) + abs(n[2])) * L)
                    if best is None or val > best: best = val
            LB = best if LB is None else min(LB, best)
        if stats['minLB'] is None or LB < stats['minLB']: stats['minLB'] = LB
        for lam in (LB * F(999, 1000), LB / 2, F(1)):
            neg = (lam == 1)
            if not neg: lam = min(lam, F(1, 2))
            q, pn = lam.denominator, lam.numerator
            dirs = []
            for w in cube:
                if w in Mi: continue
                sig = [1 if w[i] == L else -1 for i in range(3)]
                d = [-sig[i] * q for i in range(3)]
                for c in Mi:
                    diff = [i for i in range(3) if w[i] != c[i]]
                    if len(diff) == 1: d[diff[0]] = -sig[diff[0]] * pn
                dirs.append(tuple(d))
            if len(Mi) == 2: dirs.append((1, 0, 1))
            assert len(dirs) == 7
            ok = all(any(lights(d, ncone[i]) for d in dirs) for i in range(len(verts)))
            if neg:
                stats['untilted_fail'] = stats.get('untilted_fail', 0) + (not ok); continue
            stats['dirtests'] += 1
            if not ok: stats['dirbad'] += 1; bad.append(('dirs', s, R, lam))
        k = len(verts); stats['sizes'][k] = stats['sizes'].get(k, 0) + 1
    return stats, bad

if __name__ == '__main__':
    st, bad = run()
    print('seed', SEED, 'time %.0f s' % (time.time() - T0))
    for k, v in st.items(): print(k, v)
    print('bad', len(bad))
    for b in bad[:20]: print(b)
