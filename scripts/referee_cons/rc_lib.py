# Referee library (written from scratch for REFEREE-CONSOLIDATED). Exact integer arithmetic only.
# Points are integer 3-tuples (callers scale rationals by a common denominator).
from math import gcd
from itertools import combinations


def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def dot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def prim(v):
    g = gcd(gcd(abs(v[0]), abs(v[1])), abs(v[2]))
    return (v[0]//g, v[1]//g, v[2]//g) if g else v


class Hull:
    """Exact hull of a finite 3D integer point set by brute force over triples.
    facets: dict (outward primitive normal) -> offset h, with point index set on it.
    verts: indices of points that are vertices. ok=False if the set is not 3-dimensional."""
    def __init__(self, pts):
        self.pts = pts = list(pts)
        n = len(pts)
        fac = {}
        seen = set()
        self.ok = True
        for i, j, k in combinations(range(n), 3):
            nv = cross(sub(pts[j], pts[i]), sub(pts[k], pts[i]))
            if nv == (0, 0, 0):
                continue
            nv = prim(nv)
            h = dot(nv, pts[i])
            if (nv, h) in seen:
                continue
            seen.add((nv, h)); seen.add(((-nv[0], -nv[1], -nv[2]), -h))
            pos = neg = False
            for p in pts:
                s = dot(nv, p) - h
                if s > 0:
                    pos = True
                elif s < 0:
                    neg = True
                if pos and neg:
                    break
            if pos and neg:
                continue
            if not pos and not neg:
                continue
            if pos:
                nv = (-nv[0], -nv[1], -nv[2]); h = -h
            fac[nv] = h
        if not fac:
            self.ok = False
            self.verts = []
            return
        self.facets = fac
        self.on = {nv: frozenset(q for q in range(n) if dot(nv, pts[q]) == h) for nv, h in fac.items()}
        self.vnorm = {}
        verts = []
        for q in range(n):
            N = [nv for nv in fac if q in self.on[nv]]
            if rank3(N):
                verts.append(q)
                self.vnorm[q] = N
        # duplicates: keep first copy only
        seen = set(); vv = []
        for q in verts:
            if pts[q] in seen:
                continue
            seen.add(pts[q]); vv.append(q)
        self.verts = vv
        if len(fac) < 4:
            self.ok = False

    def contains(self, p):
        return all(dot(nv, p) <= h for nv, h in self.facets.items())

    def interior(self, p):
        return all(dot(nv, p) < h for nv, h in self.facets.items())

    def adjacent(self, u, v):
        c = 0
        for nv, S in self.on.items():
            if u in S and v in S:
                c += 1
                if c >= 2:
                    return True
        return False

    def degree(self, u):
        return sum(1 for v in self.verts if v != u and self.adjacent(u, v))


def rank3(N):
    for a, b in combinations(N, 2):
        c = cross(a, b)
        if c != (0, 0, 0):
            for f in N:
                if dot(c, f) != 0:
                    return True
    return False


def strict_feasible(F):
    """Is there d with d.f < 0 for all f in F?  F must span R^3 (true for vertex normal sets)."""
    F = list(set(F))
    if len(F) == 1:
        return F[0] and (-F[0][0], -F[0][1], -F[0][2])
    rays = []
    for a, b in combinations(F, 2):
        c = cross(a, b)
        if c == (0, 0, 0):
            continue
        for s in (1, -1):
            d = (s*c[0], s*c[1], s*c[2])
            good = True
            for f in F:
                if d[0]*f[0]+d[1]*f[1]+d[2]*f[2] > 0:
                    good = False; break
            if good:
                rays.append(d)
    if not rays:
        return None
    D = (sum(r[0] for r in rays), sum(r[1] for r in rays), sum(r[2] for r in rays))
    for f in F:
        if D[0]*f[0]+D[1]*f[1]+D[2]*f[2] >= 0:
            return None
    return D


class Lighting:
    """Lit sets of vertices of a hull (Lemma 1.8: lighting vertices suffices)."""
    def __init__(self, H):
        self.H = H
        self.V = list(H.verts)
        self.idx = {v: i for i, v in enumerate(self.V)}
        self.N = [H.vnorm[v] for v in self.V]
        self._max = None

    def lit_witness(self, S):
        F = []
        for i in S:
            F.extend(self.N[i])
        return strict_feasible(F)

    def maximal_lit(self):
        if self._max is not None:
            return self._max
        n = len(self.V)
        lits = []
        # DFS over lit sets (hereditary), reuse witness
        stack = [((i,), None) for i in range(n)]
        allsets = []
        while stack:
            S, w = stack.pop()
            allsets.append(S)
            for j in range(S[-1]+1, n):
                ok = None
                if w is not None and all(dot(w, f) < 0 for f in self.N[j]):
                    ok = w
                else:
                    ok = self.lit_witness(S + (j,))
                if ok is not None:
                    stack.append((S + (j,), ok))
        masks = set(sum(1 << i for i in S) for S in allsets)
        mx = [m for m in masks if not any((m | (1 << j)) in masks for j in range(n) if not m >> j & 1)]
        self._max = mx
        self.allmasks = masks
        return mx

    def cover(self, target_mask):
        """least number of lit sets covering target_mask (vertex positions)."""
        mx = [m & target_mask for m in self.maximal_lit()]
        mx = [m for m in set(mx) if m]
        best = [bin(target_mask).count('1')]

        def rec(unc, k):
            if unc == 0:
                if k < best[0]:
                    best[0] = k
                return
            if k + 1 >= best[0]:
                return
            # vertex with fewest options
            bi = None; bo = None
            u = unc
            while u:
                low = u & -u
                opts = [m for m in mx if m & low]
                if bo is None or len(opts) < len(bo):
                    bi, bo = low, opts
                u ^= low
            for m in sorted(bo, key=lambda m: -bin(m & unc).count('1')):
                rec(unc & ~m, k + 1)
        rec(target_mask, 0)
        return best[0]

    def I(self):
        return self.cover((1 << len(self.V)) - 1)

    def tau(self, verts):
        m = 0
        for v in verts:
            m |= 1 << self.idx[v]
        return self.cover(m)

    def colightable(self, a, b):
        return self.lit_witness((self.idx[a], self.idx[b])) is not None


def antipodal_set(pts):
    """pts integer points; True iff pairwise antipodal in conv(pts) (all vertices, no co-lightable pair)."""
    H = Hull(pts)
    if not H.ok or len(H.verts) != len(pts):
        return False, H
    L = Lighting(H)
    for a, b in combinations(range(len(L.V)), 2):
        if L.lit_witness((a, b)) is not None:
            return False, H
    return True, H
