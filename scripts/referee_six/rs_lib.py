# Referee library (own code, written from the definition only; nothing imported from the authors' scripts).
# Exact arithmetic: ints or Fractions. Points are 3-tuples.
#
# Definition used: x, y in X are antipodal iff there is g != 0 with g.x >= g.v >= g.y for all v in X and
# g.x > g.y (two DISTINCT parallel planes through x and y with X in the closed slab).
from fractions import Fraction as Fr
from itertools import combinations

def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def add(a, b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2])
def dot(a, b): return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def neg(a): return (-a[0], -a[1], -a[2])
Z3 = (0, 0, 0)

def _ok(g, W, d):
    if dot(g, d) <= 0: return False
    for w in W:
        if dot(g, w) < 0: return False
    return True

def pair_witness(X, x, y):
    """Return g with g.x >= g.v >= g.y for all v in X and g.x > g.y, or None.
    Cone K = {g : g.w >= 0, w in W}. If W spans R^3, K is pointed and its extreme rays are cross products of
    two constraint vectors; if W spans a plane, the extreme rays modulo the lineality line are n x w."""
    d = sub(x, y)
    W = []
    for v in X:
        if v != x: W.append(sub(x, v))
        if v != y: W.append(sub(v, y))
    n = len(W)
    c0 = None
    for a in range(n):
        wa = W[a]
        for b in range(a+1, n):
            c = cross(wa, W[b])
            if c == Z3: continue
            if c0 is None: c0 = c
            if _ok(c, W, d): return c
            c = neg(c)
            if _ok(c, W, d): return c
    if c0 is None:  # rank <= 1 (collinear set)
        return d if _ok(d, W, d) else None
    if all(dot(c0, w) == 0 for w in W):  # rank 2: planar set
        for w in W:
            c = cross(c0, w)
            if c == Z3: continue
            if _ok(c, W, d): return c
            c = neg(c)
            if _ok(c, W, d): return c
    return None

def is_antipodal(X):
    for i in range(len(X)):
        for j in range(i+1, len(X)):
            if pair_witness(X, X[i], X[j]) is None: return False
    return True

def nonantipodal_pairs(X):
    return [(i, j) for i in range(len(X)) for j in range(i+1, len(X)) if pair_witness(X, X[i], X[j]) is None]

# ---------- hull (brute force, exact) ----------
def facets(X):
    """List of (normal, offset, frozenset of indices on the plane) with normal.v <= offset for all v (outer)."""
    out = {}
    m = len(X)
    for i, j, k in combinations(range(m), 3):
        nrm = cross(sub(X[j], X[i]), sub(X[k], X[i]))
        if nrm == Z3: continue
        off = dot(nrm, X[i])
        vals = [dot(nrm, v) - off for v in X]
        if all(t <= 0 for t in vals): pass
        elif all(t >= 0 for t in vals): nrm = neg(nrm); off = -off; vals = [-t for t in vals]
        else: continue
        on = frozenset(t for t in range(m) if vals[t] == 0)
        out[on] = (nrm, off, on)
    return list(out.values())

def is_3d(X):
    for i, j, k, l in combinations(range(len(X)), 4):
        if dot(cross(sub(X[j], X[i]), sub(X[k], X[i])), sub(X[l], X[i])) != 0: return True
    return False

def hull_graph(X):
    F = facets(X)
    m = len(X)
    cnt = {}
    for (_, _, on) in F:
        for a, b in combinations(sorted(on), 2):
            cnt[(a, b)] = cnt.get((a, b), 0) + 1
    E = set(p for p, c in cnt.items() if c >= 2)
    adj = {i: set() for i in range(m)}
    for a, b in E: adj[a].add(b); adj[b].add(a)
    verts = set(i for (_, _, on) in F for i in on)
    return F, E, adj, verts

def all_vertices(X):
    """every point is an extreme point: not in conv of the others (checked via facets of the others + on-face test)"""
    F, E, adj, verts = hull_graph(X)
    # a point lying on a facet but in the relative interior of a face is not a vertex; test extremality directly:
    for i in range(len(X)):
        Y = [X[j] for j in range(len(X)) if j != i]
        if in_hull(X[i], Y): return False
    return True

def in_hull(p, Y):
    """p in conv Y (Y 3-dim or not): exact via facets of conv(Y) if 3-dim, else via planar test."""
    if is_3d(Y):
        for (nrm, off, on) in facets(Y):
            if dot(nrm, p) > off: return False
        return True
    # lower-dimensional: p in conv Y iff conv(Y + p) has the same affine hull and p not extreme; use LP-free trick:
    # perturbation-free method: check p is a convex combination via Caratheodory over triples/pairs/singles.
    for r in (1, 2, 3):
        for T in combinations(Y, r):
            if _in_simplex(p, T): return True
    return False

def _in_simplex(p, T):
    if len(T) == 1: return p == T[0]
    if len(T) == 2:
        a, b = T; d = sub(b, a); q = sub(p, a)
        if cross(d, q) != Z3: return False
        dd = dot(d, d)
        if dd == 0: return p == a
        t = Fr(dot(q, d), dd)
        return 0 <= t <= 1
    a, b, c = T
    u = sub(b, a); v = sub(c, a); w = sub(p, a)
    nrm = cross(u, v)
    if nrm == Z3 or dot(nrm, w) != 0: return False
    nn = dot(nrm, nrm)
    s = Fr(dot(cross(w, v), nrm), nn); t = Fr(dot(cross(u, w), nrm), nn)
    return s >= 0 and t >= 0 and s + t <= 1

