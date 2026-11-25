# Referee library (independent of arescape/, argen/): exact 3D hull and illumination number.
# Pure Python integers / Fractions.
from fractions import Fraction as Fr
from math import gcd
from itertools import combinations


def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def dot(a, b): return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def neg(a): return (-a[0], -a[1], -a[2])


def prim(a):
    g = gcd(gcd(abs(a[0]), abs(a[1])), abs(a[2]))
    return (a[0]//g, a[1]//g, a[2]//g) if g else a


def to_int_points(pts):
    """Scale rational points to integer points (illumination is scale invariant)."""
    L = 1
    for p in pts:
        for c in p:
            c = Fr(c)
            L = L * c.denominator // gcd(L, c.denominator)
    return [tuple(int(Fr(c) * L) for c in p) for p in pts], L


def int_dir(d):
    """Rational direction -> primitive integer vector (same direction)."""
    L = 1
    for c in d:
        c = Fr(c); L = L * c.denominator // gcd(L, c.denominator)
    return prim(tuple(int(Fr(c) * L) for c in d))


def hull(ipts):
    """ipts: integer points. Returns (verts, facets, inc) with facets = list of (n, h) outward
    primitive normals n.x <= h; inc[v] = list of facet indices containing vertex v."""
    pts = list(dict.fromkeys(ipts))
    n = len(pts)
    planes = {}
    for i, j, k in combinations(range(n), 3):
        nn = cross(sub(pts[j], pts[i]), sub(pts[k], pts[i]))
        if nn == (0, 0, 0):
            continue
        nn = prim(nn)
        h = dot(nn, pts[i])
        pos = neg_ = False
        for p in pts:
            t = dot(nn, p) - h
            if t > 0: pos = True
            elif t < 0: neg_ = True
            if pos and neg_: break
        if pos and neg_:
            continue
        if not pos and not neg_:
            raise ValueError("flat")
        if pos:
            nn = neg(nn); h = -h
        planes[nn] = h
    facets = list(planes.items())
    verts = []
    inc = []
    for p in pts:
        fs = [fi for fi, (nn, h) in enumerate(facets) if dot(nn, p) == h]
        # vertex iff normals of incident facets have rank 3
        rank3 = False
        for a, b, c in combinations(fs, 3):
            if dot(cross(facets[a][0], facets[b][0]), facets[c][0]) != 0:
                rank3 = True; break
        if rank3:
            verts.append(p); inc.append(fs)
    return verts, facets, inc


def lit_vertices(d, facets, inc):
    sg = [dot(d, nn) < 0 for nn, h in facets]
    m = 0
    for vi, fs in enumerate(inc):
        if all(sg[f] for f in fs):
            m |= 1 << vi
    return m


def _angkey(x, y):
    # half-plane index then for sorting via cross product; use exact comparator via Fractions of atan2 order
    return (0 if (y > 0 or (y == 0 and x > 0)) else 1)


def cell_points(facets):
    """One interior point of every open cell of the central arrangement {n.d = 0}."""
    normals = list(dict.fromkeys(prim(nn) if nn[0] > 0 or (nn[0] == 0 and (nn[1] > 0 or (nn[1] == 0 and nn[2] > 0))) else prim(neg(nn)) for nn, h in facets))
    lines = {}
    for a, b in combinations(range(len(normals)), 2):
        u = cross(normals[a], normals[b])
        if u == (0, 0, 0):
            continue
        u = prim(u)
        if u[0] < 0 or (u[0] == 0 and (u[1] < 0 or (u[1] == 0 and u[2] < 0))):
            u = neg(u)
        lines[u] = True
    out = []
    for u0 in lines:
        thru = [nn for nn in normals if dot(nn, u0) == 0]
        e1 = thru[0]
        e2 = cross(u0, e1)
        rays = []
        for nn in thru:
            t = cross(u0, nn)  # in u0-perp, orthogonal to nn
            for r in (t, neg(t)):
                rays.append((dot(r, e1), dot(r, e2), r))
        # sort by angle exactly
        from functools import cmp_to_key
        def cmp(A, B):
            ha, hb = _angkey(A[0], A[1]), _angkey(B[0], B[1])
            if ha != hb: return ha - hb
            c = A[0]*B[1] - A[1]*B[0]
            return -1 if c > 0 else (1 if c < 0 else 0)
        rays.sort(key=cmp_to_key(cmp))
        # dedupe parallel same-direction rays
        ded = []
        for R in rays:
            if ded and ded[-1][0]*R[1] - ded[-1][1]*R[0] == 0 and ded[-1][0]*R[0] + ded[-1][1]*R[1] > 0:
                continue
            ded.append(R)
        if len(ded) > 1 and ded[0][0]*ded[-1][1] - ded[0][1]*ded[-1][0] == 0 and ded[0][0]*ded[-1][0] + ded[0][1]*ded[-1][1] > 0:
            ded.pop()
        m = len(ded)
        for k in range(m):
            r1 = ded[k][2]; r2 = ded[(k+1) % m][2]
            # normalise lengths roughly is not needed: any positive combination is inside the sector (angle < pi)
            w = (r1[0]+r2[0], r1[1]+r2[1], r1[2]+r2[2])
            for u in (u0, neg(u0)):
                # K large so other planes take sign of u
                K = 1
                for nn in normals:
                    du = dot(nn, u)
                    if du != 0:
                        q = abs(dot(nn, w)) // abs(du) + 1
                        if q > K: K = q
                d = (K*u[0]+w[0], K*u[1]+w[1], K*u[2]+w[2])
                out.append(d)
    return out


def maximal_lit_sets(facets, inc):
    sets = set()
    for d in cell_points(facets):
        m = lit_vertices(d, facets, inc)
        if m: sets.add(m)
    sets = sorted(sets, key=lambda x: -bin(x).count("1"))
    mx = []
    for s in sets:
        if not any((s | t) == t for t in mx):
            mx.append(s)
    return mx


def min_cover(nv, sets, cap=9):
    full = (1 << nv) - 1
    best = [cap + 1]
    bysize = {}
    for i in range(nv):
        bysize[i] = [s for s in sets if s >> i & 1]

    def rec(cov, k):
        if cov == full:
            if k < best[0]: best[0] = k
            return
        if k + 1 >= best[0]:
            return
        # lowest uncovered vertex with fewest options
        unc = full & ~cov
        bi = None; bl = None
        x = unc
        while x:
            i = (x & -x).bit_length() - 1
            l = len(bysize[i])
            if bl is None or l < bl: bi, bl = i, l
            x &= x - 1
        for s in bysize[bi]:
            rec(cov | s, k + 1)
    rec(0, 0)
    return best[0]


def illum(ipts):
    verts, facets, inc = hull(ipts)
    sets = maximal_lit_sets(facets, inc)
    return min_cover(len(verts), sets), verts, facets, inc


def lights_all(dirs, verts, facets, inc):
    m = 0
    for d in dirs:
        m |= lit_vertices(d, facets, inc)
    return m == (1 << len(verts)) - 1, m
