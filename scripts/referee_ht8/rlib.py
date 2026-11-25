"""Referee library for HT8-PROOF (independent; pure Python, exact integers / Fractions).

Definitions used (straight from the problem statement):
  * d lights vertex v of polytope P  iff  v + eps d in int P for small eps
                                      iff  n . d < 0 for every outer facet normal n at v.
  * a set X of vertices is lit by one direction iff the strict system {n . d < 0 : n facet normal at some x in X}
    is feasible iff (Gordan) 0 is NOT in conv(those normals).
  * v, w antipodal iff on distinct parallel supporting planes iff some f != 0 is maximised over P at v and
    minimised at w (method B, checked against method A = "pair not lit").
Nothing here imports the proof's scripts.
"""
import sys, time, os, itertools
from fractions import Fraction
from math import gcd
sys.dont_write_bytecode = True


def gaming():
    return os.path.exists(os.environ.get('GAMING_FLAG_PATH', ''))


def lcm(a, b):
    return a * b // gcd(a, b)


def to_int(points):
    """affinely rescale rational points to integer points (multiplication by a common denominator)."""
    L = 1
    for p in points:
        for c in p:
            L = lcm(L, Fraction(c).denominator)
    return [tuple(int(Fraction(c) * L) for c in p) for p in points]


def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def det3(a, b, c): return dot(a, cross(b, c))