# ---------- structure tests ----------
def is_3plus3(X):
    """X (6 points) lies on two distinct parallel planes with three points each. Returns the partition or None."""
    idx = range(6)
    for A in combinations(idx, 3):
        if 0 not in A: continue
        B = [i for i in idx if i not in A]
        nA = cross(sub(X[A[1]], X[A[0]]), sub(X[A[2]], X[A[0]]))
        if nA == Z3: continue
        hb = [dot(nA, X[b]) for b in B]
        ha = dot(nA, X[A[0]])
        if hb[0] == hb[1] == hb[2] and hb[0] != ha: return (A, tuple(B))
    return None

def solve3(M_cols, rhs):
    """solve [c0 c1 c2] y = rhs exactly (columns given); returns tuple of Fractions or None if singular"""
    c0, c1, c2 = M_cols
    det = dot(c0, cross(c1, c2))
    if det == 0: return None
    y0 = Fr(dot(rhs, cross(c1, c2)), det)
    y1 = Fr(dot(c0, cross(rhs, c2)), det)
    y2 = Fr(dot(c0, cross(c1, rhs)), det)
    return (y0, y1, y2)

def deg3_check(X, adj):
    """For every degree-3 vertex q: DEG3 (all points in the parallelepiped) and DEG3+ (y_i + y_j >= 1 for points
    other than q and its neighbours). Returns list of failures (empty = fine) and number of degree-3 vertices."""
    fails = []; nd3 = 0
    for q in range(len(X)):
        if len(adj[q]) != 3: continue
        nd3 += 1
        r, s, t = sorted(adj[q])
        cols = (sub(X[r], X[q]), sub(X[s], X[q]), sub(X[t], X[q]))
        for v in range(len(X)):
            y = solve3(cols, sub(X[v], X[q]))
            if y is None: fails.append(('singular', q)); continue
            if not all(0 <= c <= 1 for c in y): fails.append(('DEG3', q, v, y))
            if v not in (q, r, s, t):
                if not (y[0]+y[1] >= 1 and y[0]+y[2] >= 1 and y[1]+y[2] >= 1): fails.append(('DEG3+', q, v, y))
    return fails, nd3

def is_Xs(X):
    """7 points: affinely the cube with two adjacent vertices replaced by one point of their edge.
    Test: a parallelogram F of 4 points, the other 3 = {a1, a2, a3} with a1 - h, a2 - h the endpoints of an edge
    of F and a3 - h on the opposite closed edge, for some translation h not parallel to F."""
    m = len(X)
    for Fi in combinations(range(m), 4):
        P4 = [X[i] for i in Fi]
        # find parallelogram labelling q0, q1, q3, q2 with q0 + q3 = q1 + q2 (q0,q3 opposite)
        par = None
        for (i0, i3) in ((0, 1), (0, 2), (0, 3)):
            o = [k for k in range(4) if k not in (i0, i3)]
            if add(P4[i0], P4[i3]) == add(P4[o[0]], P4[o[1]]):
                par = (P4[i0], P4[o[0]], P4[i3], P4[o[1]])  # cyclic order
        if par is None: continue
        nrm = cross(sub(par[1], par[0]), sub(par[3], par[0]))
        if nrm == Z3: continue
        A = [X[i] for i in range(m) if i not in Fi]
        edges = [(par[k], par[(k+1) % 4]) for k in range(4)]
        for k in range(4):
            c1, c2 = edges[k]
            e1, e2 = edges[(k+2) % 4]  # opposite edge
            for a1 in A:
                for a2 in A:
                    if a1 == a2: continue
                    if sub(a2, a1) != sub(c2, c1): continue
                    h = sub(a1, c1)
                    if dot(nrm, h) == 0: continue
                    a3 = [a for a in A if a != a1 and a != a2][0]
                    if _in_simplex(sub(a3, h), (e1, e2)): return True
    return False

def is_parallelepiped(X):
    if len(X) != 8: return False
    S = set(X)
    p = X[0]
    others = X[1:]
    for u, v, w in combinations(others, 3):
        du, dv, dw = sub(u, p), sub(v, p), sub(w, p)
        if dot(du, cross(dv, dw)) == 0: continue
        pts = set()
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1):
                    pts.add((p[0]+a*du[0]+b*dv[0]+c*dw[0], p[1]+a*du[1]+b*dv[1]+c*dw[1], p[2]+a*du[2]+b*dv[2]+c*dw[2]))
        if pts == S: return True
    return False

def opposite_parallel_facets_octa(X, adj):
    """X simplicial octahedron (4-regular). Returns True if some facet and its opposite facet are parallel."""
    F = facets(X)
    tri = [on for (_, _, on) in F]
    allv = frozenset(range(len(X)))
    nrm = {on: n for (n, _, on) in F}
    for on in tri:
        op = allv - on
        if op in nrm and cross(nrm[on], nrm[op]) == Z3: return True
    return False
