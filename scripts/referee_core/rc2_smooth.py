"""Non-polytopal attack (floating point, approximate): K = (conv X_s + r B) n [0,1]^3.
Samples boundary points densely (random rays from the centre, rays aimed at the missing corners, points along
cube edges and facet lines where they leave A = conv X_s + rB), builds the normal cone at each sample
(active cube facets + the unique normal of A), and tests the proof's 7 directions (C7/C6, lam < dist_inf(c,K)).
Also records how often the untilted directions (lam = 1) fail, to show the tilt is exercised.
usage: python rc2_smooth.py SEED SECONDS
"""
import sys, time, random, math, itertools
from fractions import Fraction as F
SEED = int(sys.argv[1]); TLIM = float(sys.argv[2])
rng = random.Random(SEED); T0 = time.time()

def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def dot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def add(a, b, t=1.0): return (a[0]+t*b[0], a[1]+t*b[1], a[2]+t*b[2])

def nearest(p, X):
    best = None; bq = None
    for k in (1, 2, 3):
        for S in itertools.combinations(X, k):
            if k == 1: q = S[0]
            elif k == 2:
                a, b = S; ab = sub(b, a); t = dot(sub(p, a), ab) / dot(ab, ab)
                if t < 0 or t > 1: continue
                q = add(a, ab, t)
            else:
                a, b, c = S; u = sub(b, a); v = sub(c, a); w = sub(p, a)
                uu, uv, vv, wu, wv = dot(u, u), dot(u, v), dot(v, v), dot(w, u), dot(w, v)
                D = uu*vv - uv*uv
                if abs(D) < 1e-14: continue
                al = (wu*vv - wv*uv)/D; be = (wv*uu - wu*uv)/D
                if al < 0 or be < 0 or al + be > 1: continue
                q = (a[0]+al*u[0]+be*v[0], a[1]+al*u[1]+be*v[1], a[2]+al*u[2]+be*v[2])
            d = sub(p, q); dd = dot(d, d)
            if best is None or dd < best: best = dd; bq = q
    return math.sqrt(best), bq

class Body:
    def __init__(self, s, r):
        self.X = [(0.,0.,1.),(1.,0.,1.),(0.,1.,1.),(1.,1.,1.),(0.,s,0.),(1.,0.,0.),(1.,1.,0.)]
        # facets of conv X_s (exact, then float)
        sys.argv = ['x', '0', '0']
        import rc1_exact as R
        Fs = F(s).limit_denominator(10**6); L = Fs.denominator
        XI = [(0,0,L),(L,0,L),(0,L,L),(L,L,L),(0,Fs.numerator,0),(L,0,0),(L,L,0)]
        self.fac = [((n[0], n[1], n[2]), h / L) for (n, h) in R.hull(XI)]
        self.r = r
    def inC(self, p): return all(dot(n, p) <= h + 1e-12 for (n, h) in self.fac)
    def dist(self, p):
        if self.inC(p): return 0.0, p
        return nearest(p, self.X)
    def inK(self, p):
        if min(p) < 0 or max(p) > 1: return False
        return self.dist(p)[0] <= self.r
    def cone(self, p, tol=1e-9):
        gens = []
        for i in range(3):
            if p[i] < tol: gens.append(tuple(-1.0 if j == i else 0.0 for j in range(3)))
            if p[i] > 1 - tol: gens.append(tuple(1.0 if j == i else 0.0 for j in range(3)))
        dd, q = self.dist(p)
        if dd > self.r - 1e-7:
            n = sub(p, q); l = math.sqrt(dot(n, n)); gens.append((n[0]/l, n[1]/l, n[2]/l))
        return gens

def clip(p): return tuple(min(1.0, max(0.0, x)) for x in p)

def boundary_on_segment(B, a, b, it=44):
    """a in K, b not (or end); return boundary point on [a, b] by bisection."""
    lo, hi = 0.0, 1.0
    for _ in range(it):
        m = (lo + hi) / 2
        if B.inK(add(a, sub(b, a), m)): lo = m
        else: hi = m
    return add(a, sub(b, a), lo)