def prim(v):
    g = 0
    for c in v:
        g = gcd(g, abs(c))
    return tuple(c // g for c in v) if g else v


def hull(P):
    """P: list of distinct int 3-tuples. Returns (facets, isvert) or None if not full-dimensional.
    facets: list of (normal, offset, frozenset of point indices on it), n.x <= offset for all x."""
    n = len(P)
    fac = {}
    for i, j, k in itertools.combinations(range(n), 3):
        nn = cross(sub(P[j], P[i]), sub(P[k], P[i]))
        if nn == (0, 0, 0):
            continue
        nn = prim(nn)
        c = dot(nn, P[i])
        vals = [dot(nn, p) - c for p in P]
        if all(v <= 0 for v in vals):
            pass
        elif all(v >= 0 for v in vals):
            nn = (-nn[0], -nn[1], -nn[2]); c = -c
        else:
            continue
        if nn in fac:
            continue
        on = frozenset(t for t in range(n) if dot(nn, P[t]) == c)
        if len(on) == n:
            return None
        fac[nn] = (nn, c, on)
    facets = list(fac.values())
    if not facets:
        return None
    isvert = []
    for t in range(n):
        ns = [f[0] for f in facets if t in f[2]]
        isvert.append(rank(ns) == 3 and not in_conv_of_others(P, t, facets))
    return facets, isvert


def rank(vs):
    vs = [v for v in vs if v != (0, 0, 0)]
    if not vs:
        return 0
    a = vs[0]
    for b in vs[1:]:
        if cross(a, b) != (0, 0, 0):
            c = cross(a, b)
            for d in vs:
                if dot(c, d) != 0:
                    return 3
            return 2
    return 1


def in_conv_of_others(P, t, facets):
    # a point on >= 3 facets with spanning normals is a vertex unless it duplicates another point (excluded)
    return False


def zero_in_conv(vecs):
    """exact: is 0 in conv(vecs)? (Caratheodory, subsets of size <= 4)."""
    vs = list(dict.fromkeys(vecs))
    if (0, 0, 0) in vs:
        return True
    m = len(vs)
    for i, j in itertools.combinations(range(m), 2):
        if cross(vs[i], vs[j]) == (0, 0, 0) and dot(vs[i], vs[j]) < 0:
            return True
    for i, j, k in itertools.combinations(range(m), 3):
        a, b, c = vs[i], vs[j], vs[k]
        if det3(a, b, c) != 0:
            continue
        rows = [(a[r], b[r], c[r]) for r in range(3)]
        lam = None
        for r1, r2 in ((0, 1), (0, 2), (1, 2)):
            x = cross(rows[r1], rows[r2])
            if x != (0, 0, 0):
                lam = x; break
        if lam is None:
            continue
        # lam must be orthogonal to all rows (rank 2)
        if any(dot(lam, rr) != 0 for rr in rows):
            continue
        if all(l > 0 for l in lam) or all(l < 0 for l in lam):
            return True
    for i, j, k, l in itertools.combinations(range(m), 4):
        a, b, c, d = vs[i], vs[j], vs[k], vs[l]
        lam = (det3(b, c, d), -det3(a, c, d), det3(a, b, d), -det3(a, b, c))
        if all(x > 0 for x in lam) or all(x < 0 for x in lam):
            return True
    return False


class Poly:
    def __init__(self, P):
        self.P = to_int(P)
        h = hull(self.P)
        self.ok = h is not None
        if not self.ok:
            return
        self.facets, self.isvert = h
        self.n = len(self.P)
        self.allvert = all(self.isvert)
        self.normals = [[f[0] for f in self.facets if t in f[2]] for t in range(self.n)]
        self._lit = {}

    def lit(self, mask):
        if mask in self._lit:
            return self._lit[mask]
        ns = []
        for t in range(self.n):
            if mask >> t & 1:
                ns.extend(self.normals[t])
        r = not zero_in_conv(ns)
        self._lit[mask] = r
        return r

    def colight(self):
        n = self.n
        co = [0] * n
        for i, j in itertools.combinations(range(n), 2):
            if self.lit((1 << i) | (1 << j)):
                co[i] |= 1 << j; co[j] |= 1 << i
        self.co = co
        return co

    def antip_B(self, i, j):
        """method B: exists f != 0 with f max at P[i], min at P[j] over the points."""
        v, w = self.P[i], self.P[j]
        G = [sub(v, u) for u in self.P if u != v] + [sub(u, w) for u in self.P if u != w]
        G = list(dict.fromkeys(g for g in G if g != (0, 0, 0)))
        for a, b in itertools.combinations(G, 2):
            f = cross(a, b)
            if f == (0, 0, 0):
                continue
            for s in (1, -1):
                ff = (s * f[0], s * f[1], s * f[2])
                if all(dot(ff, g) >= 0 for g in G):
                    return True
        return False

    def matching_le1(self):
        co = self.co
        edges = [(i, j) for i in range(self.n) for j in range(i + 1, self.n) if co[i] >> j & 1]
        for e, f in itertools.combinations(edges, 2):
            if len({e[0], e[1], f[0], f[1]}) == 4:
                return False
        return True

    def illum(self):
        """exact I = min number of lit sets covering the vertices (all points assumed vertices)."""
        n = self.n
        co = self.co
        full = (1 << n) - 1
        # lit sets are cliques of co; enumerate cliques, test lit
        litsets = []
        def rec(cl, cand):
            litsets.append(cl)
            c = cand
            while c:
                v = (c & -c).bit_length() - 1
                c &= c - 1
                nm = cl | (1 << v)
                if bin(nm).count('1') >= 3 and not self.lit(nm):
                    continue
                rec(nm, c & co[v])
        for v in range(n):
            higher = co[v] & ~((1 << (v + 1)) - 1)
            rec(1 << v, higher)
        litsets = set(litsets)
        INF = 99
        best = [INF] * (1 << n)
        best[0] = 0
        for m in range(1, full + 1):
            low = m & -m
            # choose lit set containing low within m
            b = INF
            for L in litsets:
                if L & low and (L & ~m) == 0:
                    x = best[m & ~L] + 1
                    if x < b:
                        b = x
            best[m] = b
        return best[full]

    def antip_clique(self):
        n = self.n
        full = (1 << n) - 1
        adj = [(full & ~self.co[v]) & ~(1 << v) for v in range(n)]
        best = [0]
        def rec(size, cand):
            if cand == 0:
                best[0] = max(best[0], size); return
            if size + bin(cand).count('1') <= best[0]:
                return
            v = (cand & -cand).bit_length() - 1
            rec(size + 1, cand & adj[v])
            rec(size, cand & ~(1 << v))
        rec(0, full)
        return best[0]

    def prismatoid(self):
        """all vertices on two parallel planes?"""
        P = self.P
        n = self.n
        for f in self.facets:
            nn = f[0]
            vals = set(dot(nn, p) for p in P)
            if len(vals) == 2:
                return True
        # two parallel planes need not be facet planes if one layer is an edge or point; check pair-directions
        for i, j, k in itertools.combinations(range(n), 3):
            nn = cross(sub(P[j], P[i]), sub(P[k], P[i]))
            if nn == (0, 0, 0):
                continue
            if len(set(dot(nn, p) for p in P)) == 2:
                return True
        for (i, j), (k, l) in itertools.combinations(itertools.combinations(range(n), 2), 2):
            nn = cross(sub(P[j], P[i]), sub(P[l], P[k]))
            if nn == (0, 0, 0):
                continue
            if len(set(dot(nn, p) for p in P)) == 2:
                return True
        return False


def antipodal_set(pts):
    """is the finite set pts antipodal (every pair on distinct parallel supporting planes of conv pts)?
    Uses method B on the point set itself (points need not be vertices: a non-vertex fails automatically
    unless the f found is constant... we require f(v) > f(w) strictly)."""
    P = to_int(pts)
    n = len(P)
    for i, j in itertools.combinations(range(n), 2):
        if not _antip_pts(P, i, j):
            return False
    return True


def _antip_pts(P, i, j):
    v, w = P[i], P[j]
    G = [sub(v, u) for u in P] + [sub(u, w) for u in P]
    G = list(dict.fromkeys(g for g in G if g != (0, 0, 0)))
    d = sub(v, w)
    rk = rank(G)
    if rk == 1:
        return all(dot(d, g) >= 0 for g in G)
    if rk == 2:
        m = None
        for a, b in itertools.combinations(G, 2):
            if cross(a, b) != (0, 0, 0):
                m = cross(a, b); break
        for g in G:
            f = cross(m, g)
            for s in (1, -1):
                ff = (s * f[0], s * f[1], s * f[2])
                if dot(ff, d) > 0 and all(dot(ff, h) >= 0 for h in G):
                    return True
        return False
    for a, b in itertools.combinations(G, 2):
        f = cross(a, b)
        if f == (0, 0, 0):
            continue
        for s in (1, -1):
            ff = (s * f[0], s * f[1], s * f[2])
            if dot(ff, d) > 0 and all(dot(ff, g) >= 0 for g in G):
                return True
    # also f could be orthogonal to a single plane only via a constraint normal: covered by cross products
    return False
