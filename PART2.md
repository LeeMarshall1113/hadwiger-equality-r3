# Part II. Polytopes with at least four vertices of a circumscribed parallelepiped

Lee Marshall

Draft v0.2, 25 November 2026. AI-assisted; checked by independent AI referee passes with their own exact computations;
not yet read by a human expert. A working draft: it will be revised.

This part continues the note "The equality case of Hadwiger's covering problem in R^3 for bodies with seven antipodal
points" (NOTE.md, called Part I below). Results of Part I are cited by their numbers there (Lemma 2.4, Fact 4.2,
Theorem 4.5, ...) and are not re-proved. Sections, lemmas and theorems of this part are numbered from 9 on, so that
every number refers to exactly one statement. Notation is plain text as in Part I. No step is known to be incomplete (see Section 16.3).

---------------------------------------------------------------------------------------------------

## 9. Introduction

### 9.1 Results

Let K be a convex body in R^3 and P a parallelepiped. We say that P is *circumscribed* about K if K is contained in P
and K meets each of the six facets of P. A *full-length chord of K in an edge direction of P* is a segment contained in
K that is a translate of an edge of P. After an affine map taking P to the unit cube Q = [0,1]^3, we label the vertices
of Q by bit strings (101 = (1,0,1)); the symmetries of Q act on sets of vertices, and "two opposite parallel edges of
P" means, after the map and a symmetry, the vertex set {000, 001, 110, 111}: the two edges [000, 001] and [110, 111]
are parallel to e3 and do not lie on a common facet. We call such a vertex set *of orbit-5 type* (the numbering of
orbits is in Section 10.2). The two edge directions of P transverse to these two edges are e1 and e2.

**Theorem 9.1 (FOUR).** Let K be a convex 3-polytope and P a parallelepiped containing K and touching K on all six
facets, such that at least four vertices of P belong to K. Let C be the set of vertices of P in K. Assume the side
condition: either the set C of vertices of P in K is not of orbit-5 type (two opposite parallel edges of P, i.e.
C = {000, 001, 110, 111} up to symmetry), or K contains full-length chords in the two edge directions transverse to
those two edges (this holds whenever P is a minimal-volume circumscribed parallelepiped, even to first order). Then
I(K) <= 7, unless K = P (where I = 8). For |C| >= 5 the same holds for every convex body K.

The refined form (Theorem 15.1) gives the value or the bound orbit by orbit: I(K) = 8 only for K = P; I(K) = 7 when
|C| = 7, and when |C| = 6 with the two missing vertices adjacent and K meeting the edge joining them; I(K) <= 7 in the
four orbits called claw, 3, 4 and tetrahedral below; and I(K) <= 6 in all other cases with |C| >= 4.

The parenthetical claim of the side condition is Theorem 14.3 and Corollary 14.4: a parallelepiped of minimal volume
among those containing K, and more generally one that is minimal to first order, has a full-length chord of K in each of
its three edge directions (condition (P)).

**Corollary 9.2.** With the theorem I(K) <= 8 of Aiger, Har-Peled and Zuzic [AHZ26] (arXiv:2611.32334): the equality
case of the illumination conjecture in R^3 holds for every polytope whose minimal-volume circumscribed parallelepiped
has at least four of its vertices in the polytope. What remains open is the case of at most three such vertices (and
the passage from polytopes to general convex bodies in the cases |C| = 4).

For such a polytope Theorem 9.1 in fact gives I(K) <= 7 directly unless K is a parallelepiped; the role of [AHZ26] is
to place this class inside the reduction of Part I (Theorem 4.7): the equality case (EC) of Part I is now open only for
bodies whose minimal-volume circumscribed parallelepipeds all have at most three vertices in K, apart from the passage
from polytopes to convex bodies for |C| = 4 (Section 17).

**Example 9.3 (the side condition cannot be dropped).** Let B = conv((0,0), (9/10,3/10), (1,1), (1/10,7/10)) and
K = B x [0,1]. Then K is contained in Q, touches all six facets of Q, its set of vertices of Q is C = {000, 001, 110,
111} (orbit-5 type), and I(K) = 8. K is itself a parallelepiped, different from the cube; it has no full-length chord in
the directions e1 or e2. The verification is in Section 15.3.

So in the orbit-5 case the statement "I(K) <= 7 unless K = P" fails without the side condition. Whether "I(K) <= 7
unless K is a parallelepiped" holds there without the side condition is not proved here.

### 9.2 Method and organisation

After an affine map, P = Q. For each of the 14 orbits of vertex sets C with |C| >= 4 we give explicit directions,
depending on K only through a few numerical margins, and a complete proof that they illuminate K. For |C| >= 5 the
proofs are pointwise on bd K and work for every convex body in Q with the given vertex set; for |C| = 4 they light the
vertices of a polytope, with margins taken over its finitely many vertices.

Section 10 fixes notation and lists the 22 orbits. Section 11 collects the tools (tangent cones, tilted directions,
and Lemmas BACK, CC, PF). Section 12 treats |C| >= 5 (convex bodies), Section 13 the six orbits with |C| = 4
(polytopes). Section 14 proves Theorem MB (uniqueness of the minimal parallelepiped of conv X_s) and the
characterisation of first-order minimality by condition (P). Section 15 assembles Theorem 9.1 and Corollary 9.2 and
verifies Example 9.3. Section 16 lists the referee's computations (evidence, not proof); Section 17 lists what remains
open.

---------------------------------------------------------------------------------------------------

## 10. Notation and the 22 corner orbits

### 10.1 Notation

Q = [0,1]^3. Vertices of Q (*corners*) are written as bit strings, 101 = (1,0,1). For a corner w, sig_w = 2w - 1 in
{+-1}^3 and O_w = N_w(Q) = {n : sig_w,i n_i >= 0 for i = 1, 2, 3} (a closed octant); F_Q(n) = {w} if and only if n is
in int O_w. For a face F of Q, N(F) is the intersection of the O_w over the vertices w of F, and N_p(Q) = N(F) for p in
relint F (Part I, Section 4). Coordinates are written x, y, z or 1, 2, 3; e1, e2, e3 are the unit vectors. The edge
graph of Q is the graph of its edges; the distance of two corners is the number of coordinates in which they differ.
For a point c and a compact set K, dist(c, K) = min over x in K of |x - c|_inf; for a corner c not in K, dist(c, K) > 0.
For p in Q and a corner c, |p - c|_inf = max_i |p_i - c_i|.

For a convex body K contained in Q: C = V(Q) n K (the *present* corners) and M = V(Q) \ C (the *missing* corners).

The 48 symmetries of Q are the maps permuting the coordinates and replacing some coordinates x_i by 1 - x_i. A
symmetry maps convex bodies in Q to convex bodies in Q, present corners to present corners, chords [q, q + e_i] in K to
chords [q', q' + e_j] in the image, and preserves I and nu; its linear part acts on directions and on normals. When a
proof is stated for one representative of an orbit, it applies to every member of the orbit through such a map, and
when we say that a case follows "by the symmetry sigma" we name sigma and its action, and the argument is the same
argument applied to sigma(K), followed by the linear part of sigma (an involution in every case used).

Lighting, normal cones, tangent cones and antipodality are as in Part I, Section 2. A *direction lights a vertex w by
tilting* in the following sense.

**Lemma 10.0 (corner directions).** If every coordinate of D is non-zero with the sign of -sig_w, then D.n < 0 for
every n in O_w \ {0}.

*Proof.* n_i = sig_w,i |n_i| and D_i = -sig_w,i |D_i|, so D.n = -sum_i |D_i| |n_i| < 0. []

For a present corner w, a set J of coordinates and 0 < lam < 1, the *J-tilted direction* D(w, J) is -sig_w with the
coordinates in J multiplied by lam. By Lemma 10.0 it satisfies D.n < 0 on O_w \ {0}.

### 10.2 The 22 orbits

**Lemma 10.1.** Under the 48 symmetries the 256 subsets C of V(Q) fall into 22 orbits, with the representatives and
sizes of Table 10.2. For |C| = 4 the six orbits are distinguished by the graph induced on C by the edge graph of Q: a
4-cycle (orbit 1, facet), a star with three edges (orbit 2, claw), a path with three edges (orbit 3), a path with two
edges plus an isolated vertex (orbit 4), two disjoint edges (orbit 5), no edge (orbit 6, tetrahedral).

*Proof.* The edge graph of Q is bipartite with classes E = {000, 011, 101, 110} and O = {100, 010, 001, 111}; each
corner is adjacent to the three corners of the other class other than its antipode. Sets of size k and 8 - k are
exchanged by complementation, which commutes with the symmetries; so we classify sets S with |S| <= 4 (applied to C for
|C| <= 4 and to M for |C| >= 4).
|S| = 1: one orbit (8 sets). |S| = 2: by the distance 1, 2 or 3 of the two corners (12, 12, 4 sets); each class is one
orbit, since the symmetries are transitive on edges, on facet diagonals and on space diagonals.
|S| = 3: if S contains an edge {u, v}, the third corner w has distances (1, 2), (2, 1), (2, 3) or (3, 2) from (u, v);
the first two give a path of two edges (8 middle corners times 3 pairs of neighbours = 24 sets), the last two an edge
plus the antipode of one of its ends (12 edges times 2 = 24 sets). If S contains no edge, its distances are 2 or 3, and
a distance 3 pair {u, -u} leaves no third corner at distance >= 2 from both (the distances to u and -u add to 3); so S
consists of three corners of one class (2 times 4 = 8 sets). The stabiliser of a corner acts as all permutations of
its three neighbours, and reflections exchange the ends of an edge, so each class is one orbit. 24 + 24 + 8 = 56.
|S| = 4: let S have k corners in E. k = 0 or 4: one class, no edges (2 sets, exchanged by x -> 1 - x). k = 1 or 3, say
three corners of one class omitting e0 and one corner o of the other: o is adjacent to the three if o = -e0 (a claw;
4 + 4 = 8 sets, one per centre), and otherwise to exactly two of them, the third being -o (a path of two edges centred
at o plus the antipode of o; 12 + 12 = 24 sets, determined by the centre and an unordered pair of its neighbours).
k = 2: two corners e1, e2 of E and o1, o2 of O; there are 4 - (number of antipodal pairs (o_i, e_j)) edges. Both o_i
antipodal to the e_j: two disjoint edges, the pair {e1, e2} determining S (6 sets, the pairs of opposite parallel
edges); exactly one antipodal pair: a path with three edges (6 times 4 = 24 sets, determined by the middle edge and the
choice of which end gets which of the two remaining directions; the two choices are exchanged by the symmetry
exchanging those two coordinates); none: a 4-cycle, i.e. a facet (6 sets). 2 + 8 + 24 + 6 + 24 + 6 = 70. In each case
the description determines S up to symmetry, as indicated. []

Table 10.2. The 22 orbits of corner sets C. "Bound" is the upper bound for I(K) proved below for convex bodies K in Q
(column "class": every convex body, or polytopes) with exactly the corner set C (and, where stated, a further
condition); "= v" means the exact value is proved.

| |C| | orbit | representative C (present corners) | size | result | bound | class |
|---|---|---|---|---|---|---|
| 8 | all corners | V(Q) | 1 | K = Q | I = 8 | bodies |
| 7 | one corner missing | V(Q) \ {010} | 8 | Proposition 12.1 (Lemma 4.3) | = 7 | bodies |
| 6 | missing adjacent pair, K meets their edge | V(Q) \ {000, 010} | 12 | Proposition 12.1 (Lemma 4.4) | = 7 | bodies |
| 6 | (same orbit) K misses their edge | V(Q) \ {000, 010} | | Theorem 12.2 (A6) | = 6 | bodies |
| 6 | missing face-diagonal pair | V(Q) \ {000, 110} | 12 | Corollary 12.4 (FD6) | = 6 | bodies |
| 6 | missing space-diagonal pair | V(Q) \ {000, 111} | 4 | Corollary 12.4 (SD6) | = 6 | bodies |
| 5 | alpha: missing path of two edges | V(Q) \ {000, 010, 110} | 24 | Theorem 12.7 (ALPHA5) | 6 | bodies |
| 5 | beta: missing edge + antipode of one end | V(Q) \ {000, 010, 101} | 24 | Theorem 12.5 (BETA) | 6 | bodies |
| 5 | gamma: missing three corners of one class | V(Q) \ {000, 110, 101} | 8 | Corollary 12.4 (gamma) | 6 | bodies |
| 4 | orbit 1: facet | {000, 001, 010, 011} | 6 | Theorem 13.1 (FACET4) | 6 | polytopes |
| 4 | orbit 2: claw | {000, 100, 010, 001} | 8 | Theorem 13.2 (CLAW7) | 7 | polytopes |
| 4 | orbit 3: path of three edges | {000, 001, 010, 101} | 24 | Theorem 13.3 (ORB3-7) | 7 | polytopes |
| 4 | orbit 4: path of two edges + antipode of its centre | {000, 001, 010, 111} | 24 | Theorem 13.4 (ORB4-7) | 7 | polytopes |
| 4 | orbit 5: two opposite parallel edges | {000, 001, 110, 111} | 6 | Theorem 13.5 (ORB5), with unit x- and y-chords | 6 | polytopes |
| 4 | orbit 6: tetrahedral | {000, 011, 101, 110} | 2 | Theorem 13.9 (ORB6-7) | 7 | polytopes |
| 3 | path of two edges | {000, 001, 010} | 24 | open | - | - |
| 3 | edge + antipode of one end | {000, 001, 110} | 24 | open | - | - |
| 3 | three corners of one class | {000, 011, 101} | 8 | open | - | - |
| 2 | edge | {000, 001} | 12 | open | - | - |
| 2 | facet diagonal | {000, 011} | 12 | open | - | - |
| 2 | space diagonal | {000, 111} | 4 | open | - | - |
| 1 | one corner | {000} | 8 | open | - | - |
| 0 | none | {} | 1 | open | - | - |

The row "missing adjacent pair" is one orbit split into two cases (22 orbits in all; 1, 1, 3, 3, 6, 3, 3, 1, 1 orbits
for |C| = 0, ..., 8). The values "= 6" hold because the six present corners are pairwise antipodal (any two differ in a
coordinate, and the two coordinate planes support K, as K is in Q and meets both); similarly "= 7" by Lemma 4.1. For
|C| = 5 and |C| = 4 the present corners are pairwise antipodal, so I(K) >= |C|.

---------------------------------------------------------------------------------------------------

## 11. Preliminaries

### 11.1 Recalled facts and normal cones of bodies in Q

From Part I we use: Lemma 2.4 (d lights p iff d is in int T_p(K) iff d.n < 0 for all n in N_p(K) \ {0}); Lemma 2.7(i)
(for a polytope it suffices to light the vertices); Remark 2.9 and Lemma 2.10 (planar versions); Fact 4.2 (for K in Q:
(A) if F_Q(n) n K is non-empty, then h_K(n) = h_Q(n) and F_K(n) = F_Q(n) n K; (C) if p in K lies in relint F for a face
F of Q, then N_p(K) contains N(F)). The tangent cone of a polytope at a vertex is generated by its edge directions, and
its normal cone by the outer normals of the facets at that vertex.

**Lemma 11.1 (contact faces).** Let K be a convex body in Q and p in K. Every n in N_p(K) \ {0} lies in N_p(Q) or
satisfies F_Q(n) n K = {}.

*Proof.* If F_Q(n) n K is non-empty, Fact 4.2(A) gives F_K(n) = F_Q(n) n K; p is in F_K(n), hence in F_Q(n), so n is in
N_p(Q). []