def proof_dirs(M, lam):
    cube = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    dirs = []
    for w in cube:
        if w in M: continue
        sig = [1 if w[i] == 1 else -1 for i in range(3)]
        d = [-float(sig[i]) for i in range(3)]
        for c in M:
            diff = [i for i in range(3) if w[i] != c[i]]
            if len(diff) == 1: d[diff[0]] = -sig[diff[0]] * lam
        dirs.append(tuple(d))
    if len(M) == 2: dirs.append((1.0, 0.0, 1.0))
    return dirs

def margin(dirs, gens):
    return max(min(-dot(d, n) for n in gens) for d in dirs)

st = dict(bodies=0, pts=0, fail=0, minmargin=1e9, untilted_fail=0, kinds={})
bad = []
configs = [(s, r) for s in (0.0, 0.5, 0.25, 0.1, 0.9) for r in (0.01, 0.03, 0.08, 0.15)]
rng.shuffle(configs)
ci = 0
while time.time() - T0 < TLIM and ci < len(configs):
    s, r = configs[ci]; ci += 1
    B = Body(s, r)
    M = []
    for c in ((0, 0, 0), (0, 1, 0)):
        dc = B.dist(tuple(float(x) for x in c))[0]
        if dc > r * 1.05: M.append(c)
        elif dc >= r * 0.95: M = None; break
    if M is None or not M: continue
    dlb = min((B.dist(tuple(float(x) for x in c))[0] - r) / math.sqrt(3) for c in M)
    lams = [0.9 * min(dlb, 0.9), 0.3 * min(dlb, 0.9)]
    st['bodies'] += 1
    o = (0.5, 0.5, 0.5)
    pts = []
    budget = T0 + TLIM
    tb = time.time() + (TLIM - (time.time() - T0)) / max(1, len(configs) - ci + 1)
    while time.time() < min(tb, budget):
        k = rng.random()
        if k < 0.35:   # random ray
            u = [rng.gauss(0, 1) for _ in range(3)]; l = math.sqrt(dot(u, u))
            far = add(o, (u[0]/l, u[1]/l, u[2]/l), 2.0); kind = 'ray'
        elif k < 0.75:  # aimed near a missing corner
            c = rng.choice(M); e = 10 ** rng.uniform(-3, -0.5)
            far = tuple(float(c[i]) + rng.uniform(-e, e) for i in range(3)); kind = 'corner'
            far = add(o, sub(far, o), 1.5)
        else:          # along a cube edge or facet line, from a point of X_s outward
            a = rng.choice(B.X)
            i = rng.randrange(3); j = (i + rng.choice((1, 2))) % 3
            b = list(a); b[i] = 1.0 - a[i] if a[i] in (0.0, 1.0) else 0.0
            if rng.random() < 0.5: b[j] = rng.uniform(0, 1) if a[j] in (0.0, 1.0) else b[j]
            b = tuple(b)
            if B.inK(b): continue
            p = boundary_on_segment(B, a, b); kind = 'edge/facet'
            pts.append((p, kind)); continue
        p = boundary_on_segment(B, o, far); pts.append((p, kind))
    for (p, kind) in pts:
        gens = B.cone(p)
        if not gens: continue
        st['pts'] += 1; st['kinds'][kind] = st['kinds'].get(kind, 0) + 1
        for lam in lams:
            mg = margin(proof_dirs(M, lam), gens)
            st['minmargin'] = min(st['minmargin'], mg)
            if mg <= 1e-9:
                st['fail'] += 1; bad.append((s, r, lam, p, gens))
        if margin(proof_dirs(M, 1.0), gens) <= 1e-9: st['untilted_fail'] += 1
    print('body s=%g r=%g M=%s dlb=%.4f samples=%d' % (s, r, M, dlb, len(pts)), flush=True)
print('time %.0f s' % (time.time() - T0))
for k, v in st.items(): print(k, v)
for b in bad[:10]: print(b)
