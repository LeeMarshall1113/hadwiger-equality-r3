# Lemma 1.10: exact planar illumination number of convex polygons by brute-force set cover over ALL vertex subsets.
import sys, time, random, os
from itertools import combinations
from fractions import Fraction as Fr

T0 = time.time()
LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
if os.path.exists(os.environ.get('GAMING_FLAG_PATH', '')):
    LIMIT = min(LIMIT, 110.0)


def cr(a, b): return a[0]*b[1]-a[1]*b[0]
def sb(a, b): return (a[0]-b[0], a[1]-b[1])


def hull2(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts
    lo = []; up = []
    for p in pts:
        while len(lo) >= 2 and cr(sb(lo[-1], lo[-2]), sb(p, lo[-2])) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(sb(up[-1], up[-2]), sb(p, up[-2])) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]   # CCW, strictly convex


def feasible(A):
    """exists d with a.d > 0 for all a in A (2D, exact)."""
    rays = []
    for a in A:
        for r in ((-a[1], a[0]), (a[1], -a[0])):
            if all(x[0]*r[0]+x[1]*r[1] >= 0 for x in A):
                rays.append(r)
    cands = list(A) + [(r[0]+s[0], r[1]+s[1]) for r, s in combinations(rays, 2)]
    return any(all(x[0]*d[0]+x[1]*d[1] > 0 for x in A) for d in cands)


def I_poly(V):
    m = len(V)
    cons = []
    for i in range(m):
        u, v, w = V[i-1], V[i], V[(i+1) % m]
        e1 = sb(w, v); e2 = sb(u, v)
        # d in int cone(e1,e2) iff cr(e1,d)>0 and cr(d,e2)>0 ; as linear forms a.d>0
        cons.append([(-e1[1], e1[0]), (e2[1], -e2[0])])
    lit = set()
    for r in range(1, m+1):
        for S in combinations(range(m), r):
            A = [a for i in S for a in cons[i]]
            if feasible(A):
                lit.add(sum(1 << i for i in S))
    full = (1 << m) - 1
    for k in range(1, m+1):
        for C in combinations(lit, k):
            u = 0
            for c in C:
                u |= c
            if u == full:
                return k
        if k >= 5:
            break
    return 99


def is_parallelogram(V):
    return len(V) == 4 and V[0][0]+V[2][0] == V[1][0]+V[3][0] and V[0][1]+V[2][1] == V[1][1]+V[3][1]


def check(V, tag, stats):
    V = hull2(V)
    if len(V) < 3:
        return
    I = I_poly(V)
    par = is_parallelogram(V)
    ok = (I == 4) if par else (I <= 3)
    key = (tag, len(V), I)
    stats[key] = stats.get(key, 0) + 1
    if not ok:
        print('FAIL', tag, V, I, par); sys.stdout.flush()
        stats['FAIL'] = stats.get('FAIL', 0) + 1


random.seed(1125)
stats = {}
# fixed families
check([(0, 0), (1, 0), (0, 1)], 'tri', stats)
check([(0, 0), (1, 0), (1, 1), (0, 1)], 'square', stats)
check([(0, 0), (5, 0), (7, 3), (2, 3)], 'pgram', stats)
check([(0, 0), (4, 0), (3, 2), (1, 2)], 'trapez', stats)
check([(0, 0), (10**6, 0), (10**6+1, 1), (1, 1)], 'thin-pgram', stats)
check([(0, 0), (10**6, 0), (10**6+1, 1), (0, 1)], 'thin-trap', stats)
check([(0, 0), (2, 0), (3, 1), (2, 2), (0, 2), (-1, 1)], 'cs-hex', stats)
check([(0, 0), (2, 0), (4, 1), (5, 3), (3, 4), (1, 4), (-1, 3), (-2, 1)], 'cs-oct?', stats)
n_rand = 0
while time.time() - T0 < LIMIT:
    t = random.random()
    if t < 0.3:
        R = random.choice([3, 5, 20, 1000])
        pts = [(random.randint(-R, R), random.randint(-R, R)) for _ in range(random.randint(3, 9))]
        check(pts, 'rand', stats)
    elif t < 0.45:      # random parallelogram / near parallelogram
        a = (random.randint(-9, 9), random.randint(-9, 9)); b = (random.randint(-9, 9), random.randint(-9, 9))
        o = (0, 0)
        V = [o, a, (a[0]+b[0], a[1]+b[1]), b]
        check(V, 'pgram', stats)
        N = 1000
        V2 = [(x*N, y*N) for x, y in V]
        V2[2] = (V2[2][0]+random.choice([-1, 1]), V2[2][1]+random.choice([-1, 0, 1]))
        check(V2, 'near-pgram', stats)
        # parallelogram plus a point just outside an edge (pentagon, near-degenerate)
        e = random.randrange(4)
        p, q = V2[e], V2[(e+1) % 4]
        mid = ((p[0]+q[0])//2, (p[1]+q[1])//2)
        cx = sum(x for x, _ in V2)//4; cy = sum(y for _, y in V2)//4
        out = (mid[0]+(1 if mid[0] > cx else -1), mid[1]+(1 if mid[1] > cy else -1))
        check(V2[:2] + V2[2:] + [out], 'pgram+bump', stats)
    elif t < 0.6:       # trapezoids (one pair of parallel sides)
        a = random.randint(1, 9); b = random.randint(1, 9); h = random.randint(1, 9)
        s1 = random.randint(-9, 9)
        if a != b:
            check([(0, 0), (a, 0), (s1+b, h), (s1, h)], 'trapez', stats)
    elif t < 0.8:       # centrally symmetric 2j-gons (all opposite sides parallel)
        k = random.randint(2, 5)
        vs = [(random.randint(-6, 6), random.randint(-6, 6)) for _ in range(k)]
        pts = vs + [(-x, -y) for x, y in vs]
        check(pts, 'csym', stats)
    else:               # polygons with some parallel sides: hexagon with 2 parallel pairs
        a = random.randint(1, 6); b = random.randint(1, 6); c = random.randint(1, 6)
        V = [(0, 0), (a, 0), (a+b, c), (a+b, c+random.randint(1, 5)), (b, c+random.randint(1, 5)), (0, random.randint(1, 4))]
        check(V, 'partial-par', stats)
    n_rand += 1
summary = {}
for k, v in stats.items():
    if k == 'FAIL':
        continue
    tag, m, I = k
    summary.setdefault(tag, {}).setdefault((m, I), 0)
    summary[tag][(m, I)] += v
for tag in sorted(summary):
    print(tag, dict(sorted(summary[tag].items())))
print('instances', sum(v for k, v in stats.items() if k != 'FAIL'), 'FAIL', stats.get('FAIL', 0), 'time %.0fs' % (time.time()-T0))