**Lemma 11.2 (contained faces).** Let K be a convex body, A a convex subset of K and p in relint A. Then N_p(K) is
contained in N_a(K) for every a in A; so every direction lighting some point a of A lights p.

*Proof.* For n in N_p(K) the linear function n.x is at most n.p = h_K(n) on A and attains this maximum at a
relative-interior point of A, so it is constant on A; hence n.a = h_K(n). The second claim follows by Lemma 2.4(c). []

**Lemma 11.3 (positive combinations).** Let v be in K. (a) If g_1, ..., g_k are in T_v(K) and span R^3, then every
d = c_1 g_1 + ... + c_k g_k with all c_i > 0 lies in int T_v(K), so d lights v. (b) If g is in int T_v(K) and g' in
T_v(K), then g + g' is in int T_v(K). (c) If v + d is in int K, then d lights v.

*Proof.* (a) Choose a basis among the g_i; for e in R^3 write e = sum b_i(e) g_i with b_i linear in e (zero off the
basis). For |e| small all c_i + b_i(e) are positive, so d + e is in the cone generated by the g_i, which is contained
in the convex cone T_v(K). (b) A ball around g lies in T_v(K); adding g' maps it into T_v(K) (a convex cone is closed
under addition). (c) Definition 2.1. []

### 11.2 Lemma BACK and its barycentric form

**Lemma 11.4 (BACK).** Let K be a convex body, A a convex subset of K and u a point of K.
(a) If A is 2-dimensional, u is not on the plane aff A, and the ray u + t d (t > 0) meets relint A, then d lights u.
(b) If A is 3-dimensional and the ray u + t d (t > 0) meets int A, then d lights u.

*Proof.* (a) Let s = u + t0 d be in relint A, and let B be a disc of radius r > 0 in aff A centred at s and contained
in A. The cone conv(B u {u}) is contained in K, and for 0 < t < t0 the point u + t d lies on its axis strictly between
the apex u and the base B; since u is off aff A, such a point is interior to conv(B u {u}). So u + t d is in int K.
(b) If s = u + t0 d is in int A, then for 0 < t <= t0 the point u + t d = (1 - t/t0) u + (t/t0) s is in int K (a
convex combination with positive weight on an interior point of the convex body K). []

**Lemma 11.5 (BAR).** Let A = conv(a_0, ..., a_3) be a tetrahedron contained in K, with barycentric coordinates
lambda_0, ..., lambda_3 (affine functions summing to 1; int A = {all lambda_j > 0}), and let mu_j = lambda_j(m) -
lambda_j(0) be the linear part of lambda_j at a direction m. If some t > 0 has lambda_j(u) + t mu_j > 0 for all j, then
m lights u.

*Proof.* lambda_j(u + t m) = lambda_j(u) + t mu_j, so u + t m is in int A, which is in int K. []

### 11.3 Chords, facet points, and infinitesimal tilts

**Lemma 11.6 (CC: corner aimed at a chord).** Let K be a convex body, w in K, and g_1, g_2 linearly independent vectors
in T_w(K) (for instance g_i = s_i - w for the endpoints s_1, s_2 of a segment S in K whose line does not pass through
w). Let Pi = span(g_1, g_2) and suppose that K has points strictly on both sides of the plane w + Pi. Then every
d = al g_1 + be g_2 with al, be > 0 lies in int T_w(K), so d lights w. In particular every d in relint cone(S - w)
lights w.

*Proof.* Let nu be a normal vector of Pi, and k+, k- points of K with nu.(k+ - w) > 0 > nu.(k- - w); put
g+ = k+ - w, g- = k- - w, both in T_w(K). Write g+ = pi+ + a nu and g- = pi- - b nu with pi+, pi- in Pi and a, b > 0.
The set U = {al g_1 + be g_2 : al, be > 0} is open in Pi and contains d. For a vector e = pi_e + c nu (pi_e in Pi): if
c >= 0, then d + e = (c/a) g+ + (d + pi_e - (c/a) pi+), and if c < 0, then d + e = (|c|/b) g- + (d + pi_e - (|c|/b) pi-).
For |e| small the bracket lies in U, so d + e is a non-negative combination of vectors of T_w(K). Hence a ball around
d lies in T_w(K), and d lights w by Lemma 2.4. []

**Lemma 11.7 (PF: facet point aimed at a lower point).** Let K be a convex body with K contained in {z <= 1}, and let
T = K n {z = 1} be 2-dimensional; write T' for T as a subset of R^2 (dropping z) and t' for the projection of t. Let t
be in T, k in K with k_z < 1, and w in R^2 in the interior of the planar tangent cone T_{t'}(T'). Then
d = (k - t) + (w, 0) lights t.

*Proof.* T_t(K) contains T_{t'}(T') x {0} and k - t. Let e = (e', e_z) be small. Put lam = 1 + e_z/(k_z - 1), which is
positive for |e_z| < 1 - k_z, and v = w + e' + (1 - lam)(k' - t'). Then d + e = (v, 0) + lam (k - t): the
z-coordinates agree since (k - t)_z = k_z - 1, and the first two coordinates are w + (k' - t') + e' on both sides. For
|e| small, v is in the open set int T_{t'}(T'), so d + e is in T_t(K). Hence d is in int T_t(K) (Lemma 2.4). []

*Use with a chord.* If X = [(0, p1, p2), (1, p1, p2)] is in K with p2 < 1 and d = (a, p1, p2 - 1), then for every xi
in [0, 1] the point k = (xi, p1, p2) gives d = (k - t) + (w, 0) with w = (t_x + a - xi, t_y). So one fixed d lights
every vertex t of T for which some w = (c, t_y) with t_x + a - 1 <= c <= t_x + a lies in int T_{t'}(T').

**Lemma 11.8 (tilted planar directions).** Let K be a polytope with K in {z <= 1} and T = K n {z = 1} 2-dimensional
(a facet of K). If a planar direction w lights t' in the polygon T' (in the sense of Remark 2.9) for every t in a set W
of vertices of T, then (w, -eps) lights every t in W, for all sufficiently small eps > 0.

*Proof.* By Remark 2.9 and Lemma 2.4 for T', w is in int T_{t'}(T') for t in W. Fix g in int K (so g_z < 1). For t in
W and 0 < eps <= 1 - g_z put lam = eps/(1 - g_z) and k = t + lam (g - t), a point of K with k_z = 1 - eps. Then
(w, -eps) = (k - t) + (w - lam (g' - t'), 0), and w - lam (g' - t') is in int T_{t'}(T') for lam small. Lemma 11.7
applies; W is finite, so one bound on eps serves all t in W. []

**Lemma 11.9 (LEX).** Let K be a polytope, v a vertex and d0, d1, d2 vectors. The direction d0 + eps d1 + eps^2 d2
lights v for all sufficiently small eps > 0 if and only if for every outer facet normal m of K at v the triple
(d0.m, d1.m, d2.m) is lexicographically negative (its first non-zero entry is negative). We write lex(d0; d1; d2)
for such a direction.

*Proof.* N_v(K) is generated by the facet normals m at v, so d lights v if and only if d.m < 0 for each of them
(Lemma 2.4(c); a non-negative combination of negative numbers, not all coefficients zero, is negative). For each m,
d0.m + eps d1.m + eps^2 d2.m < 0 for all small eps > 0 if and only if the triple is lexicographically negative; there
are finitely many m. []

All directions below that contain a parameter eps (or eta) are meant for all sufficiently small values of it; for a
polytope each vertex imposes finitely many strict inequalities in eps, each true for all small eps > 0, so one value
serves all vertices.

**Lemma 11.10 (the cone at a vertex off a diagonal).** Let T' be a convex set in [0,1]^2 containing (0,0) and (1,1),
and t' = (t_x, t_y) in T' with 0 <= t_y < t_x < 1. Then T_{t'}(T') contains the cone C_t = cone(-t', (1,1) - t'). With
D = t_x - t_y > 0, a vector w equals al (-t') + be ((1,1) - t') with
  al = (w_y (1 - t_x) - w_x (1 - t_y)) / D,   be = (t_x w_y - t_y w_x) / D,
and w is in int C_t (hence in int T_{t'}(T')) if and only if al > 0 and be > 0. In particular:
(a) every w with w_x < 0 < w_y is in int C_t;
(b) for real y, w = (t_x - 1, y) has al = (1 - t_x)(y + 1 - t_y)/D and be = (t_y (1 - t_x) + t_x y)/D.

*Proof.* (0,0) and (1,1) are in T', so -t' and (1,1) - t' are in T_{t'}(T'). The two vectors have determinant
det(-t', (1,1) - t') = t_y - t_x != 0; Cramer's rule gives al and be. For (a): w_y (1 - t_x) > 0, -w_x (1 - t_y) > 0,
t_x w_y > 0, -t_y w_x >= 0. (b) is substitution: al D = y(1 - t_x) - (t_x - 1)(1 - t_y), be D = t_x y + t_y (1 - t_x). []

---------------------------------------------------------------------------------------------------

## 12. Corner sets with at least five vertices (convex bodies)

Throughout this section K is a convex body contained in Q, with the stated set C of present corners.

### 12.1 Eight or seven corners, and the X_s case

**Proposition 12.1.** (a) If C = V(Q), then K = Q and I(K) = 8. (b) If |C| = 7, then I(K) = 7. (c) If M = {c, c'} with
c, c' adjacent and K meets the edge [c, c'], then I(K) = 7.

*Proof.* (a) K contains conv V(Q) = Q; I(Q) = 8 (Part I, Section 1.1). (b) Let c be the missing corner. A symmetry of Q
takes c to 010; then K contains X_0 = V(Q) \ {010}, so nu(K) >= 7 by Lemma 4.1 and I(K) >= 7 by Lemma 2.5; Lemma 4.3
gives I(K) <= 7. (c) A symmetry takes c, c' to c0 = 000, c1 = 010. K n [c0, c1] is a non-empty segment containing
neither end, so it contains b = (0, s, 0) with 0 < s < 1. Then X_s is in K, nu(K) >= 7 by Lemma 4.1, and Lemma 4.4
gives I(K) <= 7. []

### 12.2 Six corners, missing adjacent pair, edge avoided

**Theorem 12.2 (A6).** Let K contain the six corners off E = [c0, c1] (c0 = 000, c1 = 010) and be disjoint from E.
Then I(K) = 6.

Names (as in Lemma 4.4): u0 = 100, w0 = 001, u1 = 110, w1 = 011, r = 101, t = 111. For p in Q the sup-distance from p
to E is max(p_x, p_z); let delta = min over K of max(x, z) > 0 (K is compact and disjoint from E).
Parameters: 0 < lam < min(delta, 1) and 0 < mu < 1/2. Directions:
  d_r = (-1, 1, -1),  d_t = (-1, -1, -1),  D_u0 = (-lam, mu, 1),  D_w0 = (1, mu, -lam),
  D_u1 = (-lam, -mu, 1),  D_w1 = (1, -mu, -lam).
Each has the signs of -sig of its corner, so by Lemma 10.0 it is negative on O_w \ {0} for its corner w.

*Proof.* I(K) >= 6 since the six corners are pairwise antipodal (Section 10.2). Let W2 = {n : n_x <= 0, n_z <= 0} and
W2' = {n : n_x < 0, n_z < 0}; W2' is the set of n with F_Q(n) contained in E, and W2 = O_c0 u O_c1.
*Step 1.* The faces of Q disjoint from K are {c0}, {c1} and E (every other face has a present vertex). By Lemma 11.1:
  (*) N_p(K) \ {0} is contained in N_p(Q) u W2' for every p in K.
*Step 2 (the six corners).* By (*), N_w(K) \ {0} is contained in O_w u (W2' n N_w(K)). Let n = (-al, b, -ga) in W2'
(al, ga > 0) be maximal over K at a corner w, and compare with the present corners (n.u0 = -al, n.w0 = -ga,
n.u1 = b - al, n.w1 = b - ga, n.r = -al - ga, n.t = b - al - ga).
* r: n.r < n.u0, impossible. t: n.t < n.u1, impossible.
* u0: n.u0 >= n.w0 and n.u0 >= n.u1 give al <= ga and b <= 0; so D_u0.n = lam al + mu b - ga <= (lam - 1) ga < 0.
* u1: n.u1 >= n.u0, n.u1 >= n.w1 give b >= 0, al <= ga; D_u1.n = lam al - mu b - ga <= (lam - 1) ga < 0.
* w0: ga <= al, b <= 0; D_w0.n = -al + mu b + lam ga <= (lam - 1) al < 0.
* w1: b >= 0, ga <= al; D_w1.n = -al - mu b + lam ga <= (lam - 1) al < 0.
With Lemma 10.0, each corner is lit by its direction (Lemma 2.4(c)).
*Step 3 (p not a corner).* Let F be the face of Q with p in relint F (F = Q if p is in int Q).
(a) If F is a proper face all of whose vertices are present, then F is in K, and by Lemma 11.2 p is lit by the
direction of any vertex of F (Step 2).
(b) Otherwise F contains c0 or c1, or F = Q (F != E and F != {c0}, {c1}, as these do not meet K). Then N_p(Q) = N(F) is
contained in O_c0 or O_c1 (or is {0}), so in W2; with (*), N_p(K) is contained in W2.
*Step 4 (N_p(K) in W2).* Let n = (-al, b, -ga) in N_p(K) \ {0} (al, ga >= 0). Comparing with the present corners,
  n.p >= -ga + b+  and  n.p >= -al + b+,  where b+ = max(b, 0)
(from w0, w1 and from u0, u1).
Case p_y <= 1/2. Suppose D_u0 fails at p; then some such n has D_u0.n >= 0, i.e. ga <= lam al + mu b. From
n.p = -al p_x + b p_y - ga p_z >= -ga + b+:
  al p_x <= ga (1 - p_z) + b p_y - b+ <= ga - |b| m,  m = p_y if b < 0, m = 1 - p_y if b >= 0.
If b < 0: al p_x <= ga <= lam al + mu b < lam al, so al > 0 and p_x < lam. If b >= 0:
al p_x <= lam al + b (mu - (1 - p_y)) <= lam al, as mu < 1/2 <= 1 - p_y; if al = 0, this reads
b(1 - p_y) <= ga <= mu b, so b = 0 = ga and n = 0, which is excluded; so al > 0 and p_x <= lam.
Suppose D_w0 fails; then some n has al <= lam ga + mu b, and from n.p >= -al + b+ the same computation with (x, al)
and (z, ga) exchanged gives ga p_z <= al - |b| m and then p_z <= lam.
If both fail, max(p_x, p_z) <= lam < delta, contradicting p in K. So D_u0 or D_w0 lights p.
Case p_y >= 1/2. The reflection y -> 1 - y maps the configuration to itself (c0 <-> c1, u0 <-> u1, w0 <-> w1, r <-> t;
W2 and delta are preserved), and its linear part (a, b, c) -> (a, -b, c) maps D_u0, D_w0 to D_u1, D_w1. Applying the
first case to the reflected body at the reflected point (whose y-coordinate is <= 1/2), D_u1 or D_w1 lights p.
Steps 2-4 cover bd K. []

### 12.3 Independent missing corners

**Theorem 12.3 (IND).** Let M be non-empty and *independent* (no two missing corners adjacent). Write N(w) for the set
of coordinates j such that w with coordinate j flipped is missing. A *design* assigns to each present corner w a list of
tilt sets J_{w,1}, ..., J_{w,r_w}; it is *admissible* if
 (V) for every present w, some J_{w,k} is different from [3] \ {j} for every j in N(w);
 (Z) for every c in M and every coordinate j, the corner c' = c with coordinate j flipped (present, by independence)
     has some J_{c',k} with j in J_{c',k} and |J_{c',k}| <= 2.
If the design is admissible and 0 < lam < min(1, min over c in M of dist(c, K)), the directions D(w, J_{w,k}) light
bd K. So I(K) <= sum over w of r_w.

*Proof.* For n in O_c and x in Q: n_i = sig_c,i |n_i| and n.x = n.c - sum_i |n_i| |x_i - c_i|.
(F1) Every edge and facet of Q has a present corner (independence), so the faces of Q disjoint from K are the {c},
c in M, and by Lemma 11.1:
  (*) N_p(K) \ {0} is contained in N_p(Q) u (union over c in M of int O_c).
(F2) *Corners.* Let w be present, c in M and n in int O_c maximal over K at w. If c = -w, n.w is the minimum of n over
Q, while the neighbours of c are present and have larger values; impossible. If c has distance 2 from w, a neighbour u
of w adjacent to c is present (independence) and n.u = n.w + |n_j| > n.w for the coordinate j in which u and w
differ; impossible. So c is a neighbour of w, differing in a coordinate j (j in N(w)). The other neighbours c +- e_l
(l != j) of c are present, and n.w >= n.(c +- e_l) reads n.c - |n_j| >= n.c - |n_l|: |n_j| <= |n_l| for l != j. For
D = D(w, J) with factors mu_i (lam on J, 1 off J): D_i = -mu_i sig_w,i, and sig_c,i = sig_w,i for i != j,
sig_c,j = -sig_w,j, so
  D.n = mu_j |n_j| - sum over l != j of mu_l |n_l|.
If some l != j has mu_l = 1, then D.n <= |n_j| - |n_l| - mu_k |n_k| <= -mu_k |n_k| < 0 (k the third coordinate). If
J contains both l != j and also j, then D = lam(-sig_w) and D.n = lam(|n_j| - |n_l| - |n_k|) < 0. So D.n < 0 unless
J = [3] \ {j}. By (V), w has a direction D(w, J) with J != [3] \ {j} for all j in N(w); it is negative on every cap
normal at w and, by Lemma 10.0, on O_w \ {0}. By (*), N_w(K) \ {0} is contained in O_w and these caps, so D lights w.
(F3) *Non-corner p with a cap normal.* Let p in bd K be no corner, m in N_p(K) n int O_c.
 *Claim V\*.* If p is in relint F for a proper face F of Q, then c is in F. Suppose not. dim F >= 1 (p is no corner).
 The unique maximiser of m over F is the vertex v* of F agreeing with c in the free coordinates of F; as p != v*,
 m.p < m.v*. If v* is present this contradicts m.p = h_K(m). So v* = c* is missing, c* != c, and c* agrees with c in
 the free coordinates of F; by independence c, c* have distance 2 or 3. Distance 3 leaves no free coordinate, so
 F = {c*}, excluded. Distance 2: F is the edge from c* in the remaining coordinate, and a common neighbour u of c and
 c* is present; if u differs from c in the coordinate j, then m.u = m.c - |m_j|, while every x in F has
 m.x <= m.c - |m_j| - |m_l| < m.u (l the other coordinate in which c* differs from c), so m.p < m.u <= h_K(m), a
 contradiction.
 Consequences. (i) If n is in N_p(K) n N_p(Q) \ {0}, then p is in bd Q, so in relint F for a proper face F, and by V*
 c is in F; hence n is in N(F), which is contained in O_c.
 (ii) Suppose N_p(K) also contains n in int O_c* with c* != c. The segment [m, n] lies in N_p(K). The open octants of
 the missing corners are pairwise disjoint open sets, and a segment meeting two of them is not covered by them
 (connectedness); so it contains a point k in none of them. k != 0, since otherwise m and n would be antiparallel and K
 would lie in a plane. By (*), k is in N_p(Q), so p is in relint F for a proper face F, and V* (applied to m and to n)
 gives c, c* in F. As c, c* are not adjacent, F is the facet G through both, and p is in relint G. Take coordinates
 with G = {z = 0}, c = 000, c* = 110; then a = 100 and b = 010 are present (neighbours of c). The missing corners off
 G can only be 101 and 011 (001 and 111 are adjacent to c, c*). For n'' in int O_101, n'' = (A, -B, Cz) with A, B,
 Cz > 0 and n''.p = A p_x - B p_y < A = n''.a (0 < p_x, p_y < 1), so n'' is not in N_p(K); likewise for 011 with b.
 Hence N_p(K) \ {0} is contained in ray(-e3) u int O_c u int O_c*, and its projection to (n_x, n_y) in {0} u (open
 third quadrant) u (open first quadrant). The projection of [m, n] joins the third quadrant to the first inside this
 set, so it passes through 0: proj m = -tau proj n for some tau > 0. Write proj m = (-al, -be) with al, be > 0. From
 m.p >= m.a, m.b: al p_x + be p_y <= min(al, be); from n.p >= n.a, n.b (proj n is a positive multiple of (al, be)):
 al p_x + be p_y >= max(al, be). So al = be and p_x + p_y = 1. Moreover m.x <= m.p and n.x <= n.p on K n G give
 x + y >= 1 and x + y <= 1 there, so K n G = [a, b], and p is in its relative interior. By Lemma 11.2, p is lit by the
 direction that lights a (F2).
 So either N_p(K) is contained in O_c, or p is lit.
(F4) *N_p(K) contained in O_c.* Suppose no direction lights p. For each coordinate j let a_j be c with coordinate j
flipped (present) and D = D(a_j, J) with j in J, |J| <= 2 (by (Z)); let n in N_p(K) \ {0} be a witness, D.n >= 0:
mu_j |n_j| >= sum over i != j of mu_i |n_i|, with mu_j = lam. For k != j, n.p >= n.a_k = n.c - |n_k| gives
sum_i |n_i| |p_i - c_i| <= |n_k|. Hence
  |n_j| |p_j - c_j| <= min over k != j of |n_k| <= (sum_{i != j} mu_i |n_i|) / (sum_{i != j} mu_i)
                    <= lam |n_j| / (1 + lam),
since at most one i != j lies in J, so sum_{i != j} mu_i >= 1 + lam. If n_j = 0, the witness inequality gives n = 0;
so |p_j - c_j| < lam. This holds for j = 1, 2, 3: |p - c|_inf < lam < dist(c, K), a contradiction.
(F5) *No cap normal.* By (*), N_p(K) is contained in N_p(Q) = N(F) for the proper face F with p in relint F (dim F >= 1,
as p is no corner). F has a present vertex v, and N(F) is in O_v, on which every direction of v is negative (Lemma
10.0).
(F2)-(F5) cover bd K. []

**Corollary 12.4 (SD6, FD6, gamma).** Let 0 < lam < min(1, min over c in M of dist(c, K)).
(SD6) If M = {000, 111}: I(K) = 6, with D(w, {j}) for each present w, j the coordinate of its missing neighbour:
  (-lam, 1, 1), (1, -lam, 1), (1, 1, -lam), (lam, -1, -1), (-1, lam, -1), (-1, -1, lam)
  (for 100, 010, 001, 011, 101, 110).
(FD6) If M = {000, 110}: I(K) = 6, with J = {x, y} at 100 and 010, J = {z} at 001 and 111, J = {} at 101 and 011:
  (-lam, lam, 1), (lam, -lam, 1), (1, 1, -lam), (-1, -1, -lam), (-1, 1, -1), (1, -1, -1).
(gamma) If M = {000, 110, 101}: 5 <= I(K) <= 6, with J = {x} and J = {y, z} at 100, J = {x, y} at 010, J = {x, z} at
001, J = {y, z} at 111, J = {} at 011:
  (-lam, 1, 1), (-1, lam, lam), (lam, -lam, 1), (lam, 1, -lam), (-1, -lam, -lam), (1, -1, -1).

*Proof.* Each M is independent. We check (V) and (Z) and apply Theorem 12.3.
SD6: every present w has |N(w)| = 1 and J = {j}, which has one element, so it is not of the form [3] \ {j'}: (V).
(Z): the neighbour of c in M along j carries J = {j}.
FD6: N(100) = N(010) = {x, y}; J = {x, y} differs from [3] \ {x} = {y, z} and [3] \ {y} = {x, z}. N(001) = N(111) =
{z}; J = {z} has one element. N(101) = N(011) = {}: (V) is empty. (Z): for c = 000 the neighbours 100, 010, 001 carry
{x, y} (contains x), {x, y} (contains y), {z}; for c = 110 the neighbours 010 (x), 100 (y), 111 (z) carry {x, y},
{x, y}, {z}.
gamma: N(100) = {x, y, z}, and J = {x} is not a 2-set: (V). N(010) = {x, y} and {x, y} is neither {y, z} nor {x, z};
N(001) = {x, z} and {x, z} is neither {y, z} nor {x, y}; N(111) = {y, z} and {y, z} is neither {x, z} nor {x, y};
N(011) = {}. (Z): c = 000: 100 along x ({x}), 010 along y ({x, y}), 001 along z ({x, z}); c = 110: 010 along x
({x, y}), 100 along y ({y, z}), 111 along z ({y, z}); c = 101: 001 along x ({x, z}), 111 along y ({y, z}), 100 along z
({y, z}). The directions listed are -sig_w with the coordinates of J multiplied by lam. The lower bounds hold because
the present corners are pairwise antipodal. []

### 12.4 An edge and an antipode missing

**Theorem 12.5 (BETA).** Let M = {c0, c1, c3} with c0 = 000, c1 = 010, c3 = 101 (c3 is at distance 2 from c0 and 3 from
c1). Then I(K) <= 6 (and I(K) >= 5).

Names: E = [c0, c1]; present u0 = 100, w0 = 001, u1 = 110, w1 = 011, t = 111. W2, W2' as in Section 12.2.
*Common facts.* The faces of Q disjoint from K are among {c0}, {c1}, {c3}, E (every other face has a present vertex).
By Lemma 11.1:
  (*) N_p(K) \ {0} is contained in N_p(Q) u W2' u int O_c3 for every p in K.
*Cap normals at the corners* (comparison with present corners only). For n = (-al, b, -ga) in W2' (al, ga > 0), the
values n.u0 = -al, n.w0 = -ga, n.u1 = b - al, n.w1 = b - ga, n.t = b - al - ga give: at u0: al <= ga, b <= 0; at w0:
ga <= al, b <= 0; at u1: b >= 0, al <= ga; at w1: b >= 0, ga <= al; at t: impossible (n.t < n.u1). For
n = (al, -be, ga) in int O_c3 (al, be, ga > 0), the values n.u0 = al, n.w0 = ga, n.u1 = al - be, n.w1 = ga - be,
n.t = al - be + ga give: at u0: ga <= al, ga <= be; at w0: al <= ga, al <= be; at u1, w1: impossible (n.u1 < n.u0,
n.w1 < n.w0); at t: be <= al, be <= ga.

**Lemma 12.6 (mixing).** In the setting of Theorem 12.5, let directions be given that light u0 and w0. Let p in bd K be
no corner. If N_p(K) meets W2', then N_p(K) is contained in W2 or p is lit; if N_p(K) meets int O_c3, then N_p(K) is
contained in O_c3 or p is lit.

*Proof.* Let F be the face of Q with p in relint F.
(a) Let m = (-al, b, -ga) be in N_p(K) n W2' and n in N_p(K) n N_p(Q), n not in W2. Then F is proper and contains
neither c0 nor c1 (else N(F) would be in O_c0 or O_c1, inside W2). If m is constant on F, F is an edge parallel to e2
(m has non-zero x- and z-coordinates, dim F >= 1), and b = 0: F is [u0, u1] or [w0, w1], contained in K, and p is lit
by the direction lighting u0 resp. w0 (Lemma 11.2); or F = [c3, t], where m.p = -al - ga < -al = m.u0, impossible.
If m is not constant on F, then m.p < m.v* for an m-maximal vertex v* of F, so v* is missing; as F avoids c0 and c1,
v* = c3, and since m.u0 = -al > m.c3 = -al - ga and m.w0 = -ga > m.c3, F contains neither u0 nor w0. The faces of Q
through c3 avoiding u0, w0, c0 and {c3} itself reduce to F = [c3, t]; there m.p <= m.c3 < m.u0, impossible.
(a') Let m be in N_p(K) n int O_c3 and n in N_p(K) n N_p(Q), n not in O_c3. Then F is proper, c3 is not in F, and the
unique m-maximal vertex v* of F is the vertex nearest c3; m.p < m.v*, so v* is missing. v* = c1 is impossible (c1
differs from c3 in all coordinates, which would force F = {c1}); v* = c0 forces F to have only the free coordinate y,
so F = E (F = {c0} is excluded), and then m.p = -be p_y <= 0 < al = m.u0, impossible. So this case does not occur.
(b) Let m be in N_p(K) n W2' and n in N_p(K) n int O_c3. W2' and int O_c3 are disjoint open convex sets (n_x < 0 resp.
n_x > 0), so [m, n] contains points outside both; such a point k is non-zero (else K would lie in a plane) and lies in
N_p(Q) by (*). By (a) and (a'), unless p is lit, every such k lies in W2 n O_c3 = ray(-e2). So -e2 is in N_p(Q),
p_y = 0, and p lies in the facet G = {y = 0}, whose corners are c0, u0, w0, c3. Every point of [m, n] lies in W2', in
int O_c3 or in ray(-e2); projecting to (n_x, n_z), these go to the open third quadrant, the open first quadrant and 0,
so the projection of [m, n] passes through 0, and the (x, z)-parts of m and n are (-al, -ga) and a positive multiple of
(al, ga), al, ga > 0. m.p >= m.u0, m.w0 gives al p_x + ga p_z <= min(al, ga); n.p >= n.u0, n.w0 gives
al p_x + ga p_z >= max(al, ga). So al = ga, p_x + p_z = 1, and as in Theorem 12.3 (F3), K n G = [u0, w0] with p in its
relative interior; p is lit by the direction lighting u0 (Lemma 11.2).
Conclusion: if N_p(K) meets W2' but not int O_c3, (a) and (*) give N_p(K) in W2 or p lit; if it meets int O_c3 but not
W2', (a') and (*) give N_p(K) in O_c3; if it meets both, (b) gives p lit. []

*Proof of Theorem 12.5.* Two cases.

**Case 1: K meets E**, at b = (0, s, 0) with 0 < s < 1. Parameters: 0 < lam < lam' < 1/2 with lam' < dist(c3, K) and
lam/lam' < min(dist(c0, K), dist(c1, K)). Directions:
  D_u0 = (-lam, 1, lam'),  D_w0 = (lam', 1, -lam),  D_u1 = (-lam, -1, 1),  D_w1 = (1, -1, -lam),
  D_t = (-1, -lam', -1),  d* = (1, 0, 1).
The first five have the signs of -sig of their corners (Lemma 10.0).
*Corners.* u0: on W2'-caps (al <= ga, b <= 0) D_u0.n = lam al + b - lam' ga <= (lam - lam') ga < 0; on c3-caps
(ga <= al, ga <= be) D_u0.n = -lam al - be + lam' ga <= -lam al - (1 - lam') be < 0. w0: on W2'-caps (ga <= al,
b <= 0) D_w0.n = -lam' al + b + lam ga <= (lam - lam') al < 0; on c3-caps (al <= ga, al <= be)
D_w0.n = lam' al - be - lam ga <= -(1 - lam') be - lam ga < 0. u1: on W2'-caps (b >= 0, al <= ga)
D_u1.n = lam al - b - ga <= (lam - 1) ga < 0. w1: on W2'-caps (b >= 0, ga <= al) D_w1.n = -al - b + lam ga < 0. t: on
c3-caps (be <= al, be <= ga) D_t.n = -al + lam' be - ga < 0. With (*) and Lemma 10.0 each present corner is lit.
*Non-corners without cap normal.* N_p(K) is contained in N(F), F proper of dimension >= 1. If F = E, N(E) =
cone(-e1, -e3) and d*.n = n_x + n_z < 0 on N(E) \ {0}. Otherwise F has a present vertex v and D_v lights p
(Lemma 10.0).
*Non-corners with a cap normal.* By Lemma 12.6, p is lit, or N_p(K) is in O_c3, or N_p(K) is in W2.
* N_p(K) in O_c3. Suppose all directions fail; take witnesses n = (al, -be, ga) in O_c3 \ {0} (al, be, ga >= 0).
  For n in O_c3 and the neighbour of c3 differing from it in coordinate k (w0 for k = x, t for k = y, u0 for k = z),
  n.p >= n.c3 - |n_k| gives al (1 - p_x) + be p_y + ga (1 - p_z) <= |n_k|. D_u0 fails: lam' ga >= lam al + be; with
  k = x, y: ga (1 - p_z) <= min(al, be) <= (lam al + be)/(1 + lam) <= lam' ga/(1 + lam), and ga > 0 (else n = 0), so
  1 - p_z < lam'. D_w0 fails: lam' al >= be + lam ga; with k = y, z: al (1 - p_x) <= min(be, ga) <=
  (be + lam ga)/(1 + lam) <= lam' al/(1 + lam), so 1 - p_x < lam'. D_t fails: lam' be >= al + ga; with k = x, z:
  be p_y <= min(al, ga) <= (al + ga)/2 <= lam' be/2, so p_y < lam'. Then |p - c3|_inf < lam' < dist(c3, K), a
  contradiction.
* N_p(K) in W2 containing no non-zero multiple of e2 or -e2: d*.n = n_x + n_z < 0 for every n in N_p(K) \ {0}.
* -e2 in N_p(K): p_y = 0, and no n in N_p(K) has n_y > 0 (for n in W2, n.p = n_x p_x + n_z p_z <= 0 < n_y s = n.b).
  So N_p(K) is in O_c0; write n = (-al, -be, -ga). If D_u0 fails: lam' ga <= lam al - be <= lam al, and n.p >= n.w0
  gives al p_x <= ga (1 - p_z) - be p_y <= ga <= (lam/lam') al; al > 0 (else n = 0), so p_x <= lam/lam'. If D_w0
  fails: lam' al <= lam ga, and n.p >= n.u0 gives ga p_z <= al <= (lam/lam') ga, so p_z <= lam/lam'. Both:
  |p - c0|_inf <= lam/lam' < dist(c0, K), a contradiction.
* e2 in N_p(K): p_y = 1, and an n in W2 with n_y < 0 has n.p <= n_y < n_y s = n.b; so N_p(K) is in O_c1; write
  n = (-al, be, -ga). If D_u1 fails: lam al >= be + ga, and n.p >= n.w1 = be - ga gives al p_x <= ga (1 - p_z) <=
  lam al, p_x <= lam. If D_w1 fails: lam ga >= al + be, and n.p >= n.u1 = be - al gives ga p_z <= al (1 - p_x) <=
  lam ga, p_z <= lam. Both: |p - c1|_inf <= lam < lam/lam' < dist(c1, K), a contradiction.
(e2 and -e2 are not both in N_p(K).) So the six directions light bd K.

**Case 2: K misses E.** delta = min over K of max(x, z) > 0. Parameters: 0 < lam < min(delta, 1/2),
mu = 1 - 3 lam/4, mu' = lam/4, theta = lam/2. Directions:
  D_u0 = (-lam, mu, 1),  D_w0 = (1, mu, -lam),  D_u1 = (-lam, -mu', 1),  D_w1 = (1, -mu', -lam),
  D_t = (-1, -1, -1),  D_c3 = (-1, 1, -1).
D_c3 = -sig_c3 is negative on O_c3 \ {0} (Lemma 10.0); the others have the signs of -sig of their corners.
*Corners.* u0: on W2'-caps D_u0.n = lam al + mu b - ga <= (lam - 1) ga < 0; on c3-caps (ga <= al, ga <= be)
D_u0.n = -lam al - mu be + ga <= -lam al + (1 - mu) ga = -lam al + (3 lam/4) ga <= -(lam/4) al < 0. w0: on W2'-caps
D_w0.n = -al + mu b + lam ga <= (lam - 1) al < 0; on c3-caps (al <= ga, al <= be)
D_w0.n = al - mu be - lam ga <= (1 - mu) al - lam ga <= (3 lam/4 - lam) ga < 0. u1: on W2'-caps (b >= 0, al <= ga)
D_u1.n = lam al - mu' b - ga <= (lam - 1) ga < 0. w1: (b >= 0, ga <= al) D_w1.n = -al - mu' b + lam ga < 0. t: on
c3-caps (be <= al) D_t.n = -al + be - ga <= -ga < 0. So each present corner is lit.
*Non-corners.* Without cap normal: N_p(K) is in N(F) for a proper face F of dimension >= 1, F != E (E misses K), so F
has a present vertex v and D_v lights p. With a cap normal: by Lemma 12.6, p is lit, or N_p(K) is in O_c3 (lit by
D_c3), or N_p(K) is in W2. In the last case let n = (-al, b, -ga) in N_p(K) \ {0}; as in Step 4 of Theorem 12.2,
n.p >= -ga + b+ and n.p >= -al + b+, and al p_x <= ga - |b| m, ga p_z <= al - |b| m with m as there.
* p_y <= theta. If D_u0 fails: ga <= lam al + mu b. For b < 0: al p_x <= ga <= lam al + mu b < lam al, so al > 0 and
  p_x < lam. For b >= 0: al p_x <= lam al + b (mu - (1 - p_y)) and mu - (1 - p_y) = p_y - 3 lam/4 <= -lam/4 < 0, so
  al p_x <= lam al; al = 0 would give b = 0 and then ga = 0; so p_x <= lam. If D_w0 fails, the same computation with
  (x, al) and (z, ga) exchanged gives p_z <= lam. Both: max(p_x, p_z) <= lam < delta, a contradiction.
* p_y >= theta. If D_u1 fails: ga <= lam al - mu' b. For b >= 0: al p_x <= ga - b(1 - p_y) <= ga <= lam al - mu' b
  <= lam al; al = 0 would give ga <= -mu' b <= 0, ga = 0, b = 0. For b < 0: al p_x <= ga - |b| p_y <=
  lam al + |b| (mu' - p_y) and mu' - p_y <= lam/4 - lam/2 < 0, so al p_x <= lam al; al = 0 would give
  |b| p_y <= ga <= mu' |b|, so b = 0 and ga = 0. So p_x <= lam. If D_w1 fails, the exchanged computation gives
  p_z <= lam. Both: contradiction as before.
(The exchange (x, al) <-> (z, ga) is the reflection (x, y, z) -> (z, y, x), which fixes c0, c1, c3, t and the
setting, and exchanges u0 <-> w0, u1 <-> w1, D_u0 <-> D_w0, D_u1 <-> D_w1.) So the six directions light bd K. []

### 12.5 A path of two edges missing

**Theorem 12.7 (ALPHA5).** Let M = {c0, c1, c2} with c0 = 000, c1 = 010, c2 = 110 (the path c0 - c1 - c2 on the facet
z = 0), so that the present corners are P5 = {u0 = 100, w0 = 001, w1 = 011, r = 101, t = 111}. Let
rho = min(dist(c0, K), dist(c2, K)) > 0 and choose 0 < lam <= 1/3 with beta := lam + 2 lam/(1 - lam) < rho (for
example lam = min(1/3, rho)/5, since beta <= 4 lam for lam <= 1/3). Then the six directions
  D_u0 = (-lam, lam, 1),  D_w0 = (1, lam, -lam),  D_t = (-lam, -1, -lam),  D_w1 = (1, -1, -1/2),  D_r = (-1, 1, -1),
  d* = (lam, -lam, 1)
illuminate K, so 5 <= I(K) <= 6. No condition on K n [c0, c1], K n [c1, c2] or dist(c1, K) is needed.

The map sig(x, y, z) = (1 - y, 1 - x, z) is a symmetry of Q fixing the pattern (c0 <-> c2, w0 <-> t; c1, u0, w1, r
fixed); its linear part (a, b, c) -> (-b, -a, c) maps D_w0 <-> D_t and fixes D_u0, D_w1, D_r, d*.

*Proof.* *Step 0 (present corners).* conv P5 is the square pyramid with apex u0 over the top square w0 r t w1, and it is
contained in K. At each base vertex the three edge vectors of the pyramid are independent and lie in T_w(K); positive
combinations (Lemma 11.3(a)):
  w0: (1, lam, -lam) = (1 - lam)(1,0,0) + lam (0,1,0) + lam (1,0,-1)        [edges to r, w1, u0];
  t:  (-lam, -1, -lam) = lam (-1,0,0) + (1 - lam)(0,-1,0) + lam (0,-1,-1)    [edges to w1, r, u0];
  w1: (1, -1, -1/2) = (1/2)(1,0,0) + (1/2)(0,-1,0) + (1/2)(1,-1,-1)         [edges to t, w0, u0];
  r:  (-1, 1, -1) = (-1,0,0) + (0,1,0) + (0,0,-1)                           [edges to w0, t, u0].
At u0 the edge vectors are (-1,0,1), (0,0,1), (0,1,1), (-1,1,1) (to w0, r, t, w1), and
  (-lam, lam, 1) = lam(1 - lam)(-1,0,1) + (1 - lam)^2 (0,0,1) + (1 - lam) lam (0,1,1) + lam^2 (-1,1,1).
So each present corner is lit by its direction.
*Step 1 (p in bd K, no corner).* Let F be the face of Q with p in relint F. (a) If every vertex of F is present, F is in
K and F != Q, and p is lit by the direction of a vertex of F (Lemma 11.2 and Step 0). (b) Otherwise F contains a
missing corner or F = Q. By Lemma 11.1 each n in N_p(K) \ {0} lies in N_p(Q) = N(F), which is contained in O_c for a
missing c in F (it is {0} if F = Q), or satisfies F_Q(n) n K = {}; the faces of Q disjoint from K have only missing
vertices, so they are among {c0}, {c1}, {c2}, [c0, c1], [c1, c2], and then n is in O_c0 u O_c1 u O_c2. So
  (Z) N_p(K) \ {0} is contained in O_c0 u O_c1 u O_c2.
*Step 2 (comparisons).* Write n in O_c0 as (-A, -B, -G), in O_c1 as (-A, B, -G), in O_c2 as (A, B, -G), with A, B,
G >= 0. For n in N_p(K), n.p >= n.w for w in P5 gives:
  (C0) A p_x + B p_y + G p_z <= min(A, G)                                    [w = u0, w0];
  (C1) G p_z <= A(1 - p_x) + B p_y  and  A p_x + B(1 - p_y) <= G(1 - p_z)    [w = u0, w1];
  (C2) A(1 - p_x) + G p_z <= B p_y  and  A(1 - p_x) + B(1 - p_y) <= G(1 - p_z)  [w = u0, t].
*Step 3 (failures).* Suppose no direction lights p. By Lemma 2.4(c) each direction D has a witness n_D in
N_p(K) \ {0} with D.n_D >= 0, lying in one of the three octants by (Z).
* d*. On O_c1, d*.n = -lam A - lam B - G < 0. On O_c0, d*.n >= 0 means G <= lam(B - A) <= lam B; then B > 0 (else
  n = 0), and (C0) gives B p_y <= G <= lam B: p_y <= lam. On O_c2, G <= lam(A - B) <= lam A, A > 0, and the second
  inequality of (C2) gives A(1 - p_x) <= G <= lam A: p_x >= 1 - lam.
So p_y <= lam or p_x >= 1 - lam. Under sig the second case becomes the first (the image point has y-coordinate
1 - p_x <= lam), with D_t in place of D_w0 and c2 in place of c0; so we treat p_y <= lam.
* D_u0 (with p_y <= lam). On O_c0: lam(A - B) >= G, so A > 0, and (C0) gives A p_x <= G <= lam A: p_x <= lam. On O_c1:
  lam(A + B) >= G, and the second inequality of (C1) gives A p_x + B(1 - lam) <= A p_x + B(1 - p_y) <= G <=
  lam A + lam B, i.e. B(1 - 2 lam) <= A(lam - p_x); if p_x > lam this forces B = 0 and then A = 0 and G = 0, i.e.
  n = 0; so p_x <= lam. On O_c2: lam(B - A) >= G, so B > 0, and the second inequality of (C2) gives
  B(1 - p_y) <= G <= lam B, p_y >= 1 - lam > lam, impossible. So the witness of D_u0 gives **p_x <= lam**.
* D_w0 (with p_y <= lam). On O_c0: lam G >= A + lam B, so G > 0, and (C0) gives G p_z <= A <= lam G: p_z <= lam. On
  O_c1: A <= lam B + lam G; the second inequality of (C1) gives B(1 - lam) <= G (so G > 0), and the first gives
  G p_z <= A + B p_y <= lam G + 2 lam B <= lam G + 2 lam G/(1 - lam): p_z <= beta. On O_c2 (where
  D_w0.n = A + lam B + lam G >= 0 always): the second inequality of (C2) gives B(1 - lam) <= G. If G > 0, the first
  gives G p_z <= B p_y <= lam B <= lam G/(1 - lam), p_z <= lam/(1 - lam) <= beta. If G = 0, then B = 0, A > 0, and
  A(1 - p_x) <= 0 gives p_x = 1, contradicting p_x <= lam. So **p_z <= beta**.
Hence |p - c0|_inf = max(p_x, p_y, p_z) <= beta < rho <= dist(c0, K), a contradiction. In the mirror case
|p - c2|_inf <= beta, likewise. []

---------------------------------------------------------------------------------------------------

## 13. Four corners (polytopes)

Throughout this section K is a convex 3-polytope contained in Q. The proofs light the vertices of K (Lemma 2.7(i)).

### 13.1 Orbit 1: a facet

**Theorem 13.1 (FACET4).** Let K contain the facet S0 = Q n {x = 0}, meet the facet x = 1, and contain neither 110 nor
101. Then I(K) <= 6. In particular every polytope in orbit 1, with any circumscribed parallelepiped, has
4 <= I(K) <= 6.

Write points as (x, u') with u' = (y, z), and w_ab = (0, a, b) for the corners of S0.

*Proof.* (i) K n {x = 0} = S0, so the vertices of K with x = 0 are the four w_ab.
(ii) *Back pair.* Let beta0 be the least positive number among u_y, 1 - u_y, u_z, 1 - u_z over the vertices u of K
with u_x > 0 (such numbers exist, since u_y and 1 - u_y are not both 0). Fix 0 < beta < min(1/2, beta0) and
  b+ = (-1, beta, beta),  b- = (-1, -beta, -beta).
For a vertex u with u_x > 0, the ray u + t b+ meets the plane x = 0 at t = u_x in (0, u' + u_x beta (1,1)), which is in
relint S0 if u_y, u_z < 1 - u_x beta (the lower bounds hold as u_y, u_z >= 0); then b+ lights u (Lemma 11.4(a), A = S0).
Likewise b- lights u if u_y, u_z > u_x beta. If both fail, then (u_y >= 1 - u_x beta or u_z >= 1 - u_x beta) and
(u_y <= u_x beta or u_z <= u_x beta). As u_x <= 1 and beta < beta0, u_y >= 1 - u_x beta gives 0 <= 1 - u_y < beta0, so
u_y = 1; u_y <= u_x beta gives u_y = 0; the same for z. So (u_y = 1 or u_z = 1) and (u_y = 0 or u_z = 0); as u_y
cannot be both 0 and 1, nor u_z, u' = (1, 0) or (0, 1): u lies on the edge l_10 = {y = 1, z = 0} or l_01 = {y = 0,
z = 1} of Q.
(iii) *The edge vertices.* K n l_10 is a segment [w_10, uh] with uh = (s, 1, 0) and s < 1 (110 is not in K); a vertex
of K on l_10 with x > 0 is an endpoint, so it is uh (when s > 0). Since K meets x = 1 > s and int K is dense in K, int K
has a point p with p_x > s. Put d_10 = p - uh. It lights uh (Lemma 11.3(c)). It also lights w_10 = (0,1,0): with
lam = (p_x - s)/p_x in (0, 1),
  d_10 = lam (p - w_10) + (1 - lam)(1 - p_y)(0, -1, 0) + (1 - lam) p_z (0, 0, 1)
(x: lam p_x = p_x - s; y: lam(p_y - 1) - (1 - lam)(1 - p_y) = p_y - 1; z: lam p_z + (1 - lam) p_z = p_z). Here p - w_10
is in int T_w10(K), (0,-1,0) = w_00 - w_10 and (0,0,1) = w_11 - w_10 are in T_w10(K), and the coefficients are positive
(p is in int Q); Lemma 11.3(b). If K has no such vertex uh, d_10 is the default direction (eps, -1, 1) of (iv). The
reflection (x, y, z) -> (x, z, y), which preserves S0 and exchanges 110 with 101 and l_10 with l_01, gives in the same
way d_01 = p' - uh' for the vertex uh' = (s', 0, 1) (p' in int K with p'_x > s'), lighting uh' and w_01 = (0,0,1);
else d_01 = (eps, 1, -1).
(iv) *Default corner directions.* Let g be in int K and 0 < eps < g_x. For a corner w of S0 let s_w = (1 - 2w_y,
1 - 2w_z) (pointing into the square at w'). Then
  (eps, s_w) = (eps/g_x)(g - w) + (0, s_w - (eps/g_x)(g' - w')).
The first term is in int T_w(K). Each coordinate of g' - w' has the sign of s_w and modulus < 1, and eps/g_x < 1, so
each coordinate of s_w - (eps/g_x)(g' - w') is non-zero with the sign of s_w; this vector points into S0 at w, so the
second term is in T_w(S0), contained in T_w(K). By Lemma 11.3(b), (eps, s_w) lights w. We use (eps, 1, 1) for w_00 and
(eps, -1, -1) for w_11.
(v) The six directions b+, b-, (eps, 1, 1), (eps, -1, -1), d_10, d_01 light every vertex: the corners by (iii) and
(iv), the vertices with x > 0 by (ii) or (iii). []

### 13.2 Orbit 2: the claw

**Theorem 13.2 (CLAW7).** Let Delta = conv(000, 100, 010, 001) be contained in K, and 111 not in K. Then I(K) <= 7,
with the directions
  (1,1,1),  (-3,1,1),  (1,-3,1),  (1,1,-3),  -p^1,  -p^2,  -p^3,
where p^3 = (1/2 + eps + eps^2, 1/2 - eps, -eps^2), p^1 = (-eps^2, 1/2 + eps + eps^2, 1/2 - eps),
p^2 = (1/2 - eps, -eps^2, 1/2 + eps + eps^2) (cyclic shifts, each with coordinate sum 1), and 0 < eps < min(1, g/2),
where g > 0 is smaller than every non-zero number |r_i(u) - 1/2| defined in (c) below.

*Proof.* Write sum(u) = u_1 + u_2 + u_3. int Delta = {all coordinates > 0, sum < 1}.
(a) sum(u) < 1. A vertex u of K is not in int Delta (which is in int K), so some coordinate of u is 0. For small t > 0,
u + t(1,1,1) has positive coordinates and sum < 1, so it is in int Delta: (1,1,1) lights u. This includes u = 000.
(b) sum(u) = 1. Q n {sum = 1} = conv(100, 010, 001) is in K, so a vertex of K there is one of these three corners.
(-3,1,1) = (-1,0,0) + (-1,1,0) + (-1,0,1) is the sum of the three edge vectors of Delta at 100, so it lights 100 (Lemma
11.3(a)); likewise (1,-3,1) for 010 and (1,1,-3) for 001.
(c) sum(u) > 1. Put w = sum(u) - 1 in (0, 2) (w = 2 only at 111) and r_i = u_i/w.
*Claw-back criterion.* If p has sum 1 and p_i w < u_i for i = 1, 2, 3, then -p lights u: for t slightly larger than w
the point u - t p has positive coordinates and sum sum(u) - t < 1, so it is in int Delta. For p^3 the third condition
holds automatically (p^3_3 < 0 <= u_3), so -p^3 lights u if r_1 > 1/2 + eps + eps^2 and r_2 > 1/2 - eps; cyclically,
-p^1 needs r_2 > 1/2 + eps + eps^2 and r_3 > 1/2 - eps, and -p^2 needs r_3 > 1/2 + eps + eps^2 and r_1 > 1/2 - eps.
*Facts.* (F1) r_i + r_j = 1 + (1 - u_k)/w >= 1 for {i, j, k} = {1, 2, 3}, with equality if and only if u_k = 1.
(F2) If u_k = 1, then r_k = 1/w > 1/2.
*Margin.* As eps + eps^2 < 2 eps < g: r_i > 1/2 + eps + eps^2 if and only if r_i > 1/2, and r_i > 1/2 - eps if and only
if r_i >= 1/2. So -p^3 lights u if r_1 > 1/2 and r_2 >= 1/2; -p^1 if r_2 > 1/2 and r_3 >= 1/2; -p^2 if r_3 > 1/2 and
r_1 >= 1/2.
*Cases.* If no r_i is <= 1/2, all three light u. If exactly one is: r_1 <= 1/2 -> -p^1; r_2 <= 1/2 -> -p^2;
r_3 <= 1/2 -> -p^3. If two are, r_i, r_j <= 1/2 with r_i + r_j >= 1 forces r_i = r_j = 1/2 and u_k = 1 (F1), and
r_k > 1/2 (F2): {i, j} = {2, 3} -> -p^3 (r_1 > 1/2, r_2 = 1/2); {3, 1} -> -p^1; {1, 2} -> -p^2. Three is impossible,
as sum r_i = 1 + 1/w > 3/2. So every vertex is lit. []

### 13.3 Orbit 3: a path of three edges

**Theorem 13.3 (ORB3-7).** Let T3 = conv(000, 001, 010, 101) be contained in K, and 111 not in K. Then I(K) <= 7, with
  m_A = (-1, eps, eps),  m_B = (eps, -1, -eps),  m_C = (-1, -1, eps),  d_000 = (1, 1, 2),  d_001 = (1, 1, -2),
  d_010 = (1 - r - 3 eta, -1 + eta, 1 - r - 2 eta) if K has a vertex v4 = (r, 1, r) with 0 < r < 1, else (1, -3, 2),
  d_101 = (-1 + eta, 1 - s - 3 eta, -1 + 2 eta) if K has a vertex v2 = (1, s, 1) with 0 < s < 1, else (-3, 1, -2),
with eps, eta > 0 small (eta < (1 - r)/3 and eta < (1 - s)/3 suffice for the positivity used in (v)).
Barycentric coordinates of T3: lambda_101 = x, lambda_010 = y, lambda_001 = z - x, lambda_000 = 1 - y - z.

*Proof.* (i) *m_A lights every vertex with x > 0 and y + z < 1.* Along u + t m_A the barycentric coordinates are
(x - t, y + eps t, z - x + (1 + eps) t, 1 - y - z - 2 eps t). For t slightly above max(0, (x - z)/(1 + eps)) all are
positive: (x - z)/(1 + eps) < x as z >= 0 and x > 0, and the bound (1 - y - z)/(2 eps) is large for small eps; Lemma
11.5.
(ii) *m_B lights every vertex with y > 0 and z > x.* The coordinates are (x + eps t, y - t, z - x - 2 eps t,
1 - y - z + (1 + eps) t); t slightly above max(0, (y + z - 1)/(1 + eps)) works, since (y + z - 1)/(1 + eps) < y (as
z <= 1 and y > 0) and (z - x)/(2 eps) is large.
(iii) A vertex missed by both has (x = 0 or y + z >= 1) and (y = 0 or z <= x). If x = 0 and y = 0, or x = 0 and z = 0,
u is on the edge [000, 001] or [000, 010] of Q, whose ends are in K, so u is one of these corners. If y + z >= 1 and
y = 0, then z = 1 and u is on the edge [001, 101], so u is one of these corners. What remains is the region
Z = {z <= x, y + z >= 1}. On Z, a vertex with x = 0 has z = 0, y = 1 (it is 010), and one with y = 0 has z = 1, x = 1
(it is 101); so the other vertices of K in Z have x, y > 0.
(iv) *m_C on Z.* The coordinates are (x - t, y - t, z - x + (1 + eps) t, 1 - y - z + (1 - eps) t); we need
max(0, (x - z)/(1 + eps), (y + z - 1)/(1 - eps)) < min(x, y). For a vertex of Z with x, y > 0:
(x - z)/(1 + eps) < x, as z >= 0; (x - z)/(1 + eps) < y, as x - z <= x + y - 1 <= y on Z; (y + z - 1)/(1 - eps) < x
for small eps if y + z - x < 1, and on Z we have y + z - x <= y <= 1 with equality only if y = 1 and z = x;
(y + z - 1)/(1 - eps) < y if and only if z < 1 - eps y, true for small eps if z < 1. On Z, z = 1 forces x = 1. So m_C
lights every vertex of Z with x, y > 0 except those on the facet diagonal {y = 1, z = x} and on the edge
{x = 1, z = 1}. K n [010, 111] is a segment from the corner 010 that does not reach 111, so it contains at most one
vertex of K other than 010, namely v4 = (r, 1, r), 0 < r < 1; likewise K n [101, 111] contains at most the vertex
v2 = (1, s, 1), 0 < s < 1, besides 101.
(v) *Corners, v4 and v2.* d_000 = (1,0,1) + (0,1,0) + (0,0,1) and d_001 = (1,0,0) + (0,1,-1) + (0,0,-1) are sums of the
edge vectors of T3 at 000 and 001; (1, -3, 2) = (0,-1,0) + (0,-1,1) + (1,-1,1) and (-3, 1, -2) = (-1,0,-1) + (-1,0,0) +
(-1,1,-1) at 010 and 101 (Lemma 11.3(a)).
If v4 exists: let p = 101 + eta(-3, 1, -2) = (1 - 3 eta, eta, 1 - 2 eta), whose barycentric coordinates
(1 - 3 eta, eta, eta, eta) are positive, so p is in int T3; d_010 = p - v4 lights v4 (Lemma 11.3(c)). At 010,
  d_010 = a (0,-1,0) + eta (0,-1,1) + c (1,-1,1) + e (r,0,r),  c = 1 - r - 3 eta - e r,  a = r + eta + e r,
for any e > 0; for e small all coefficients are positive, the four vectors (the edge vectors of T3 at 010 and
v4 - 010) lie in T_010(K) and span R^3, so d_010 lights 010 (Lemma 11.3(a)).
If v2 exists: p' = 010 + eta(1, -3, 2) = (eta, 1 - 3 eta, 2 eta) has barycentric coordinates (eta, 1 - 3 eta, eta, eta),
so it is in int T3, and d_101 = p' - v2 lights v2. At 101,
  d_101 = a (-1,0,-1) + eta (-1,0,0) + c (-1,1,-1) + e (0,1,0),  c = 1 - 3 eta - s - e,  a = s + eta + e,
with positive coefficients for e small; the vectors are the edge vectors of T3 at 101 and (v2 - 101)/s. So d_101
lights 101.
Every vertex of K is lit by one of the seven directions. []

### 13.4 Orbit 4: a path of two edges and the antipode of its centre

**Theorem 13.4 (ORB4-7).** Let T4 = conv(000, 001, 010, 111) be contained in K, and 100 not in K. Then I(K) <= 7, with
  m_cap = (1, -1, -1),  m_1 = (-1, 1 - eps, -eps^2),  m_2 = (-1, -eps^2, 1 - eps),
  d_001 = (1, 2, -2),  d_010 = (1, -2, 2),  d_111 = (-3, -2, -2),
  d_000 = (1 - s, 1, 1) + eps(-3s, 1, 1) if K has a vertex v_e = (s, 0, 0) with 0 < s < 1, else d_000 = (1, 2, 2),
with eps > 0 small. Barycentric coordinates of T4: lambda_111 = x, lambda_010 = y - x, lambda_001 = z - x,
lambda_000 = 1 + x - y - z.

*Proof.* (i) *Corners.* d_001 = (0,0,-1) + (0,1,-1) + (1,1,0), d_010 = (0,-1,0) + (0,-1,1) + (1,0,1),
d_111 = (-1,-1,-1) + (-1,-1,0) + (-1,0,-1) and (1,2,2) = (0,0,1) + (0,1,0) + (1,1,1) are the sums of the edge vectors
of T4 at 001, 010, 111, 000 (Lemma 11.3(a)). If v_e exists,
  d_000 = (111 - v_e) + eps [(000 - v_e) + (010 - v_e) + (001 - v_e)]
is a positive combination of four vectors of T_{v_e}(K) spanning R^3, so it lights v_e; and for small eps its
coordinates are positive, so it lies in the interior of the positive octant cone(v_e, 010, 001), which is contained in
T_000(K); so it lights 000.
(ii) *Cap.* If y + z - x > 1 for a vertex u = (x, y, z), then u + s(1, -1, -1) with s = (y + z - x - 1)/3 lies on the
plane y + z - x = 1, with barycentric coordinates in conv(001, 010, 111) equal to gamma = x + s > 0 (at 111),
beta = y - x - 2s (at 010), alpha = z - x - 2s (at 001). beta > 0 is equivalent to y + 2(1 - z) > x, which holds since
y > x + (1 - z) >= x; likewise alpha > 0. So the ray meets relint conv(001, 010, 111), and m_cap lights u (Lemma
11.4(a)).
(iii) Q n {y + z - x = 1} = conv(001, 010, 111) (the only corner with y + z - x > 1 is 011, and its three neighbours lie
on the plane) and Q n {x = 0, y + z <= 1} = conv(000, 010, 001); both are in K, so the vertices of K on them are corners.
So every vertex not yet treated has x > 0 and y + z - x < 1.
(iv) *m_1.* Along u + t m_1 the barycentric coordinates are lambda_111 = x - t, lambda_010 = (y - x) + (2 - eps) t,
lambda_001 = (z - x) + (1 - eps^2) t, lambda_000 = (1 + x - y - z) - (2 - eps - eps^2) t. Upper bounds U1 = x,
U2 = (1 + x - y - z)/(2 - eps - eps^2) (both positive); lower bounds L1 = (x - y)/(2 - eps), L2 = (x - z)/(1 - eps^2),
0. For a vertex with x > 0, y + z - x < 1 and z > 0:
* L1 < U1: x - y < (2 - eps) x.
* L2 < U1: equivalent to z > eps^2 x, true for small eps.
* L1 < U2: trivial if x <= y. Otherwise, if z < 1 the inequality at eps = 0, (x - y)/2 < (1 + x - y - z)/2, is strict;
  if z = 1 then 1 + x - y - z = x - y > 0 and the inequality reads 2 - eps - eps^2 < 2 - eps.
* L2 < U2: trivial if x <= z. If x > z and x + y - z < 1, it is strict at eps = 0 (2(x - z) < 1 + x - y - z). If
  x + y - z = 1, then 1 + x - y - z = 2(x - z) and it reads 2 - eps - eps^2 < 2 - 2 eps^2, true for 0 < eps < 1.
So **m_1 lights every such vertex with z > 0 and (x <= z or x + y - z <= 1)** (Lemma 11.5). The symmetry
(x, y, z) -> (x, z, y) preserves T4, 100 and Q, and maps m_1 to m_2; so **m_2 lights every such vertex with y > 0 and
(x <= y or x + z - y <= 1)**.
(v) A vertex with x > 0, y + z - x < 1 missed by both has (z = 0 or (x + y - z > 1 and x > z)) and (y = 0 or
(x + z - y > 1 and x > y)). z = 0 with x + z - y > 1 gives x > 1 + y >= 1, impossible; y = 0 with x + y - z > 1
likewise; the two strict inequalities together give 2x > 2. What remains is y = z = 0: u is on the edge [000, 100].
K n [000, 100] is a segment from 000 not reaching 100, so u = v_e, which is lit by d_000. Every vertex is lit. []

### 13.5 Orbit 5: two opposite parallel edges, with chords

Coordinates: present corners 000, 001, 110, 111; missing 100, 101 (the edge E+ = {x = 1, y = 0}) and 010, 011
(E- = {x = 0, y = 1}). R = conv(000, 001, 110, 111) = Q n {x = y} is in K, and K n {x = y} = R, so the only vertices
of K on the plane x = y are the four corners.

Chords: X = [X0, X1] with X0 = (0, p1, p2), X1 = (1, p1, p2), and Y = [Y0, Y1] with Y0 = (p3, 0, p4), Y1 = (p3, 1, p4).
*Corner constraints.* If p2 is 0 or 1, then 0 < p1 < 1 (otherwise X contains a missing corner); if p4 is 0 or 1, then
0 < p3 < 1. If p1 = 0, then X1 = (1, 0, p2) lies on E+, so 0 < p2 < 1; if p3 = 1, then Y0 = (1, 0, p4) lies on E+, so
0 < p4 < 1.

Symmetries of the pattern: sigma(x, y, z) = (y, x, 1 - z) exchanges 000 <-> 001 and 110 <-> 111, maps the top facet to
the bottom facet and {x > y} to {x < y}; it maps chords to chords with (p1, p2, p3, p4) -> (p3, 1 - p4, p1, 1 - p2), and
its linear part is (a, b, c) -> (b, a, -c). mu(x, y, z) = (1 - y, 1 - x, z) fixes the plane x = y, the half-space
x > y and z, exchanges 001 <-> 111 and 000 <-> 110, maps chords with (p1, p2, p3, p4) -> (1 - p3, p4, 1 - p1, p2), and
has linear part (a, b, c) -> (-b, -a, c).

**Theorem 13.5 (ORB5).** Let K be a polytope in Q with corner set exactly {000, 001, 110, 111}, containing an x-chord X
and a y-chord Y. Then 4 <= I(K) <= 6. The directions are d+ = (-1, 1, h), d- = (1, -1, -h) with h > 0 small
(Lemma 13.6), two directions for the top chain (Section 13.5.2), and the images under sigma of the two directions for
the top chain of sigma(K).

#### 13.5.1 Splitting by the diagonal rectangle

**Lemma 13.6 (R-SPLIT).** For h > 0, d+ lights every u in K with u_x > u_y and u_z < 1 - h(u_x - u_y)/2, and d- every
u in K with u_x < u_y and u_z > h(u_y - u_x)/2.

*Proof.* The ray u + s d+ meets the plane x = y at s = (u_x - u_y)/2 > 0, in the point ((u_x + u_y)/2, (u_x + u_y)/2,
u_z + h s). Here 0 < (u_x + u_y)/2 < 1 (as 0 <= u_y < u_x <= 1) and 0 < u_z + h s < 1 by hypothesis, so the point is in
relint R; Lemma 11.4(a). The same for d- with s = (u_y - u_x)/2 and height u_z - h s. []

Choose 0 < h < min{2(1 - u_z)/(u_x - u_y) : u a vertex with u_x > u_y, u_z < 1} and
h < min{2 u_z/(u_y - u_x) : u a vertex with u_x < u_y, u_z > 0} (finitely many positive numbers). Then d+ and d- light
every vertex of K except the four corners, the set T+ of vertices with z = 1 and x > y, and the set B- of vertices with
z = 0 and x < y. The *top chain* is W = T+ u {001, 111}, the *bottom chain* is B- u {000, 110}; sigma maps the bottom
chain of K onto the top chain of sigma(K), and sigma(K) satisfies the hypotheses of Theorem 13.5 (with chord parameters
(p3, 1 - p4, p1, 1 - p2)). So it suffices to light the top chain of K with two directions; the bottom chain is lit by
the images under (a, b, c) -> (b, a, -c) of the two directions constructed for sigma(K).

#### 13.5.2 The top chain

Let T = K n {z = 1}, which contains the diagonal [001, 111]. T n {y = 0} = [001, a] with a = (a_x, 0, 1), 0 <= a_x < 1
(101 is missing), and T n {x = 1} = [b, 111] with b = (1, b_y, 1), 0 < b_y <= 1. A vertex t of T+ is a (if a_x > 0),
or b (if b_y < 1), or *interior*: 0 < t_y < t_x < 1. If T+ is non-empty, T is 2-dimensional (it contains the diagonal
and a point off it).

The cases are: (i) p1 > 0 and p3 < 1; (ii) p1 = 0; (iii) p3 = 1 and p1 > 0. They are exhaustive.

**Case (i): p1 > 0 and p3 < 1.** Choose
  0 < dl < min(1/2, 1 - a_x, b_y, min over interior vertices t of (1 - t_x) and of t_y),
and directions
  d001 = (dl, p1, p2 - 1) if p2 < 1,   d001 = (dl, p1, -eps) if p2 = 1;
  d111 = (p3 - 1, -dl, p4 - 1) if p4 < 1,   d111 = (p3 - 1, -dl, -eps) if p4 = 1.

*001.* If p2 < 1: d001 = (1 - dl)(X0 - 001) + dl (X1 - 001) with X0 - 001 = (0, p1, p2 - 1), X1 - 001 = (1, p1, p2 - 1)
(independent, as p1 > 0). The plane through 001 and X is phi = 0 with phi = (1 - p2) y + p1 (z - 1) (it vanishes at 001
and on X), and phi(000) = -p1 < 0 < 1 - p2 = phi(111). Lemma 11.6 gives that d001 lights 001. If p2 = 1:
d001 = (1 - dl)(0, p1, 0) + dl (1, p1, 0) + eps (0, 0, -1), a positive combination of X0 - 001, X1 - 001,
000 - 001, which are independent (determinant p1 up to sign); Lemma 11.3(a).
*a* (if a_x > 0). If p2 < 1: d001 = (X1 - a) + kappa (001 - a) with kappa = (1 - dl - a_x)/a_x > 0 (check:
X1 - a = (1 - a_x, p1, p2 - 1), 001 - a = (-a_x, 0, 0)). Both vectors are in T_a(K) and lie in the plane phi = 0 (phi
vanishes on the line {y = 0, z = 1} and on X), and 000, 111 lie strictly on the two sides; Lemma 11.6. If p2 = 1, then
p4 < 1 (the case p2 = p4 = 1 is treated below), and with gamma = eps/(1 - p4) and
beta = (1 - a_x - dl + gamma (p3 - a_x))/a_x (positive for small eps):
  d001 = (dl, p1, -eps) = (X1 - a) + beta (001 - a) + gamma (Y0 - a),
where X1 - a = (1 - a_x, p1, 0), 001 - a = (-a_x, 0, 0), Y0 - a = (p3 - a_x, 0, p4 - 1) are independent (determinant
p1 a_x (1 - p4) up to sign); Lemma 11.3(a).
*111.* If p4 < 1: d111 = (1 - dl)(Y1 - 111) + dl (Y0 - 111) with Y1 - 111 = (p3 - 1, 0, p4 - 1), Y0 - 111 =
(p3 - 1, -1, p4 - 1) (independent, as p3 < 1). The plane through 111 and Y is psi = 0 with
psi = (1 - p4)(x - 1) - (1 - p3)(z - 1), and psi(110) = 1 - p3 > 0 > -(1 - p4) = psi(001); Lemma 11.6. If p4 = 1:
d111 = (1 - dl)(Y1 - 111) + dl (Y0 - 111) + eps (110 - 111) = (p3 - 1, -dl, -eps), with Y1 - 111 = (p3 - 1, 0, 0),
Y0 - 111 = (p3 - 1, -1, 0), 110 - 111 = (0, 0, -1) independent (determinant p3 - 1 up to sign); Lemma 11.3(a).
*b* (if b_y < 1). If p4 < 1: d111 = (Y0 - b) + kappa' (111 - b) with kappa' = (b_y - dl)/(1 - b_y) > 0 (check:
Y0 - b = (p3 - 1, -b_y, p4 - 1), 111 - b = (0, 1 - b_y, 0)); both lie in the plane psi = 0, which contains b, and 110,
001 lie strictly on its two sides; Lemma 11.6. If p4 = 1, then p2 < 1, and with gamma' = eps/(1 - p2) and
beta' = (b_y - dl - gamma' (p1 - b_y))/(1 - b_y) (positive for small eps):
  d111 = (p3 - 1, -dl, -eps) = (Y0 - b) + beta' (111 - b) + gamma' (X1 - b),
where Y0 - b = (p3 - 1, -b_y, 0), 111 - b = (0, 1 - b_y, 0), X1 - b = (0, p1 - b_y, p2 - 1) are independent
(determinant (p3 - 1)(1 - b_y)(p2 - 1)); Lemma 11.3(a). (This is the image of the computation at a under mu.)
*Interior vertices t* (0 < t_y < t_x < 1). Here T is 2-dimensional and Lemma 11.10 applies to T' = proj T.
* If p2 < 1: for xi in (t_x + dl, 1) (non-empty, as dl < 1 - t_x) the point k = (xi, p1, p2) of X gives
  d001 = (k - t) + (w, 0) with w = (t_x + dl - xi, t_y), and w_x < 0 < w_y; by Lemma 11.10(a), w is in int T_{t'}(T'),
  and d001 lights t by Lemma 11.7.
* If p4 < 1: for small eta > 0 the point k = (p3, eta, p4) of Y gives d111 = (k - t) + (w, 0) with
  w = (t_x - 1, t_y - dl - eta). By Lemma 11.10(b) with y = t_y - dl - eta, w = al (-t') + be ((1,1) - t') with
  al = (1 - t_x)(1 - dl - eta)/D and be = (t_y - t_x (dl + eta))/D, D = t_x - t_y; al > 0 as dl + eta < 1, and be > 0
  for eta small, since t_x dl < t_y (dl < t_y and t_x < 1). So d111 lights t by Lemma 11.7.
* If p2 = p4 = 1 (the *planar case*): both chords lie in T, so T is a facet of K containing the diagonal, X and Y. Then
  0 < p1 < 1 and 0 < p3 < 1. We show that the planar direction w1 = (dl, p1) lights 001', a' and every interior t' in
  the polygon T', and w2 = (p3 - 1, -dl) lights b' and 111'; by Lemma 11.8, d001 = (dl, p1, -eps) and
  d111 = (p3 - 1, -dl, -eps) then light these vertices in K (this covers 001, 111, a and b once more).
  Outer normals of T' (Remark 2.9). At 001' = (0,0): T' contains (0, p1) and (p3, 0), so N = {n_x <= 0, n_y <= 0},
  and w1.n = dl n_x + p1 n_y < 0 on N \ {0}. At 111' = (1,1): T' contains (1, p1) and (p3, 1), so N = {n_x >= 0,
  n_y >= 0}, and w2.n = (p3 - 1) n_x - dl n_y < 0 on N \ {0}. At a vertex t' with t_x > t_y: every outer normal n
  satisfies n_x >= 0 >= n_y. Indeed, n.(q - t') <= 0 for q = (0,0) and (1,1) gives n.t' >= 0 and
  n_x (1 - t_x) + n_y (1 - t_y) <= 0. If n_y > 0, the second gives n_x < 0 and t_x < 1, so
  |n_x| (1 - t_x) >= n_y (1 - t_y), i.e. |n_x|/n_y >= (1 - t_y)/(1 - t_x) > 1; and the first gives
  |n_x| t_x <= n_y t_y, so t_y > 0 and |n_x|/n_y <= t_y/t_x < 1, a contradiction. So n_y <= 0, and then n.t' >= 0
  with t_x > 0 gives n_x >= 0.
  Interior t': n = (0, -1) would give t_y = min y = 0, and n = (1, 0) would give t_x = 1; so every non-zero normal is a
  positive multiple of (1, -eta) with eta > 0. As (1, p1) is in T', (1 - t_x) - eta (p1 - t_y) <= 0, so p1 > t_y and
  eta >= (1 - t_x)/(p1 - t_y) > dl/p1 (since p1 (1 - t_x) > dl p1 > dl (p1 - t_y)); hence w1.(1, -eta) = dl - p1 eta
  < 0.
  a' = (a_x, 0), 0 < a_x < 1: n = (1, 0) would give a_x = 1, so every non-zero normal is a positive multiple of
  (nu, -1) with nu >= 0; (1, p1) in T' gives nu (1 - a_x) - p1 <= 0, so nu <= p1/(1 - a_x) < p1/dl, and
  w1.(nu, -1) = dl nu - p1 < 0.
  b' = (1, b_y), 0 < b_y < 1: n = (0, -1) would give b_y = 0, so every non-zero normal is a positive multiple of
  (1, -eta) with eta >= 0; (p3, 0) in T' gives (p3 - 1) + eta b_y <= 0, so eta <= (1 - p3)/b_y, and
  w2.(1, -eta) = (p3 - 1) + dl eta <= (1 - p3)(dl/b_y - 1) < 0, as dl < b_y.
So in Case (i) every vertex of the top chain is lit by d001 or d111.

**Case (ii): p1 = 0.** Then X lies on y = 0, X1 = (1, 0, p2) is on E+ and 0 < p2 < 1. The polytope
P_X = conv(R u {X1}) is in K and projects along e3 onto the triangle {0 <= y <= x <= 1}. Directions:
  d001 = lex(-e3; e1; e2) = (eps, eps^2, -1),
  d111 = lex(-e3; -e1; -e2) = (-eps, -eps^2, -1) if p3 < 1,  d111 = lex(-e3; -e2; -e1) = (-eps^2, -eps, -1) if p3 = 1.
*Interior t.* t' lies in the interior of the projection of the 3-dimensional polytope P_X, so the vertical line through
t meets int P_X, at a point below t (int K is in int Q, so its height is < 1). So -e3 lights t, and since int T_t(K) is
open, d001 and d111 light t for small eps.
*a* (0 < a_x < 1). K n {y = 0} contains 000, 001, a and X1; in its (x, z)-coordinates the segment from (0, 1) to
(1, p2) passes x = a_x at height 1 - a_x (1 - p2) < 1, so K contains a vertical segment below a and -e3 is in T_a(K):
every facet normal m at a has m_z >= 0. If m_z = 0, the linear form (m_x, m_y) is maximal over proj K at a' = (a_x, 0),
which is in the relative interior of the segment from (0,0) to (1,0) (projections of 000 and X1), so m_x = 0, and
m_y < 0 as proj K contains (1,1): m is a positive multiple of -e2. For d001 = lex(-e3; e1; e2): if m_z > 0 the first
entry -m_z is negative; if m = -c e2 the triple is (0, 0, -c). Lemma 11.9: d001 lights a.
*b* (0 < b_y < 1). K n {x = 1} contains 110, 111, b and X1; the segment from 111 to X1 passes y = b_y at height
p2 + b_y (1 - p2) < 1, so every facet normal m at b has m_z >= 0; if m_z = 0, b' = (1, b_y) is in the relative interior
of the segment from (1,0) to (1,1) (projections of X1 and 110), so m is a positive multiple of e1. For both forms of
d111 the triple of a normal c e1 is (0, -c, 0) or (0, 0, -c); Lemma 11.9: d111 lights b.
*001.* (eps, eps^2, -1) = alpha (0,0,-1) + beta (X1 - 001) + gamma (Y1 - 001) with gamma = eps^2,
beta = eps - eps^2 p3 > 0, alpha = 1 + beta (p2 - 1) + gamma (p4 - 1) > 0 (eps small); here X1 - 001 = (1, 0, p2 - 1),
Y1 - 001 = (p3, 1, p4 - 1), and with (0,0,-1) = 000 - 001 the three are independent (determinant -1). Lemma 11.3(a).
*111.* If p3 < 1: (-eps, -eps^2, -1) = alpha (0,0,-1) + beta (X1 - 111) + gamma (Y1 - 111) with gamma = eps/(1 - p3),
beta = eps^2, alpha = 1 + beta (p2 - 1) + gamma (p4 - 1) > 0; X1 - 111 = (0, -1, p2 - 1), Y1 - 111 = (p3 - 1, 0, p4 - 1),
(0,0,-1) = 110 - 111, determinant 1 - p3. If p3 = 1: (-eps^2, -eps, -1) = alpha (0,0,-1) + beta (X1 - 111) +
gamma (001 - 111) with gamma = eps^2, beta = eps - eps^2, alpha = 1 - beta (1 - p2) > 0; 001 - 111 = (-1, -1, 0),
determinant 1. Lemma 11.3(a).

**Case (iii): p3 = 1 and p1 > 0.** mu(K) has chord parameters (1 - p3, p4, 1 - p1, p2) = (0, p4, 1 - p1, p2), so it is
in Case (ii) with third parameter 1 - p1 < 1. Its directions (eps, eps^2, -1) and (-eps, -eps^2, -1) light its top
chain, which is the image under mu of the top chain of K (mu preserves z = 1 and x > y). Mapping back by
(a, b, c) -> (-b, -a, c):
  d001 = (eps^2, eps, -1) (lights 001, a and the interior vertices),  d111 = (-eps^2, -eps, -1) (lights 111, b and the
  interior vertices).

The cases are exhaustive, and in each the top chain is lit by two directions. With the two directions for the bottom
chain (Section 13.5.1) and d+, d-, six directions light K. The lower bound: the four corners are pairwise antipodal. []

*Where the chords enter.* They make T_001(K) and T_111(K) wide enough for Lemma 11.6 and supply the points k of Lemma
11.7 for the interior vertices. Without them the theorem fails: the parallelepiped of Example 9.3 is in orbit 5 and has
I = 8 (its top face is B, whose tangent cone at (0,0) is only the cone generated by (3,1) and (1,7)).

### 13.6 Orbit 6: the tetrahedral orbit

Let T6 = conv(000, 011, 101, 110). For a corner c of the other class (111, 100, 010, 001) let F_c be the facet of T6
facing c and Delta_c the open corner region of Q beyond it: Delta_111 = Q n {x + y + z > 2}, Delta_100 =
Q n {x - y - z > 0}, Delta_010 = Q n {y - x - z > 0}, Delta_001 = Q n {z - x - y > 0}. T6 = {x <= y + z, y <= x + z,
z <= x + y, x + y + z <= 2}, so Q \ T6 is the union of the four Delta_c.

**Lemma 13.7 (CAP).** For each c in {100, 010, 001, 111}, -sig_c lights every point of K in Delta_c.

*Proof.* c = 100, -sig_c = (-1, 1, 1): for u with g = u_x - u_y - u_z > 0, the ray u + s(-1, 1, 1) meets x = y + z at
s = g/3, in (u_x - s, u_y + s, u_z + s). Its y- and z-coordinates are positive and their sum is u_x - s < 1, so the point
is in relint F_100 = {(y + z, y, z) : y, z > 0, y + z < 1}; Lemma 11.4(a). The coordinate permutations exchanging x with
y and x with z preserve T6 and give c = 010 and 001. c = 111, -sig_c = (-1,-1,-1): s = (sum u - 2)/3 > 0 and the point
u - s(1,1,1) lies on x + y + z = 2 with all coordinates u_i - s < 1 (and > 0, as u_i >= sum u - 2 = 3s), which is
relint F_111. []

**Lemma 13.8 (NEIGHBOUR-CAP).** Let 0 < al < 1. The directions D_011 = (al, -1, -1), D_101 = (-1, al, -1),
D_110 = (-1, -1, al) light 011, 101, 110 respectively; and D_011 lights every point u of K in Delta_111 with u_x < 1 and
al (sum u - 2) < (2 - al)(1 - u_x) (likewise D_101 with y, and D_110 with z).

*Proof.* D_011 = (1 - al/2)(000 - 011) + (al/2)(101 - 011) + (al/2)(110 - 011), a positive combination of the three
edge vectors of T6 at 011 (Lemma 11.3(a)). For u in Delta_111 the ray u + s D_011 meets x + y + z = 2 at
s = (sum u - 2)/(2 - al) > 0, in (u_x + al s, u_y - s, u_z - s); the last two coordinates are < 1, and u_x + al s < 1 is
the hypothesis. So the point is in relint F_111 (all coordinates < 1 on the plane x + y + z = 2); Lemma 11.4(a). The
permutations of coordinates give D_101 and D_110. []

**Theorem 13.9 (ORB6-7).** Let K be a polytope with T6 contained in K, K in Q and 111 not in K (the other corners 100,
010, 001 may or may not be in K). Then I(K) <= 7, with
  (1,1,1), (al,-1,-1), (-1,al,-1), (-1,-1,al), (-1,1,1), (1,-1,1), (1,1,-1),
al = (1/2) min(1/2, min over vertices u of K in Delta_111 and coordinates j with u_j < 1 of (1 - u_j)/(sum u - 2)) (al =
1/4 if there is no such vertex).

*Proof.* (1,1,1) = (1/2)(011 + 101 + 110) - 000 is a positive combination of the edge vectors of T6 at 000, so it lights
000; Lemma 13.8 lights 011, 101, 110 (al <= 1/4 < 1). A vertex of K in T6 is a vertex of T6, i.e. one of these four
corners; every other vertex lies in some Delta_c. In Delta_100, Delta_010, Delta_001 (including the corners 100, 010,
001 if present) it is lit by (-1,1,1), (1,-1,1), (1,1,-1) (Lemma 13.7). A vertex u in Delta_111 is not 111, so some
u_j < 1, and al (sum u - 2) <= (1 - u_j)/2 < (2 - al)(1 - u_j); Lemma 13.8 with the direction tilted in coordinate j
lights u. []

---------------------------------------------------------------------------------------------------

## 14. Minimal parallelepipeds: Theorem MB and condition (P)

### 14.1 The volume formula

For a convex body K let D = K - K and w_K(u) = h_K(u) + h_K(-u) = h_D(u) (the width in direction u), and let
L = {u : w_K(u) <= 1} = D° (the polar body of D; compact, as 0 is in int D).

**Lemma 14.1.** A parallelepiped {x : a_m <= u_m.x <= b_m, m = 1, 2, 3} (u_1, u_2, u_3 independent) has volume
prod_m (b_m - a_m)/|det U|, U the matrix with rows u_m. If it contains K, then b_m - a_m >= w_K(u_m), with equality for
all m exactly when it is the intersection of the three slabs of minimal width with these normals; so the least volume of
a parallelepiped containing K with normals u_m is prod_m w_K(u_m)/|det U|, and the least volume of any parallelepiped
containing K is 1/max{|det(u_1, u_2, u_3)| : u_m in L}. The maximum exists, and a parallelepiped of least volume is
circumscribed (it meets all six facets).

*Proof.* x -> Ux maps the parallelepiped onto the box prod [a_m, b_m], with Jacobian |det U|. Containing K means
b_m >= h_K(u_m) and a_m <= -h_K(-u_m). The expression prod w_K(u_m)/|det U| is invariant under scaling each u_m, so we
may take w_K(u_m) = 1, i.e. u_m on the boundary of L; and |det| is maximal over the compact set L^3 at some triple, with
positive value, at which (as scaling up a u_m inside L increases |det|) each w_K(u_m) = 1. At a minimiser each slab has
minimal width, so it touches K on both sides. []

### 14.2 Theorem MB

**Theorem 14.2 (MB).** Let 0 <= s < 1. Every parallelepiped containing conv X_s has volume >= 1, with equality only for
Q. Consequently, if conv X_s is contained in K and K in Q, then Q is the unique minimal-volume parallelepiped containing
K; and a parallelepiped K with conv X_s in K in Q equals Q.

*Proof.* Let K_s = conv X_s, D_s = K_s - K_s, p = (s, 1, s), q = (1 - s, -1, 1 - s), and
  P_s = {x : |x_i| <= 1 (i = 1, 2, 3), |p.x| <= 1 + s, |q.x| <= 2 - s}.
(a) *P_s is contained in D_s.* At the corners of [-1,1]^3, p.x = s(x_1 + x_3) + x_2 equals 1 + 2s at (1,1,1) and is at
most 1 at the other seven, and q.x = (1 - s)(x_1 + x_3) - x_2 equals 3 - 2s at (1,-1,1) and is at most 1 at the other
seven. So for 0 < s the plane p.x = 1 + s cuts off exactly the corner (1,1,1), meeting its three edges at (0,1,1),
(1,1,0), (1, 1 - s, 1); for s < 1 the plane q.x = 2 - s cuts off exactly (1,-1,1), meeting its edges at (0,-1,1),
(1,-1,0), (1,-s,1); and the planes p.x = -(1 + s), q.x = -(2 - s) cut off the opposite corners symmetrically. With
sigma = x_1 + x_3, the closed regions cut off are: p-cut {x_2 >= 1 + s - s sigma}, which forces sigma >= 1 (as x_2 <= 1);
q-cut {x_2 <= (1 - s) sigma - 2 + s}, which forces sigma >= 1 (as x_2 >= -1); their mirror images force sigma <= -1.
The p- and q-cut together would need 1 + s - s sigma <= (1 - s) sigma - 2 + s, i.e. sigma >= 3, impossible; every other
pair is separated by sigma >= 1 versus sigma <= -1. So the cut regions are pairwise disjoint, and P_s is the convex
hull of the uncut corners and the triangle vertices: up to central symmetry, of
  (1,1,-1) = b11 - t00,  (-1,1,1) = t01 - b10,  (0,1,1) = t11 - b10,  (1,1,0) = t11 - t00,  (1,1-s,1) = t11 - b,
  (0,-1,1) = t10 - b11,  (1,-1,0) = t10 - t01,  (1,-s,1) = t10 - b,
with t_ij = (i, j, 1), b = (0, s, 0), b10 = (1,0,0), b11 = (1,1,0) the points of X_s (for s = 0 the p-cut is empty and
(1,1-s,1) = (1,1,1) is itself an uncut corner; the list still contains every vertex of P_0). All these points and their
negatives are in D_s, which is convex; so P_s is in D_s.
(b) Hence L = D_s° is contained in P_s° = conv(+-e1, +-e2, +-e3, +-p^, +-q^) with p^ = p/(1 + s), q^ = q/(2 - s) (the
polar of {x : a_i.x <= 1} is conv(a_i)).
(c) *Determinants of vertex triples of P_s°.* Triples with two parallel vectors have determinant 0. (e1, e2, e3): 1.
(e_i, e_j, p^): |p^_k| for the remaining index k, i.e. s/(1 + s) or 1/(1 + s), both < 1 for s > 0 (for s = 0, p^ = e2
and the triple is a coordinate frame). (e_i, e_j, q^): (1 - s)/(2 - s) or 1/(2 - s), both < 1 as s < 1.
(e_i, p^, q^): p x q = (1, 0, -1), so |det| <= 1/((1 + s)(2 - s)) <= 1/2. So the maximum of |det| over vertex triples
of P_s° is 1, attained only at coordinate frames (+-e_a, +-e_b, +-e_c) with {a, b, c} = {1, 2, 3}.
(d) *Uniqueness over P_s°.* det is linear in each argument, so |det| <= 1 on (P_s°)^3. Let (u1, u2, u3) in (P_s°)^3 have
|det| = 1 and write u1 = sum lam_v v as a convex combination of vertices with lam_v > 0 on a support S1. Each
|det(v, u2, u3)| <= 1 and the weighted mean has modulus 1, so det(v, u2, u3) = det(u1, u2, u3) for all v in S1.
Repeating for u2 and u3: for all v1 in S1, v2 in S2, v3 in S3, (v1, v2, v3) is a maximising vertex triple with the same
sign, hence a coordinate frame. If S1 contained v != v', namely +-e_a and +-e_a': for a != a' the axes of v2, v3 would
have to be [3] \ {a} and [3] \ {a'} at once, impossible; for a = a', v' = -v and the two determinants would have
opposite signs. So |S1| = |S2| = |S3| = 1 and (u1, u2, u3) is a coordinate frame. The coordinate frames lie in L
(w_{K_s}(e_i) = 1, as X_s has points with each coordinate equal to 0 and to 1). So the maximum over L^3 is 1, attained
only at coordinate frames.
By Lemma 14.1 every parallelepiped containing K_s has volume >= 1, with equality only if its normals are the coordinate
vectors and its slabs have minimal width, i.e. only for Q. If K_s is in K and K in Q, every parallelepiped containing K
contains K_s, so has volume >= 1 = vol Q, with equality only for Q. If moreover K is a parallelepiped, K contains K_s, so
vol K >= 1, and K in Q forces K = Q. []

*Remark.* By Lemma 4.1, a body with nu(K) >= 7 is sandwiched, after an affine map, as conv X_s in K in Q with s in
[0, 1/2]; Theorem 14.2 shows that this Q is then the unique minimal-volume parallelepiped of K, and it has at least six
vertices in K. So the bodies of Theorem 4.5 are exactly the bodies whose (unique) minimal-volume parallelepiped has the
corner pattern of Proposition 12.1(b), (c).

### 14.3 First-order minimality is condition (P)

Let K touch all six facets of Q. For a 3 x 3 matrix V with rows v_1, v_2, v_3 and small t >= 0, let P(t) be the
smallest parallelepiped containing K with facet normals the rows e_i + t v_i of I + tV (Lemma 14.1); P(0) = Q. We call Q
*first-order minimal* for K if for every V the right derivative of vol P(t) at t = 0 is >= 0. A minimal-volume
parallelepiped is first-order minimal (vol P(t) >= vol P(0) for all t).

**Condition (P).** For each i = 1, 2, 3, K contains a segment [q, q + e_i] (a unit chord parallel to e_i).

**Theorem 14.3.** Q is first-order minimal for K if and only if K satisfies (P).

*Proof.* For a convex body K and vectors u != 0, v, the right derivative of t -> h_K(u + t v) at t = 0 is
max{v.x : x in F_K(u)}: it is at least this, since h_K(u + t v) >= (u + t v).x = h_K(u) + t v.x for x in F_K(u); and if
x_t in K attains h_K(u + t v), then h_K(u + t v) <= h_K(u) + t v.x_t, and every limit point of x_t as t -> 0+ lies in
F_K(u) (by compactness and continuity), so the limsup of v.x_t is at most the maximum.
Let F_i^+ = K n {x_i = 1} = F_K(e_i) and F_i^- = K n {x_i = 0} = F_K(-e_i) (non-empty). By Lemma 14.1,
log vol P(t) = sum_i log w_K(e_i + t v_i) - log |det(I + tV)|, with w_K(e_i) = 1 and det(I + tV) = 1 + t tr V + O(t^2).
The right derivative of w_K(e_i + t v) is max over x in F_i^+ of v.x plus max over y in F_i^- of (-v).y, that is
max over (x, y) in F_i^+ x F_i^- of v.(x - y). As x_i - y_i = 1, v.(x - y) = v_i + v'.(x' - y'), where ' denotes the two
coordinates other than i. Hence
  d/dt log vol P(t) at 0+ = sum_i phi_i(v_i'),  phi_i(v') = max{v'.(x' - y') : x in F_i^+, y in F_i^-},
and phi_i is the support function of the compact convex set D_i = proj(F_i^+) - proj(F_i^-) in R^2. The derivative is
>= 0 for all V if and only if each phi_i is >= 0 on R^2 (take v_j' = 0 for j != i), if and only if 0 is in each D_i (a
compact convex set not containing 0 is strictly separated from it by some v', with phi_i(v') < 0), if and only if for
each i some x in F_i^+ and y in F_i^- have x' = y', i.e. x = y + e_i: the chord [y, y + e_i] is in K. []

**Corollary 14.4.** Let P be a minimal-volume parallelepiped containing a convex body K (it exists by Lemma 14.1). Then
P is circumscribed about K, and K contains a full-length chord of P in each of the three edge directions of P. The same
holds whenever P is circumscribed and first-order minimal.

*Proof.* Lemma 14.1 and Theorem 14.3, after an affine map taking P to Q (first-order minimality and chords are affine
notions). []

---------------------------------------------------------------------------------------------------

## 15. Proof of Theorem 9.1 and of Corollary 9.2

### 15.1 Assembly

**Theorem 15.1 (refined form of Theorem 9.1).** Let K be a convex body and P a parallelepiped containing K and
touching K on all six facets; map P affinely to Q, and let C be the set of corners in K.
(a) If |C| >= 5 (any convex body): I(K) = 8 if C = V(Q) (then K = Q); I(K) = 7 if |C| = 7, or if |C| = 6 with the two
missing corners adjacent and K meeting their edge; I(K) <= 6 otherwise (= 6 for |C| = 6).
(b) If |C| = 4 and K is a polytope: I(K) <= 6 in orbit 1, and in orbit 5 when K has unit chords in the two edge
directions transverse to its two edges; I(K) <= 7 in orbits 2, 3, 4 and 6.
In all cases covered, I(K) = 8 only for K = P.

*Proof.* The hypotheses, I, and the presence of unit chords are invariant under affine maps and under the symmetries of
Q, so by Lemma 10.1 we may take C to be the representative of its orbit in Table 10.2.
|C| = 8, |C| = 7, and |C| = 6 with adjacent missing pair and edge met: Proposition 12.1.
|C| = 6, adjacent missing pair, edge avoided: Theorem 12.2. Face-diagonal and space-diagonal missing pairs: Corollary
12.4 (FD6, SD6).
|C| = 5: alpha, Theorem 12.7; beta, Theorem 12.5; gamma, Corollary 12.4.
|C| = 4: orbit 1, Theorem 13.1 (K contains the facet x = 0, meets the facet x = 1 because P is circumscribed, and misses
110 and 101); orbit 2, Theorem 13.2; orbit 3, Theorem 13.3; orbit 4, Theorem 13.4 (in each, conv C is in K and the
named corner is missing); orbit 5, Theorem 13.5 (the corner set is exactly {000, 001, 110, 111}, and the side
condition gives the x- and y-chords, these being the edge directions transverse to the edges [000, 001] and
[110, 111]); orbit 6, Theorem 13.9.
The only case with I(K) = 8 is C = V(Q), i.e. K = Q = P. (That "K = P" and "K is a parallelepiped" agree in the cases of
Proposition 12.1(b), (c) also follows from Theorem 14.2: a parallelepiped K with conv X_s in K in Q is Q.) []

*Proof of Theorem 9.1.* Theorem 15.1: for |C| >= 4 every bound obtained is at most 7 except for K = P, where I(P) = 8.
For |C| = 4 the polytope hypothesis is used in Section 13; for |C| >= 5 the proofs of Section 12 and Proposition 12.1
apply to every convex body. The side condition is used only in orbit 5; its parenthetical claim is Corollary 14.4. []

*Remark 15.2 (a second route for polytopes with |C| >= 5).* Theorems 13.2, 13.4 and 13.9 assume only that a
4-corner configuration lies in K and that one named corner is missing, and Theorem 13.1 assumes only a facet in K and a
missing diagonal pair on the opposite facet. Every orbit with 5 to 7 corners contains such a configuration: one missing
corner c, or a missing adjacent pair {c, c'}: the claw at -c, whose centre and three neighbours are at distance 3 and 2
from c, so that none of them is c or c' (c' is at distance 1 from c), with the antipode c of its centre missing
(Theorem 13.2). Missing
face-diagonal pair {c, c'}: the four corners of the class not containing c, c' (Theorem 13.9 with c in the role of
111). Missing space-diagonal pair {c, -c}: a neighbour v of c, its antipode -v and its two neighbours other than c, with
c missing (Theorem 13.4). alpha: Theorem 13.1 (the facet z = 1 is present and c0, c2 are a diagonal pair of z = 0).
beta (M = {000, 010, 101}): v = 110 with -v = 001 and neighbours 100, 111, the third neighbour 010 missing (Theorem
13.4). gamma (M = {000, 110, 101}): the class {100, 010, 001, 111} is present and 000 is missing (Theorem 13.9). So for
polytopes the bound I(K) <= 7 for |C| >= 5 also follows from Section 13 alone (but not the bound 6 nor the extension to
convex bodies).

### 15.2 Proof of Corollary 9.2

Let K be a polytope and P a minimal-volume parallelepiped containing K (Lemma 14.1) with at least four vertices in K.
By Corollary 14.4, P is circumscribed and K has full-length chords in all three edge directions of P, so the side
condition of Theorem 9.1 holds whatever C is. Theorem 9.1 gives I(K) <= 7 unless K = P. Hence if I(K) = 8, then K is a
parallelepiped: the equality case holds for this class. Together with I(K) <= 8 for all convex bodies [AHZ26], the
illumination conjecture in R^3 (bound and equality case) therefore remains open only for the bodies not covered: those
whose minimal-volume parallelepipeds all have at most three vertices in K, and, for |C| = 4, convex bodies that are not
polytopes. For |C| >= 5 Theorem 15.1(a) covers all convex bodies. []

### 15.3 Example 9.3

B = conv((0,0), (9/10,3/10), (1,1), (1/10,7/10)) is a parallelogram: (0,0) + (1,1) = (9/10,3/10) + (1/10,7/10). So
K = B x [0,1] is a parallelepiped and I(K) = 8 (Part I, Section 1.1). B is contained in [0,1]^2 and lies between the
lines y = x/3 and y = 7x through (0,0) (its sides at (0,0)), and between the lines through (1,1) of slopes 7 and 1/3
(its sides at (1,1)). Hence B n {x = 0} = B n {y = 0} = {(0,0)} and B n {x = 1} = B n {y = 1} = {(1,1)}. So K is in
Q, touches the six facets of Q, contains the corners 000, 001, 110, 111 and no other corner ((1,0) and (0,1) are not in
B), and K != Q. An x-chord [(0, y, z), (1, y, z)] in K would need (0, y) and (1, y) in B, i.e. y = 0 and y = 1; so there
is none, and likewise no y-chord. (Q is not a minimal-volume parallelepiped of K: vol K = area B = 3/5.)

---------------------------------------------------------------------------------------------------

## 16. Verification

### 16.1 What was checked, and how

The proofs of this part were checked by one independent AI referee pass, which re-derived every case theorem and wrote
its own code in pure Python with exact integer and rational arithmetic (no floating point in any decision), without
importing the authors' scripts; an illumination routine written for an earlier referee pass of Part I was used only as
an independent black box for cross-checks. The referee found no mathematical error in the case theorems and no
counterexample. It reported one statement-level correction (the headline form of Theorem 9.1 without the side condition
is false, by Example 9.3; the statement above is the corrected one) and six minor points, all incorporated here: the
orbit-5 side condition as stated in Theorem 9.1; the two missing inequalities in the planar case of Theorem 13.5 (the
bounds on eta at interior vertices and on nu at a, now written out in Section 13.5.2); the Cramer coefficients in
Lemma 11.10 and Section 13.5.2; condition (P) is not automatic in orbit 1 (no claim of that kind is made here; Theorem
13.1 needs no minimality); Theorem 14.2 cited for "K = P" in Proposition 12.1's cases; and Theorem 13.9 in the form
"T6 in K, 111 not in K".

The computations below are evidence, not proof.

### 16.2 The referee's computations (exact)

* *Static checks.* Enumeration of the 256 corner subsets under the 48 symmetries: 22 orbits (1, 1, 3, 3, 6, 3, 3, 1, 1
  for |C| = 0, ..., 8). Theorem 14.2: exact hull of X_s - X_s, polar vertices and all vertex triples for s = 0, 1/10,
  1/4, 1/2, 2/3, 9/10, 99/100, 999/1000, 9999/10000 (and s = 1): maximum |det| = 1, exactly 8 maximising triples, all
  coordinate frames; the polar vertices are +-e_i, +-p^, +-q^. Parallelepipeds inside Q: over 80,736 affine maps and all
  assignments of four corners of Q to four affinely independent vertex labels, no parallelepiped K != Q in Q has four
  non-coplanar corners of Q as vertices. Cross-check of the referee's illumination routine against the earlier one on
  seven known bodies (cube 8, conv X_{1/3} 7, tetrahedron 4, octahedron 6, triangular prism 6, square pyramid 5, the body
  of Example 9.3 8) and 300 random bodies: all agree.
* *Second route (Remark 15.2).* For every orbit with 5 to 7 corners, the direction systems of the 4-corner theorems
  applied to a sub-configuration lit every vertex of every sampled body in that orbit (0 failures).
* *Random bodies per class.* Random rational polytopes with the exact corner set, touching all six facets, with points
  near missing corners at sup-distance 1/2 to 1/1000 (on edges, facets, and generic), on edges, facet diagonals, space
  diagonals and facets of Q, interior points and unit chords. For each body: the exact illumination number and the
  proof's own directions (margins computed exactly from the body; infinitesimal tilts by the exact lexicographic test of
  Lemma 11.9). Bodies per class: claw 18,288; orbit 3 18,439; orbit 4 18,873; tetrahedral 16,938; facet 14,075; orbit 5
  with both chords 9,112 (all nine occurring pairs of top/bottom chord cases); orbit 5 without chord constraint 21,831;
  alpha 7,669; FD6 8,185; SD6 10,295; gamma 9,309; adjacent pair, edge avoided 42,921; adjacent pair, edge met 29,134;
  beta, edge met 24,011; beta, edge avoided 41,861; seven corners 10,600. In every class the illumination number never
  exceeded the bound of Table 10.2. The proof directions lit every vertex of every body in all classes except as
  follows. For "adjacent pair, edge avoided" and "beta, edge avoided" the counts combine two runs: the final run (23,936
  and 23,128 bodies) had 0 direction failures; the other run (18,985 and 18,733 bodies) reported 192 and 157 direction
  failures, while all its illumination numbers were within the bound. The failures of that run came from the test code,
  which evaluated the tilt parameter as lam = 0, outside the admissible range 0 < lam. An independent recheck (a third
  code base) found that all 24 logged failing bodies satisfy the hypotheses, are lit with admissible tilts, and with
  lam = 0 reproduce the logged unlit sets exactly; 30,000 fresh bodies in each of the two classes, and 10,000 in each
  other class of Table 10.2 that has a direction recipe, then gave 0 direction failures.
  Controls (deliberately wrong direction systems) failed on hundreds to tens of thousands of bodies per class.
* *Orbit 5 experiment.* Among the 21,831 orbit-5 bodies sampled without chord constraint, 4,193 have I = 8, and all of
  these are parallelepipeds without either unit chord; every sampled body with both chords has I <= 6; one body has
  I = 7, and it has a y-chord only.
* *Boundary cases.* 325,283 bodies with vertices placed exactly on the seams of the proofs (r_i = 1/2 planes and facet
  diagonals for Theorem 13.2; planes such as x + y - z = 1 for Theorem 13.4; y + z = 1, z = x, the diagonal (r, 1, r)
  and the edge (1, s, 1) for Theorem 13.3; the cap planes for Theorem 13.9; x = y and chords on facets for Theorem 13.5;
  the edges l_10, l_01 for Theorem 13.1): claw 60,969; orbit 3 57,027; orbit 4 62,820; tetrahedral 74,151; orbit 5
  25,280 (including 1,029 in the planar case p2 = p4 = 1); facet 45,036. No bound violated, no direction failure.
* *Extended form of Theorem 13.9.* 28,094 bodies from the gamma, FD6 and seven-corner classes containing T6 with 111
  missing: 0 failures.
* *Hill-climbing.* About 200,000 exact evaluations of I in 13 classes, maximising I from truncated-cube starts: maximum
  6 in every class (5 in the tetrahedral orbit); no state above the bound of its class; no body other than a
  parallelepiped with I = 8.
In total the referee computed about 940,000 exact illumination numbers (including a test of an auxiliary lemma not used
in this part).

### 16.3 What has not been done

No human expert has read the proofs; there is no formal verification. The computations check finitely many bodies and
support, but do not replace, the proofs. While preparing this text no step was found that needs more than what is
written. The background facts used without proof are those listed in Part I, Section 8, and the
existence of directional derivatives of support functions (proved in Theorem 14.3).

---------------------------------------------------------------------------------------------------

## 17. What remains open

1. **At most three vertices.** EQ7 (Part I, Section 1.5) for convex bodies all of whose circumscribed parallelepipeds
   (in particular the minimal-volume ones) have at most three vertices in K: the 8 orbits of Table 10.2 with |C| <= 3.
   They contain every smooth body and every generic polytope, and the methods of Sections 12-13 have no corner
   configuration to work with there.
2. **Six directions in orbits 2, 3, 4 and 6.** The bound proved there is 7; every computation (Section 16) found
   I <= 6 (I <= 5 in orbit 6). Together with Theorem 15.1, a proof of I <= 6 there would give, for polytopes with
   |C| >= 4 (and the side condition in orbit 5), I(K) <= 6 unless conv X_s is in K for some labelling.
3. **Convex bodies when |C| = 4.** The proofs of Section 13 use margins over the finitely many vertices of a polytope
   (and the lexicographic tilts of Lemma 11.9). Passing to all convex bodies with |C| = 4 needs either pointwise proofs
   as in Section 12 or an approximation statement of the kind discussed in Part I, Proposition 7.6 (I is only upper
   semicontinuous).
4. **Orbit 5 without the side condition.** Whether every convex polytope in orbit 5 with I(K) = 8 is a parallelepiped
   (as in Example 9.3) is not proved.

---------------------------------------------------------------------------------------------------

## References

[AHZ26] D. Aiger, S. Har-Peled, G. Zuzic, Hadwiger's covering conjecture in three dimensions, arXiv:2611.32334
(submitted 24 November 2026), math.MG.

Part I: The equality case of Hadwiger's covering problem in R^3 for bodies with seven antipodal points (this draft,
NOTE.md), with its references.
