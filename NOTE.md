# The equality case of Hadwiger's covering problem in R^3 for bodies with seven antipodal points

Lee Marshall

Draft v0.1, 25 November 2026. Status: AI-assisted; not yet read by a human expert (see Section 8). This is a working draft and will be revised.

Mathematical notation is written in plain text (x.y for the inner product, h_K for the support function, and so
on); a LaTeX version will follow.

---------------------------------------------------------------------------------------------------

## Abstract

Aiger, Har-Peled and Zuzic (arXiv:2611.32334) proved that every convex body K in R^3 can be covered by eight smaller
homothetic copies of itself; equivalently, its illumination number satisfies I(K) <= 8. The illumination conjecture
also asserts that I(K) = 8 only when K is a parallelepiped, and this equality case is not treated there. We prove that
if K contains seven pairwise antipodal points, then I(K) = 7 unless K is a parallelepiped, in which case I(K) = 8.
Combined with the bound I(K) <= 8 and the Danzer-Grunbaum theorem on antipodal sets, this reduces the equality case to
the statement that every convex body in R^3 with at most six pairwise antipodal points has I(K) <= 7. We also show that
adding one point outside the cube to a body of the above kind gives a body with I <= 6, and that every polytope with at
most eight vertices and I >= 7 has I pairwise antipodal vertices. The proofs are elementary, and self-contained proofs
of the known classification of six- and seven-point antipodal sets in R^3 are included. The results were obtained with
AI assistance and have not yet been checked by a human expert.

---------------------------------------------------------------------------------------------------

## 1. Introduction

### 1.1 Covering and illumination

Let K be a convex body in R^3, that is, a compact convex set with non-empty interior. Hadwiger's covering problem asks
for the least number of smaller positive homothets lambda K + t (0 < lambda < 1) whose union contains K. Boltyanski's
illumination problem asks for the least number I(K) of directions d such that every boundary point p of K is *lit* by
one of them, meaning that p + t d lies in the interior of K for some t > 0. The two numbers are equal for every convex
body; see the survey of Bezdek and Khan [BK18] for this equivalence and for the history of the problem. We work only
with I(K).

A cube needs eight directions: a direction lights a vertex w of the cube [0,1]^3 only if each of its coordinates has
the sign of the corresponding coordinate of the centre minus w, so no direction lights two vertices. The same holds for
every parallelepiped. The illumination conjecture in R^3 (also attributed to Gohberg-Markus and Boltyanski) states that
I(K) <= 8 for every convex body K in R^3, with equality only for parallelepipeds. Before 2026 the best general bound in
R^3 was 14, due to Prymak [Pry23].

### 1.2 The new upper bound and the open equality case

Aiger, Har-Peled and Zuzic [AHZ26] have proved that every convex body in R^3 can be covered by eight smaller positive
homothets, i.e. I(K) <= 8; according to the abstract of [AHZ26], the proof has been formally verified in Lean 4. Their
abstract treats parallelepipeds separately and uses eight directions for all other bodies as well; it states no bound
below eight for bodies other than parallelepipeds. So the following remains open, to our knowledge:

**Equality case (EC).** If K is a convex body in R^3 and I(K) = 8, then K is a parallelepiped.

Given I(K) <= 8, (EC) is equivalent to: every convex body in R^3 that is not a parallelepiped has I(K) <= 7.

### 1.3 Antipodal points

Two distinct points x, y of K are *antipodal* (in K) if K lies between two distinct parallel planes, one through x and
one through y. No direction lights both points of an antipodal pair (Lemma 2.5), so if K contains m pairwise antipodal
points, then I(K) >= m. Write nu(K) for the largest number of pairwise antipodal points of K; thus I(K) >= nu(K). This
lower bound is well known [BMS97] (to be verified: exact location in the book). Danzer and Grunbaum [DG62] proved that a set in
R^d whose points are pairwise antipodal in its convex hull has at most 2^d points, with equality only for the vertex set
of a parallelotope. Schurmann and Swanepoel [SS06] classified all such sets in R^3; in particular, every seven-point
antipodal set in R^3 is, after an affine map, one of a one-parameter family X_s (Theorem 3.3).

### 1.4 What this note proves

Let Q = [0,1]^3. For 0 <= s <= 1 let

  X_s = {(0,0,1), (1,0,1), (0,1,1), (1,1,1), (0,s,0), (1,0,0), (1,1,0)}.

X_0 is the vertex set of Q minus the vertex (0,1,0); for 0 < s < 1, X_s is the vertex set of Q with the two adjacent
vertices (0,0,0), (0,1,0) replaced by the point (0,s,0) of the edge joining them.

**Theorem 1 (CORE; Theorem 4.5).** Let K be a convex body in R^3 with nu(K) >= 7. Then I(K) = nu(K), and I(K) = 8 if
and only if K is a parallelepiped. Equivalently: if, after an affine map, conv(X_s) is contained in K and K is contained
in Q (for some s in [0, 1/2]), then I(K) = 7 unless K = Q.

The proof gives seven explicit directions; it uses no polytope structure and works pointwise on the boundary of K.
Lemma R (Lemma 4.1) shows that the hypothesis nu(K) >= 7 is equivalent to K being sandwiched between conv(X_s) and the
cube, after an affine map.

**Theorem 2 (ESC; Theorem 5.3).** Let K0 be a convex body with conv(X_s) contained in K0 and K0 contained in Q, let v
be a point outside Q, and let P = conv(K0 u {v}). Then I(P) <= 6, and I(P) <= 5 except possibly when K0 misses both
(0,0,0) and (0,1,0) and 0 <= v_y <= 1.

A version with several outside points (Theorem 5.4, k-ESC) is also proved; it has had one referee pass only (Section 8).

**Theorem 3 (Theorem 8; Theorem 6.1).** Let P be a polytope in R^3 with at most eight vertices. If I(P) >= 7, then P
has I(P) pairwise antipodal vertices, and I(P) = 8 only for parallelepipeds.

### 1.5 Reduction of the equality case

Theorem 1 settles (EC) for all bodies with nu(K) >= 7. Together with I(K) <= 8 [AHZ26] it reduces (EC) to the
following statement.

**EQ7.** Every convex body K in R^3 with nu(K) <= 6 has I(K) <= 7.

**Theorem 4 (Theorem 4.7).** Assume I(K) <= 8 for every convex body K in R^3 [AHZ26]. Then (EC) is equivalent to EQ7.

The proof is short: a body with nu(K) >= 7 is covered by Theorem 1, and a body with nu(K) <= 6 is not a parallelepiped
(a parallelepiped has eight pairwise antipodal vertices). The Danzer-Grunbaum bound nu(K) <= 8 enters through the
classification of seven-point antipodal sets used in Theorem 1 (Section 3).

A stronger statement is

**HARD7.** Every convex body K in R^3 with I(K) >= 7 has nu(K) >= 7.

HARD7 implies EQ7 (if nu(K) <= 6, HARD7 gives I(K) <= 6). By Theorem 1, HARD7 is equivalent to "I(K) >= 7 implies
I(K) = nu(K)" (Corollary 4.6). HARD7 is false one step lower: the prism over a regular pentagon has I = 6 and nu = 4
(Proposition 7.5). In Section 7 we show that HARD7 for polytopes is equivalent to a vertex-deletion statement, GD7
(Theorem 7.2), and that HARD7 for all bodies follows from HARD7 for polytopes and an approximation statement AP_7
(Proposition 7.6). All of these are open.

### 1.6 Relation to the work of Livshyts and Tikhomirov

Livshyts and Tikhomirov [LT17] proved that for every n >= 3 there is delta(n) > 0 such that every convex body B in R^n
with 1 < d_BM(B, cube) <= 1 + delta(n) can be illuminated by 2^n - 1 directions (d_BM the Banach-Mazur distance). In
R^3 this is (EC) for bodies close to the cube. The constant delta(n) is not explicit. Theorem 1 neither implies nor
follows from it. On one side, the bodies conv(X_s), s in [0, 1/2], are fixed non-parallelepipeds forming a compact
family, so their Banach-Mazur distance to the cube is at least 1 + c for some c > 0, and [LT17] reaches them only if
delta(3) >= c. On the other side, bodies close to the cube need not contain seven pairwise antipodal points (for
example, the cube with all eight corners cut off slightly), and Theorem 1 says nothing about them. Where both apply
(bodies close to the cube with seven pairwise antipodal points, such as the cube with a small cap removed at one
vertex), Theorem 1 gives I = 7 exactly, with explicit directions and without a smallness assumption. Similarly, for
the bodies of Theorem 2 that are close to the cube, [LT17] gives I <= 7 while Theorem 2 gives I <= 6 (and <= 5 outside
the residual case). Our results are confined to R^3.

We think of Theorem 1 as a global rigidity statement driven by a combinatorial hypothesis (a seven-point
antipodal set), complementary to the local, metric statement of [LT17].

### 1.7 Organisation

Section 2 collects definitions and elementary facts. Section 3 states the classification of antipodal sets in R^3; the
proofs are in Appendix A. Section 4 proves Theorem 1, Section 5 Theorem 2 and its several-point version, and Section 6
states Theorem 3, whose proof (with the prismatoid Theorem B.1) is in Appendix B. Section 7 contains the reductions,
open problems and computational evidence. Section 8 describes how the results were obtained and checked.

The proofs are written so that each step can be checked line by line; we hope this makes them suitable for
formalisation.

---------------------------------------------------------------------------------------------------

## 2. Preliminaries

### 2.1 Conventions

x.y is the inner product and |x|_inf = max_i |x_i|. For a convex body K and a vector n: h_K(n) = max{n.x : x in K} is
the support function and F_K(n) = {x in K : n.x = h_K(n)} the face of K maximising n. For p in K, the *normal cone* is
N_p(K) = {n : n.p = h_K(n)}, a closed convex cone, with N_p(K) != {0} if and only if p is in bd K; the *tangent cone*
T_p(K) is the closure of {t(y - p) : y in K, t >= 0}. N_p(K) and T_p(K) are polar to each other. A *polytope* is the
convex hull of finitely many points with non-empty interior; V(P) is its vertex set, and for a vertex v, P - v means
conv(V(P) \ {v}). All notions below are invariant under invertible affine maps, which we use freely ("affinely").
A *parallelepiped* is an affine image of the cube.

**Definition 2.1 (lighting).** A direction d (a non-zero vector) *lights* p in bd K if p + t d is in int K for some
t > 0. A finite set of directions *illuminates* K if every boundary point is lit by one of them; I(K) is the least size
of an illuminating set. A set Y of boundary points is *lit* if one direction lights all of Y; two points are
*co-lightable* if {x, y} is lit.

**Definition 2.2 (antipodal).** Distinct points x, y of K are *antipodal in K* if there are two distinct parallel
planes H_x through x and H_y through y with K in the closed slab between them. Equivalently, there is g != 0 with
g.x = h_K(g) and g.y = -h_K(-g); g is a *witness*. A finite set X is an *antipodal set* if every two of its points are
antipodal in conv X. nu(K) is the largest number of pairwise antipodal points of K.

**Definition 2.3.** For a polytope P and a set W of vertices, tau_P(W) is the least number of directions lighting
every vertex in W (as boundary points of P). The *antipodality graph* A(P) has vertex set V(P) and the antipodal pairs
as edges; the *co-lightability graph* C(P) is its complement.

### 2.2 Elementary facts

**Lemma 2.4 (lighting criterion).** For a convex body K, p in bd K and d != 0, the following are equivalent:
(a) d lights p; (b) d is in int T_p(K); (c) d.n < 0 for every n in N_p(K) \ {0}.

*Proof.* (a) => (c): let y = p + t d be in int K and n in N_p(K) \ {0}. Then n.(z - p) <= 0 for all z in K, strictly
at the interior point y (otherwise points of a ball around y would give positive values); so t n.d < 0.
(c) => (b): if d is not in int T_p, there is n != 0 with n.d >= 0 and n.u <= 0 for all u in T_p (a supporting plane of
the closed convex cone T_p through 0); then n is in N_p \ {0}, against (c).
(b) => (a): let C = {t(y - p) : y in K, t >= 0}, a convex cone with closure T_p. A convex set with non-empty interior
has the same interior as its closure, so d is in int C. Pick z in int K. For small eps > 0, d - eps(z - p) is in C,
say equal to s(y - p) with y in K, s >= 0. Then d = (s + eps)(w - p) with w = (s y + eps z)/(s + eps), which is in
int K (a convex combination with positive weight on an interior point). So p + d/(s + eps) = w is in int K. []

**Lemma 2.5 (antipodal = not co-lightable).** For distinct x, y in bd K: x and y are antipodal if and only if no
direction lights both. Consequently pairwise antipodal points need pairwise different directions, and I(K) >= nu(K).

*Proof.* If g is a witness (g in N_x, -g in N_y) and d lights x and y, Lemma 2.4(c) gives g.d < 0 and -g.d < 0.
Conversely, if no direction lights both, the open convex cones int T_x and int T_y (non-empty, as K has interior) are
disjoint by Lemma 2.4(b), so a plane through 0 separates them: there is u != 0 with u <= 0 on T_x and u >= 0 on T_y,
i.e. u in N_x and -u in N_y, a witness. []

**Lemma 2.6 (difference body).** Distinct x, y in K are antipodal if and only if x - y is in bd(K - K). In particular,
two vertices x, y of a polytope P with x - y in int(P - P) are co-lightable.

*Proof.* K - K is a convex body with h_{K-K}(g) = h_K(g) + h_K(-g). The point x - y is on its boundary if and only if
some g != 0 has g.(x - y) = h_K(g) + h_K(-g); since g.x <= h_K(g) and -g.y <= h_K(-g), this holds if and only if both
are equalities. The last sentence follows by Lemma 2.5. []

**Lemma 2.7 (polytopes).** Let P be a polytope and p in bd P, in the relative interior of its minimal face F_p.
(i) N_p(P) is the intersection of the N_v(P) over the vertices v of F_p. So a direction lighting one vertex of F_p
lights p, and I(P) is the least number of directions lighting all vertices of P.
(ii) Every supporting plane through p contains F_p. Hence if x, y are antipodal, every vertex of F_x is antipodal to
every vertex of F_y, and F_x, F_y are disjoint; so nu(P) is the largest number of pairwise antipodal vertices.

*Proof.* (ii) A linear function maximal over P at a relative-interior point of a convex subset of P is constant on that
subset. If x, y are antipodal, the two witness planes contain F_x and F_y respectively. A common point z of F_x and
F_y would satisfy g.z = h_P(g) = -h_P(-g), so P would lie in a plane. Replacing each point of a pairwise antipodal set
by a vertex of its minimal face gives distinct, pairwise antipodal vertices. (i) n is in N_p if and only if F_P(n)
contains p, if and only if (face property) F_P(n) contains F_p, if and only if n is in N_v for every vertex v of F_p.
The lighting statement follows by Lemma 2.4(c). []

**Lemma 2.8 (witness form).** Let X be finite with P = conv X 3-dimensional. Distinct x, y in X are antipodal in P if
and only if some g != 0 has g.x >= g.v >= g.y for all v in X. If x is a vertex of P, "g.x >= g.v for all v in X" is
equivalent to "g.(x - v) >= 0 for the neighbours v of x in the edge graph of P", since the tangent cone of a polytope
at a vertex is generated by the edge directions at that vertex. []

**Remark 2.9 (planar versions).** Definitions 2.1-2.2 and Lemmas 2.4, 2.5, 2.7 hold verbatim for a convex polygon B in
R^2 (with "plane" read as "line"): their proofs use only convexity, separation and the face property. Thus d lights a
vertex v of B if and only if d.n < 0 for every n in N_v(B) \ {0}, i.e. the normal arc of v lies in the open half-circle
{n : n.d < 0}; two points of B are antipodal if and only if their normal arcs N_u, -N_v meet, if and only if no
direction lights both; and I(B) is the least number of directions lighting all vertices of B.

**Lemma 2.10 (planar illumination).** Let B be a convex polygon in R^2. Then I(B) <= 4, and I(B) <= 3 unless B is a
parallelogram. (For a parallelogram I(B) = 4, as its four vertices are pairwise antipodal.)

This is the polygon case of Levi's theorem [Lev55] (I = 4 for parallelograms and 3 for all other planar convex bodies).
Only the polygon case is used, and we include a proof.

*Proof.* Let v_1, ..., v_m be the vertices in cyclic order (m >= 3), with interior angles th_i in (0, pi). The normal
cone at v_i meets the unit circle in a closed arc (a *tile*) of length l_i = pi - th_i in (0, pi); consecutive tiles
share an endpoint (an outer edge normal), and sum l_i = 2 pi. By Remark 2.9, d lights v_i if and only if the tile of
v_i lies in the open half-circle {n : n.d < 0}. A *block* of consecutive tiles of total length < pi is a closed arc of
length < pi, contained in the open half-circle centred at its midpoint u; the direction -u lights every vertex of the
block, and edge points are lit by any direction lighting an endpoint (Lemma 2.7). So I(B) is at most the number of
blocks in any partition of the cyclic tile sequence into blocks.
*Greedy partition.* Start at a tile endpoint x0 and go round: B_1 is the longest run of consecutive tiles from x0 with
total length < pi, B_2 the longest such run after it, and so on until all tiles are used; let k be the number of
blocks. Each block is non-empty (every tile is shorter than pi), and for j < k, |B_j| + (length of the first tile of
B_{j+1}) >= pi by maximality, so |B_j| + |B_{j+1}| >= pi. If k >= 5, then |B_1| + ... + |B_5| > 2 pi, impossible; so
k <= 4 and I(B) <= 4. If k = 4, then |B_1| + |B_2| >= pi, |B_3| + |B_4| >= pi and the total is 2 pi, so
|B_1| + |B_2| = pi, and x0 + pi (the end of B_2) is a tile endpoint.
*Conclusion.* If some tile endpoint x0 has x0 + pi not a tile endpoint, the greedy partition from x0 has at most three
blocks and I(B) <= 3. Otherwise the set of outer edge normals is symmetric under n -> -n, so m = 2j is even, every edge
is parallel to the opposite one, and l_{i+j} = l_i. If j = 2, B is a parallelogram. If j >= 3, the blocks
{1, ..., j-1}, {j, ..., 2j-2}, {2j-1, 2j} have lengths pi - l_j, l_j + l_1 + ... + l_{j-2} = pi - l_{j-1}, and
l_{j-1} + l_j = pi - (l_1 + ... + l_{j-2}), all < pi; so I(B) <= 3. []

**Lemma 2.11 (few vertices).** Let P have n vertices. Then I(P) <= n - mu(C), where mu(C) is the matching number of
the co-lightability graph, and I(P) <= n - 2 if some three vertices form a lit set.
(a) If n <= 7 and I(P) >= 7, then n = 7 and all vertices are pairwise antipodal.
(b) If n = 8 and I(P) >= 7, then C(P) is empty (I = nu = 8), or a star (the seven vertices other than the centre are
pairwise antipodal, and nu = I = 7), or a triangle {a, b, c} that is not a lit set (then I = 7 and nu = 6). The last
case is called an *HT8 configuration*.

*Proof.* By Lemma 2.7(i) it suffices to light the vertices. A co-lightable pair is a lit set, so a matching of C lets
one direction serve two vertices, and a lit triple saves two directions. (a) I <= n forces n = 7 and mu(C) = 0.
(b) Here mu(C) <= 1 and there is no lit triple. A graph without two disjoint edges is empty, a star or a triangle.
Star: the seven non-centres are pairwise antipodal, and one edge of the star saves a direction, so
7 <= nu <= I <= 8 - 1 = 7. Triangle with no lit triple: the lit sets are single vertices and the three edges, any two of
which meet, so I = 8 - 1 = 7, and the largest antipodal vertex set is the largest independent set of C, of size 6
(Lemma 2.7(ii)). Empty: all eight vertices are pairwise antipodal and I = nu = 8. []

**Lemma 2.12 (limits).** If convex bodies P_n converge to a convex body K in the Hausdorff metric and nu(P_n) >= 7
for all n, then nu(K) >= 7.

*Proof.* Let x^n_1, ..., x^n_7 be pairwise antipodal in P_n; pass to a subsequence with x^n_i -> x_i in K. By Lemma
2.6, x^n_i - x^n_j is in bd(P_n - P_n), and P_n - P_n -> K - K. If z = x_i - x_j were in int(K - K), a ball B(z, 2r)
would lie in K - K; once d_H(P_n - P_n, K - K) < r, the ball B(z, r) lies in P_n - P_n (if y in B(z, r) were outside,
a unit vector u with u.y >= h_{P_n - P_n}(u) would give h_{K-K}(u) >= u.z + 2r >= u.y + r > h_{P_n - P_n}(u) + r,
contradicting the distance bound), so x^n_i - x^n_j would be interior for large n. Hence z is in bd(K - K); z != 0
because 0 is interior, so x_i != x_j, and x_i, x_j are antipodal by Lemma 2.6. []

**Lemma 2.13 (prismatoids).** Let K = conv(A x {0} u B x {1}) be 3-dimensional, where each of A, B is a convex
polygon, a segment or a point (every polytope with all vertices on two parallel planes is affinely of this form). For a
top vertex (b, 1) let R_b = {p in R^2 : (p, -1) in int T_(b,1)(K)}; for a bottom vertex (a, 0) let
S_a = {q : (q, 1) in int T_(a,0)(K)}. Write T_B(b) = cone(B - b) and T_A(a) = cone(A - a) (planar tangent cones).
Then
(i) R_b = int((A - b) + T_B(b)) and S_a = int((B - a) + T_A(a));
(ii) a direction lighting a top vertex has d_z < 0 and one lighting a bottom vertex has d_z > 0; every top vertex is
antipodal to every bottom vertex; two top vertices b, b' are antipodal if and only if R_b and R_b' are disjoint, and
two bottom vertices a, a' if and only if S_a and S_a' are disjoint;
(iii) let tau_top, nu_top be the piercing and packing numbers of the family {R_b} (the least number of points meeting
every member; the largest number of pairwise disjoint members), and tau_bot, nu_bot those of {S_a}. Then
I(K) = tau_top + tau_bot and nu(K) = nu_top + nu_bot.

*Proof.* (i) T_(b,1) is the cone generated by the vectors (a - b, -1), a in A, and (b' - b, 0), b' in B. Its section by
the plane z = -1 is conv(A - b) + cone(B - b) = (A - b) + T_B(b). The plane z = -1 meets int T_(b,1) (the cone is
3-dimensional and lies in {z <= 0}), so the section of the interior is the relative interior of the section. Bottom
vertices: the same with z replaced by 1 - z. (ii) The planes z = 1 and z = 0 support K; Lemma 2.4(c) with the normal
e3 at top vertices and -e3 at bottom vertices gives the signs, and the two planes are a witness for every top-bottom
pair. A direction lighting a top vertex can be scaled to (p, -1), so two top vertices are co-lightable if and only if
R_b and R_b' meet; apply Lemma 2.5. (iii) By Lemma 2.7 it suffices to light vertices; top and bottom vertices need
disjoint sets of directions, and within a layer a set of directions (p_i, -1) lights the top vertices if and only if
{p_i} pierces {R_b}. For antipodal vertex sets: every top-bottom pair is antipodal, and within a layer antipodal means
disjoint. []

**Lemma 2.14 (adding points).** Let K0 be a convex body, S a finite set and P = conv(K0 u S).
(i) For p in K0 n bd P: N_p(P) = N_p(K0) n {n : n.(x - p) <= 0 for all x in S}.
(ii) For p in bd P \ K0, the minimal face F_p of P contains a point u of S that is an extreme point of P, and N_p(P)
is contained in N_u(P). If S = {v}, then u = v.

*Proof.* (i) n is in N_p(P) if and only if n.p >= n.y for all y in P, if and only if n.p >= h_K0(n) and n.p >= n.x for
x in S (a linear function on conv(K0 u S) attains its maximum on K0 or on S); the first condition says n is in
N_p(K0), since p is in K0. (ii) F_p is a face of P, so it is the convex hull of its extreme points, which are extreme
points of P and lie in K0 u S. If all of them lay in K0, p would be in K0. So some u in S is an extreme point of P in
F_p. Any n in N_p(P) has F_P(n) containing p, hence (face property) containing F_p and u; so n is in N_u(P). []

---------------------------------------------------------------------------------------------------

## 3. Antipodal sets in R^3

The results of this section are known: Theorem 3.1 is the case d = 3 of the theorem of Danzer and Grunbaum [DG62], and
Theorems 3.2 and 3.3 are Theorems 5 and 6 of Schurmann and Swanepoel [SS06] (to be verified: theorem numbers, read in an
earlier session and not re-read). We include self-contained proofs in Appendix A, for completeness and because a
formal verification needs them; they differ from the published ones (a closed-form treatment of octahedra in Lemmas
A.12-A.17 replaces a figure-based case analysis). Only Theorem 3.3 is used in Sections 4-5; Theorems 3.1 and 3.2 are
used in its proof and in Appendix B.

**Lemma 3.0 (Lemma A.1).** Every point of an antipodal set X is a vertex of conv X.

**Theorem 3.1 (Danzer-Grunbaum in R^3).** An antipodal set in R^3 has at most 8 points, and an antipodal set of 8
points is the vertex set of a parallelepiped. Every antipodal set of at least 7 points has a convex hull with a
parallelogram facet, and all its points off that facet lie on one plane parallel to it.

**Theorem 3.2 (six points).** Every antipodal set of 6 points in R^3 lies on two parallel planes, three points on each.

**Theorem 3.3 (seven points).** Every 7-point antipodal set in R^3 is affinely equivalent to X_s for some s in
[0, 1/2], and every X_s (s in [0, 1]) is an antipodal set. (X_s and X_{1-s} are equivalent by the reflection
y -> 1 - y.)

The proof of Theorem 3.3 (Appendix A) uses Theorem 3.1 but not Theorem 3.2.

---------------------------------------------------------------------------------------------------

## 4. Bodies with seven antipodal points

Notation. Q = [0,1]^3. For a vertex w of Q, sig_w = 2w - 1 in {+-1}^3 and O_w = N_w(Q) =
{n : sig_w,i n_i >= 0, i = 1, 2, 3}, a closed octant; int O_w is the open octant, and F_Q(n) = {w} if and only if n is
in int O_w. For a face F of Q, N(F) is the intersection of the O_w over the vertices w of F, and N_p(Q) = N(F) for p
in relint F. In X_s write t_ij = (i, j, 1), b = (0, s, 0), b10 = (1, 0, 0), b11 = (1, 1, 0). E = [c0, c1] is the edge
x = z = 0 of Q, with c0 = (0,0,0) and c1 = (0,1,0).

**Lemma 4.1 (R: the sandwich).** Let 0 <= s < 1 and let K be a convex body containing X_s. The 21 pairs of points of
X_s are all antipodal in K if and only if K is contained in Q.

*Proof.* (=>) A witness g for a pair in K is also a witness in conv X_s (the two planes still support the smaller
set). For t00 = (0,0,1) and t10 = (1,0,1), take g = (a, b, c) with t00 maximal and t10 minimal over X_s (the other
orientation is -g). Then c >= a + c gives a <= 0; t01: c >= b + c >= a + c gives b <= 0 and b >= a; t11: a + b + c <= c
and a + b + c >= a + c give b = 0; the point b: c >= 0 >= a + c; b10: c >= a >= a + c gives c <= 0, so c = 0. So g is a
positive multiple of -e1, and K lies in the slab 0 <= x <= 1. In the same way t00 and t01 = (0,1,1) have only the
witness -e2 up to sign, so K is in 0 <= y <= 1. For t00 and b, with t00 maximal and b minimal: t10 gives a <= 0, t01
gives b <= 0, and b11 = (1,1,0) gives a + b >= b s, i.e. a >= b(s - 1) = |b|(1 - s) >= 0; so a = 0, and then b = 0
since s < 1; thus g = (0, 0, c) with c > 0, and K is in 0 <= z <= 1. So K is contained in Q.
(<=) Every pair of points of X_s differs in a coordinate in which one point has value 0 and the other value 1 (see the
proof of Theorem 3.3); the two coordinate planes support K because K is in Q and meets both. []

**Fact 4.2.** Let K be contained in Q. (A) If F_Q(n) n K is non-empty, then h_K(n) = h_Q(n) and
F_K(n) = F_Q(n) n K. (C) If p in K lies in relint F for a face F of Q, then N_p(K) contains N(F). (Both because K is
contained in Q.)

**Lemma 4.3 (C7).** Let K be a convex body contained in Q that contains all vertices of Q except one vertex c. Then
I(K) <= 7.

*Proof.* By a symmetry of Q take c = (0, 1, 0), with neighbours a1 = (1,1,0), a2 = (0,0,0), a3 = (0,1,1). Normals in
O_c are n = (-al, be, -ga) with al, be, ga >= 0. Let dl = dist_inf(c, K); then 0 < dl <= 1 (K is compact, c is not in
K, and a1 is in K at distance 1). Fix 0 < lam < dl. Directions:
  d_w = -sig_w for the four vertices w at distance >= 2 from c (in the edge graph of Q);
  d_a1 = (-lam, -1, 1),  d_a2 = (1, lam, 1),  d_a3 = (1, -1, -lam)
(that is, -sig_ai with the coordinate in which a_i differs from c multiplied by lam).
(D0) For every vertex w != c, every coordinate of d_w is non-zero with the sign of -sig_w, so d_w.n < 0 for all n in
O_w \ {0}.
*Step 1.* Every face of Q other than {c} has a vertex in K, so by Fact 4.2(A), F_K(n) = F_Q(n) n K for every n not in
int O_c. Hence for p in bd K:
  (*)  N_p(K) \ {0} is contained in N_p(Q) u int O_c.
*Step 2 (vertices w != c).* By (*), N_w(K) \ {0} is contained in O_w u (int O_c n N_w(K)). Let n = (-al, be, -ga) in
int O_c be maximal over K at w. Compare with a1, a2, a3 in K (n.a1 = be - al, n.a2 = 0, n.a3 = be - ga): w = (1,0,0)
gives -al < 0; w = (0,0,1) gives -ga < 0; w = (1,1,1) gives be - al - ga < be - al; w = (1,0,1) gives -al - ga < 0. So
w is one of the a_i, and:
  a1: be >= al and ga >= al, so d_a1.n = lam al - be - ga < 0;
  a2: be <= al and be <= ga, so d_a2.n = -al + lam be - ga < 0;
  a3: be >= ga and al >= ga, so d_a3.n = -al - be + lam ga < 0
(as lam < 1 and al, be, ga > 0). With (D0), d_w lights w (Lemma 2.4(c)).
*Step 3 (p not a vertex of Q, N_p(K) n int O_c empty).* By (*), N_p(K) is contained in N_p(Q) and is non-zero, so p is
in relint F for a face F of Q of dimension >= 1, which has a vertex w != c. By Fact 4.2(C), N_p(K) = N(F), which is
contained in O_w, so d_w lights p by (D0).
*Step 4 (p not a vertex of Q, some m in N_p(K) n int O_c).* First, N_p(K) is contained in O_c. Indeed, let n in
N_p(K) \ {0} be outside int O_c; by (*), n is in N_p(Q), so p is in relint F for a proper face F of Q. If c were not in
F, all vertices of F would be in K, and m.p <= max over V(F) of m <= h_K(m) = m.p; a linear function attaining its
maximum over F at a relative-interior point is constant on F, and m (all coordinates non-zero) is constant on no face of
Q of positive dimension, so F would be a vertex and p a vertex of Q. So c is in F and n is in N(F), which is contained
in O_c. Now suppose d_a1, d_a2, d_a3 all fail to light p. By Lemma 2.4(c) each failure is witnessed by some normal (the
three normals may differ):
* d_a1 fails: some n = (-al, be, -ga) in N_p(K) \ {0} has lam al >= be + ga, so al > 0. From n.p >= n.a2 = 0:
  al p_x <= be p_y - ga p_z <= be <= lam al, so p_x <= lam.
* d_a2 fails: lam be >= al + ga, so be > 0. From n.p >= n.a1 = be - al:
  be (1 - p_y) <= al (1 - p_x) - ga p_z <= al <= lam be, so 1 - p_y <= lam.
* d_a3 fails: lam ga >= al + be, so ga > 0. From n.p >= n.a2 = 0: ga p_z <= -al p_x + be p_y <= be <= lam ga, so
  p_z <= lam.
Then dist_inf(p, c) <= lam < dl, contradicting p in K. So one of d_a1, d_a2, d_a3 lights p. Steps 2-4 cover every
boundary point. []

**Lemma 4.4 (C6).** Let K be a convex body contained in Q that contains the six vertices of Q other than c0, c1 and a
point b = (0, s, 0) with 0 < s < 1, but neither c0 nor c1. Then I(K) <= 7.

*Proof.* Names: u0 = (1,0,0), w0 = (0,0,1) (the neighbours of c0 in K), u1 = (1,1,0), w1 = (0,1,1) (the neighbours of
c1 in K), r = (1,0,1), t = (1,1,1). Let W2 = O_c0 u O_c1 = {n : n_x <= 0, n_z <= 0} (a convex cone). Let
dl = min(dist_inf(c0, K), dist_inf(c1, K)), so 0 < dl <= 1; fix 0 < lam < dl. Directions:
  d_u0 = (-lam, 1, 1), d_w0 = (1, 1, -lam), d_u1 = (-lam, -1, 1), d_w1 = (1, -1, -lam), d_r = (-1, 1, -1),
  d_t = (-1, -1, -1),  and  d* = (1, 0, 1).
(D0) holds for the six vertex directions, and d*.n = n_x + n_z < 0 for every n in W2 that is not a multiple of e2.
*Step 1.* The faces of Q not meeting K are exactly {c0} and {c1} (the edge E contains b), so
  (*)  N_p(K) \ {0} is contained in N_p(Q) u int O_c0 u int O_c1.
*Step 2 (the six vertices).* For n = (-al, -be, -ga) in int O_c0, compare with b (n.b = -be s), u0 (n.u0 = -al) and
w0 (n.w0 = -ga): u1, w1, r, t give -al - be, -be - ga, -al - ga, -al - be - ga, each below n.u0 or n.w0. So only u0
(which needs al <= be s and al <= ga) and w0 (which needs ga <= be s and ga <= al) can maximise n over K, and
d_u0.n = lam al - be - ga <= lam be s - be - ga < 0, d_w0.n = -al - be + lam ga < 0. For n = (-al, be, -ga) in
int O_c1 (n.b = be s; u0, w0, r, t give -al, -ga, -al - ga, be - al - ga, each below n.u1 = be - al or
n.w1 = be - ga), only u1 (al <= be(1 - s), al <= ga) and w1 (ga <= be(1 - s), ga <= al) can maximise n, and
d_u1.n = lam al - be - ga < 0, d_w1.n = -al - be + lam ga < 0. With (D0), each of the six vertices is lit by its
direction.
*Step 3 (p not a vertex of Q, N_p(K) meets neither open octant int O_c0, int O_c1).* As in Lemma 4.3, N_p(K) = N(F)
for the face F of Q with p in relint F. If F = E, then N(E) = cone(-e1, -e3) and d* lights p; otherwise F has a vertex
w in K, and d_w lights p.
*Step 4 (p not a vertex of Q, N_p(K) meets int O_c0 u int O_c1).* As in Lemma 4.3 (the vertices of a face of Q
containing neither c0 nor c1 lie in K), every n in N_p(K) \ {0} outside the two open octants lies in N(F) for a face F
through c0 or c1; so N_p(K) is contained in W2.
* (4a) N_p(K) contains no non-zero multiple of e2 or -e2: d* lights p.
* (4b) -e2 is in N_p(K): then p_y = min_K y = 0, and no n in N_p(K) has n_y > 0 (for n in W2,
  n.p = n_x p_x + n_z p_z <= 0 < n_y s = n.b). So N_p(K) is contained in O_c0. If d_u0 fails, some
  n = (-al, -be, -ga) in N_p(K) has lam al >= be + ga, al > 0, and n.p >= n.w0 = -ga gives
  al p_x <= ga (1 - p_z) - be p_y <= ga <= lam al, so p_x <= lam. If d_w0 fails, lam ga >= al + be, and
  n.p >= n.u0 = -al gives ga p_z <= al <= lam ga, so p_z <= lam. If both fail, dist_inf(p, c0) <= lam < dl, a
  contradiction.
* (4c) e2 is in N_p(K): then p_y = 1; an n in W2 with n_y < 0 has n.p <= n_y < n_y s = n.b (as s < 1), so N_p(K) is
  contained in O_c1. If d_u1 fails, some n = (-al, be, -ga) has lam al >= be + ga, and n.p >= n.w1 = be - ga gives
  al p_x <= ga (1 - p_z) <= lam al; if d_w1 fails, lam ga >= al + be, and n.p >= n.u1 = be - al gives
  ga p_z <= al (1 - p_x) <= lam ga. If both fail, dist_inf(p, c1) <= lam < dl, a contradiction.
(e2 and -e2 cannot both lie in N_p(K).) So the seven directions illuminate K. []

**Theorem 4.5 (CORE).** Let K be a convex body in R^3 with nu(K) >= 7. Then I(K) = nu(K), and I(K) = 8 if and only if
K is a parallelepiped. Equivalently: if conv(X_s) is contained in K and K is contained in Q (affinely, with s in
[0, 1/2]), then I(K) = 7 unless K = Q, where I(K) = 8.

*Proof.* Let X be seven pairwise antipodal points of K. The supporting planes of K through them support conv X, so X
is an antipodal set (its points are vertices of conv X by Lemma 3.0), hence affinely equal to X_s with s in [0, 1/2]
(Theorem 3.3). By Lemma 4.1, conv X_s is contained in K and K in Q. By Lemma 2.5, I(K) >= 7. Let M = V(Q) \ K. The
vertices of Q in X_s are the six off E, together with c0 when s = 0; so M is a subset of {c0, c1}. If M is empty,
K = Q, which has eight pairwise antipodal vertices and I = 8. If |M| = 1, Lemma 4.3 gives I(K) <= 7. If M = {c0, c1},
then s > 0, b is in K n relint E, and Lemma 4.4 gives I(K) <= 7. In the last two cases 7 <= nu(K) <= I(K) <= 7.
Finally, a parallelepiped has I = nu = 8, and conversely I(K) = 8 forces M to be empty, i.e. K = Q. []

*Remarks.* (1) The proof is pointwise on bd K and uses no polytope structure; curved boundaries and tangential
contact with faces of Q are covered by Step 4 through Fact 4.2(C). (2) The bound lam < dl <= 1 is what the inequalities
in Step 2 need. (3) The statement "I = 8 only for Q" does not use Theorem 3.1 beyond its use in Theorem 3.3.

**Corollary 4.6.** (i) No convex body in R^3 has I(K) = 8 and nu(K) = 7. (ii) For any class C of convex bodies in
R^3, the statement "I(K) >= 7 implies nu(K) = I(K) for K in C" is equivalent to "I(K) >= 7 implies nu(K) >= 7 for K in
C" (HARD7 for C).

*Proof.* Both parts follow from Theorem 4.5. []

**Theorem 4.7 (reduction of the equality case).** Suppose that I(K) <= 8 for every convex body K in R^3 [AHZ26]. Then
the following are equivalent:
(a) every convex body K in R^3 with I(K) = 8 is a parallelepiped;
(b) EQ7: every convex body K in R^3 with nu(K) <= 6 has I(K) <= 7.

*Proof.* (a) => (b): a body with nu(K) <= 6 is not a parallelepiped, since a parallelepiped has eight pairwise
antipodal vertices (the two planes of each pair of opposite facets separate the vertices accordingly). By (a),
I(K) != 8, and I(K) <= 8 gives I(K) <= 7.
(b) => (a): let I(K) = 8. If nu(K) >= 7, Theorem 4.5 shows that K is a parallelepiped. If nu(K) <= 6, (b) gives
I(K) <= 7, a contradiction. []

The upper bound nu(K) <= 8 (Theorem 3.1) is implicit here: it is used in the proof of Theorem 3.3, on which Theorem
4.5 rests.

---------------------------------------------------------------------------------------------------

## 5. Adding a point outside the cube

Setting for this section: 0 <= s <= 1, K0 is a convex body with conv(X_s) contained in K0 and K0 contained in Q,
M = V(Q) \ K0 (a subset of {c0, c1}; M = {c0, c1} forces 0 < s < 1), v is a point outside Q, and
P = conv(K0 u {v}). As before W2 = O_c0 u O_c1 = {n : n_x <= 0, n_z <= 0}.

**Lemma 5.1 (normal cones of the sandwich).** For p in bd K0 one of the following holds.
(N1) p is a vertex g of Q. Then N_g(K0) \ {0} is contained in O_g u Cap_g, where Cap_g is empty unless g is adjacent
to a missing corner c, say along the coordinate j, and then Cap_g consists of normals n in int O_c with
|n_j| <= |n_l| for both l != j. (At most one missing corner is adjacent to g, since c0 and c1 have no common
neighbour.)
(N2) p is not a vertex of Q, and N_p(K0) is contained in O_g for some vertex g of Q (in K0 or in M).
(N3) M = {c0, c1}, p is not a vertex of Q, N_p(K0) is contained in W2 and contains no non-zero multiple of e2 or -e2.

*Proof.* If M is empty, K0 = Q, and (N1) holds without caps, or (N2) with N_p(K0) = N(F). If |M| = 1, apply the proof of
Lemma 4.3 with the missing corner c: Step 2 there shows that a cap normal at a neighbour a_i of c satisfies
|n_j| <= |n_l| for l != j, where j is the coordinate in which a_i differs from c (a1: al <= be, al <= ga; a2:
be <= al, be <= ga; a3: ga <= be, ga <= al), and Steps 3 and 4 give (N2) with g a vertex of F or g = c. If
M = {c0, c1}, apply the proof of Lemma 4.4: Step 2 gives the caps (u0: al <= be s <= be, al <= ga; w0:
ga <= be s <= be, ga <= al; u1, w1 with 1 - s in place of s); Step 3 gives (N2) (N(E) is contained in O_c0); Step 4
gives (N2) with g = c0 or c1 in cases (4b), (4c), and (N3) in case (4a). The proofs of Lemmas 4.3 and 4.4 are pointwise
and use only that conv(X_s) is contained in K0 and K0 in Q (they do not use the conclusion of Lemma 4.1). []

**Lemma 5.2 (octant bound).** Let bey_l(v) = max(v_l - 1, -v_l, 0) for l = 1, 2, 3, and B = max_l bey_l > 0. Fix an
axis i with bey_i > 0; let tow = +1 if v_i > 1 and tow = -1 if v_i < 0, e = (1 + tow)/2, G = {x_i = e} (the near facet
of Q) and G' the opposite (far) facet. The *column* of a vertex g of Q is {g, g + (1 - 2 g_i) e_i}; each column has one
vertex in G and one in G'. Then for p in Q, a vertex g in G and n in O_g \ {0} with n.(v - p) <= 0:
  bey_i |n_i| <= (1 + B)(|n_j| + |n_k|),   where {i, j, k} = {1, 2, 3}.
The same holds for n in int O_c, where c is a missing corner adjacent to g in G along a coordinate j != i.

*Proof.* sig_g,i = 2e - 1 = tow, so n_i has the sign of tow (or is 0). For p in Q, tow (v_i - p_i) >= tow (v_i - e) =
bey_i, so n_i (v_i - p_i) >= bey_i |n_i|. For l != i, v_l lies in [-bey_l, 1 + bey_l] and p_l in [0, 1], so
|v_l - p_l| <= 1 + B. Hence 0 >= n.(v - p) >= bey_i |n_i| - (1 + B)(|n_j| + |n_k|). For the cap version only the sign
of n_i was used, and sig_c,i = sig_g,i because c differs from g in the coordinate j != i. []

Write eta = (1 + B)/bey_i, so that the bound reads |n_i| <= eta (|n_j| + |n_k|).

**Theorem 5.3 (ESC).** In the setting of this section:
* I(P) <= 5 if |M| <= 1, or if M = {c0, c1} and v_y is not in [0, 1];
* I(P) <= 6 if M = {c0, c1} and 0 <= v_y <= 1.

*Directions.* Choose the axis i as follows: if M = {c0, c1} and bey_y > 0, take i = y; otherwise take any i with
bey_i > 0. Put lam = 1/2 and delta = bey_i / (5 (1 + B)), so that delta eta = 1/5.
* Four *column directions*: for the column with far vertex g' in G' and near vertex g in G, D = -sig_g' with its i-th
  coordinate replaced by tow delta; and if g is in K0 and is adjacent, along a coordinate j != i, to a missing corner
  c in G, the j-th coordinate of D is multiplied by lam (a *tilted* column; g has at most one missing neighbour).
* D_v = z - v, where z is the centroid of X_s (an interior point of conv X_s, hence of K0).
* D_W = (1, 0, 1), used only when M = {c0, c1} and i != y (that is, bey_y = 0, i.e. 0 <= v_y <= 1).
On the coordinates l != i, a column direction equals -sig_g' = -sig_g up to the positive factor lam on at most one
coordinate; its i-th coordinate tow delta has the sign of -sig_g',i and the sign opposite to -sig_g,i.

*Proof.* By Lemma 2.4(c) it suffices to show, for each p in bd P, that some direction D satisfies D.n < 0 for all n in
N_p(P) \ {0}.
**(v) Points of bd P \ K0.** z is in int P, so v + t(z - v) is in int P for 0 < t <= 1, and D_v lights v. By Lemma
2.14(ii) with S = {v}, N_p(P) is contained in N_v(P) for p in bd P \ K0, so D_v lights p.
For the remaining points let p be in K0 n bd P (hence in bd K0) and n in N_p(P) \ {0} = (N_p(K0) n H_p) \ {0}, where
H_p = {n : n.(v - p) <= 0} (Lemma 2.14(i)). Lemma 5.1 applies to N_p(K0).
**(N2) octant normals.** n is in O_g n H_p for a vertex g of Q; let D be the direction of g's column.
* g in G': every coordinate of D is non-zero with the sign of -sig_g, so D.n < 0.
* g in G: D.n = -mu_j |n_j| - mu_k |n_k| + delta |n_i| with mu_j, mu_k in {lam, 1}. By Lemma 5.2,
  delta |n_i| <= (1/5)(|n_j| + |n_k|), so D.n <= -(lam - 1/5)(|n_j| + |n_k|) < 0; here |n_j| + |n_k| > 0, since
  otherwise Lemma 5.2 gives n_i = 0 and n = 0.
**(N1) vertices g of Q in K0.** The octant part N_g(K0) n O_g is handled by (N2) with p = g and D the direction of g's
column. Let n be a cap normal at g: n in int O_c with c in M adjacent to g along j, |n_j| <= |n_l| for l != j, and
n.(v - g) <= 0. The direction used is again g's column direction D.
* (a) j = i: c is in g's column. Since n is in O_c, c maximises n over Q, so n.c >= n.g and
  n.(v - c) <= n.(v - g) <= 0: n is in O_c n H_c, and the (N2) computation for the vertex c (with p = c in Q and the
  same column direction) gives D.n < 0.
* (b) j != i, and g, c in G' (c differs from g only in the coordinate j, so both lie on the same facet). Coordinatewise:
  D_i n_i = -delta |n_i| (D_i has the sign of -sig_g,i = -sig_c,i), D_k n_k = -mu_k |n_k|, and D_j n_j = +mu_j |n_j|
  (as sig_c,j = -sig_g,j). A tilt of g's column sits on its near vertex h = g +- e_i and requires a missing corner c''
  in G adjacent to h; then c and c'' are both missing, so {c, c''} = {c0, c1}, which are adjacent along y; since c is
  in G' and c'' in G they differ in the coordinate i, so i = y, c'' = c +- e_i, and c'' - h = c - g = +-e_j: the tilt
  is on the coordinate j. So mu_k = 1 and D.n <= |n_j| - |n_k| - delta |n_i| <= -delta |n_i| < 0 (n_i != 0 in the
  open octant).
* (c) j != i, and g, c in G. Then g's column is tilted on j and D.n = lam |n_j| - |n_k| + delta |n_i| (coordinate j:
  sig_c,j = -sig_g,j; coordinate i: n_i has the sign of tow). The cap version of Lemma 5.2 gives
  delta |n_i| <= (1/5)(|n_j| + |n_k|), and |n_j| <= |n_k|, so D.n <= (1/2 + 2/5 - 1)|n_k| = -(1/10)|n_k| < 0.
**(N3) points of type W** (M = {c0, c1}). Each n in N_p(P) \ {0} is in W2 n H_p: in O_c0 n H_p if n_y <= 0, and in
O_c1 n H_p otherwise. If i = y, then c0 and c1 form one column (they differ in y; its near vertex is c0 or c1, which is
not in K0, so the column is untilted), and (N2) for g = c0 and g = c1 gives D.n < 0. If i != y, n is not a multiple of
e2 (by (N3)), so D_W.n = n_x + n_z < 0.
So the four column directions and D_v illuminate P, together with D_W only when M = {c0, c1} and 0 <= v_y <= 1. []

*Remarks.* (1) No polytope structure is used: K0 is any convex body in the sandwich, and v is any point outside Q,
including points on the planes of facets of Q and points far away (delta stays positive). (2) The tilt is necessary:
without it a column direction vanishes on cap normals with |n_j| = |n_k| at a neighbour of a missing corner, and the
control computations of Section 8 fail exactly there. (3) The case K0 = Q gives I(conv(Q u {v})) <= 5 for every point
v outside a parallelepiped Q.

### 5.2 Several outside points (one referee pass)

*Status: Theorem 5.4 and Corollary 5.5 have had one independent AI referee pass, with exact computations (Section 8);
the results of Sections 2-5.1 have had at least two. Nothing else in this note depends on this subsection.*

**Theorem 5.4 (k-ESC).** Let 0 <= s <= 1, K0 a convex body with conv(X_s) contained in K0 and K0 in Q,
M = V(Q) \ K0, S a finite set of points outside Q, P = conv(K0 u S), and S' the set of points of S that are extreme
points of P (S' is non-empty, as P is not contained in Q, and P = conv(K0 u S')). Then
  I(P) <= 4 + tau_P(S') + eps,
where tau_P(S') is the least number of directions lighting every point of S' as a boundary point of P, eps = 1 if
M = {c0, c1} and every u in S' has 0 <= u_y <= 1, and eps = 0 otherwise.

*Proof.* Choose u in S' as follows: if M = {c0, c1} and some point of S' has bey_y > 0, choose such a u and the axis
i = y; otherwise any u in S' and any axis i with bey_i(u) > 0. Take the four column directions of Theorem 5.3 built from
u (same lam, delta and tilts), D_W = (1, 0, 1) if eps = 1, and tau_P(S') directions lighting S'.
* Points p of bd P outside K0: by Lemma 2.14(ii), N_p(P) is contained in N_{u'}(P) for some u' in S', so the
  direction lighting u' lights p.
* Points p of K0 n bd P: by Lemma 2.14(i), N_p(P) is contained in N_p(K0) n H_p with H_p = {n : n.(u - p) <= 0}. The
  parts (N1), (N2), (N3) of the proof of Theorem 5.3 used only Lemma 5.1 for N_p(K0), the half-space H_p of the single
  outside point, and Lemma 5.2 for that point; they apply verbatim with v replaced by u. D_W is needed only if
  M = {c0, c1} and i != y, i.e. only if eps = 1.
Only step (v) of Theorem 5.3 (the direction z - v) has been replaced, by the directions lighting S'. []

**Corollary 5.5.** (H) If a polytope P contains seven vertices of a parallelepiped Q' forming an affine copy of X_0 and
P is not contained in Q', then I(P) <= 4 + tau_P(V(P) \ Q').
(C) If P is a polytope with I(P) >= 7 and nu(P) <= 6, and conv(X) is contained in P for an affine copy X of some X_s,
then the set V_out of vertices of P outside the cube Q(X) of X satisfies tau_P(V_out) >= 3, or tau_P(V_out) = 2 and
eps = 1.

*Proof.* (H) Take K0 = P n Q' and S = V(P) \ Q'; s = 0 puts c0 in K0, so eps = 0. (C) K0 = P n Q(X) is sandwiched; P
is not contained in Q(X), since otherwise nu(P) >= 7 by Lemma 4.1 (direction <=); then 7 <= 4 + tau_P(V_out) + eps by
Theorem 5.4. []

---------------------------------------------------------------------------------------------------

## 6. Polytopes with at most eight vertices

**Theorem 6.1 (Theorem 8).** Let P be a polytope in R^3 with at most 8 vertices. If I(P) >= 7, then P has I(P)
pairwise antipodal vertices, and I(P) = 8 only for parallelepipeds.

*Proof.* By Lemma 2.11, n <= 7 gives seven pairwise antipodal vertices and I = 7. For n = 8 the co-lightability graph is
empty (eight pairwise antipodal vertices, I = 8, and P is a parallelepiped by Theorem 3.1), a star (nu = I = 7), or an
HT8 configuration, which does not exist by Theorem B.7 (Appendix B). []

For polytopes with at most eight vertices, "I <= 8, with equality only for parallelepipeds" is immediate from I <= n and
Theorem 3.1; the content of Theorem 6.1 is the statement at I = 7, i.e. HARD7 for polytopes with at most eight vertices.
It is used in Section 7 as the base case of the reduction to GD7. The proof (Appendix B) uses the prismatoid theorem
B.1: for a polytope with all vertices on two parallel planes, I <= 8, I = nu whenever I >= 7, and I = 8 only for
parallelepipeds.

---------------------------------------------------------------------------------------------------

## 7. Reductions and open problems

### 7.1 Vertex deletion: GD7

**Definition 7.1.** For a class C of convex bodies in R^3, HARD7(C) says: every K in C with I(K) >= 7 has nu(K) >= 7.
I is defined only for bodies with non-empty interior, so I(P - v) is written only for vertices v with P - v
3-dimensional. (P - v is flat exactly when P is a pyramid with apex v; a pyramid over a polygon B has I <= I(B) + 1 <= 5,
so such P are irrelevant at threshold 7.)
* A polytope P is *vertex-critical at threshold 7* if I(P) >= 7 and I(P - v) <= 6 for every vertex v.
* **GD7 (good deletion):** every polytope P with at least 9 vertices and I(P) >= 7 has a vertex v with I(P - v) >= 7.
  Equivalently, no polytope with at least 9 vertices is vertex-critical at threshold 7.
* **CRIT7:** every polytope that is vertex-critical at threshold 7 is affinely conv(X_s) for some s in [0, 1/2].

**Theorem 7.2.** HARD7(polytopes) <=> GD7 <=> CRIT7.

*Proof.* (GD7 => HARD7(polytopes).) Suppose HARD7 fails for polytopes, and let P be a counterexample with the fewest
vertices: I(P) >= 7 and nu(P) <= 6. By Theorem 6.1, P has n >= 9 vertices. GD7 gives a vertex v with I(P - v) >= 7.
The vertices of P - v are V(P) \ {v} (an extreme point of P is extreme in every subset containing it), so P - v has
fewer vertices and satisfies HARD7: it contains seven pairwise antipodal points X. By Theorem 3.3, X is affinely X_s
with s in [0, 1/2]; by Lemma 4.1, conv X is contained in K0 := P - v, which is contained in the cube Q(X) of X. If v is
in Q(X), then P is contained in Q(X) and X stays pairwise antipodal in P (Lemma 4.1, direction <=), so nu(P) >= 7. If v
is not in Q(X), Theorem 5.3 gives I(P) <= 6. Both contradict the choice of P.
(HARD7(polytopes) => GD7.) Let P have n >= 9 vertices and I(P) >= 7. HARD7 and Corollary 4.6 give nu(P) = I(P) >= 7,
and by Lemma 2.7(ii) there are seven pairwise antipodal vertices. Delete a vertex v outside these seven. They stay
pairwise antipodal in P - v (the supporting planes of P through them support P - v, and P - v is 3-dimensional since
it contains an antipodal set of 7 points, Lemma A.3), so I(P - v) >= 7.
(GD7 <=> CRIT7.) A vertex-critical polytope has n >= 7 (as I <= n). If n = 7, all vertices are pairwise antipodal
(Lemma 2.11(a)), so P is affinely conv(X_s) by Theorem 3.3; conversely conv(X_s) is vertex-critical (it has 7 vertices,
and deleting one leaves 6). If n = 8, Theorem 6.1 gives seven pairwise antipodal vertices, and deleting the eighth
keeps them antipodal, so P is not vertex-critical. So CRIT7 says exactly that no vertex-critical polytope has n >= 9,
which is GD7. []

The proof uses, besides Sections 2-6: Theorem 6.1 for the base case, Theorem 3.3 and Lemma 4.1 to locate the seven
points, Theorem 5.3 for the deleted vertex, and Corollary 4.6.

**Lemma 7.3 (one referee pass; see the status note in Section 5.2).** For vertices u != v of a polytope P with P - v
3-dimensional, N_u(P) is contained in N_u(P - v). Hence every illuminating set of P - v lights every vertex u != v of
P, so tau_P(V(P) \ {v}) <= I(P - v) and I(P) <= I(P - v) + 1. Consequently a vertex-critical polytope at threshold 7 has
I(P) = 7, and tau_P(V(P) \ {v}) >= 7 implies I(P - v) >= 7 (a sufficient test for a good deletion). Moreover, a
vertex-critical polytope with at least 8 vertices has nu(P) <= 6.

*Proof.* If n.u >= n.x for all x in P, the same holds on the subset P - v, which contains u. A smaller normal cone is
easier to light (Lemma 2.4(c)), and lighting the vertices suffices (Lemma 2.7(i)). For criticality,
7 <= I(P) <= I(P - v) + 1 <= 7. For the last claim, seven pairwise antipodal vertices (Lemma 2.7(ii)) would stay
antipodal in P - v for a vertex v outside them, giving I(P - v) >= 7. []

### 7.2 Graph form and the threshold

**Proposition 7.4 (graph form).** For distinct vertices x, y of a polytope P: x and y are antipodal if and only if
N_x u N_y lies in no open half-space {n : n.d < 0}, if and only if no direction lights both. Hence every lit set is an
independent set of A(P), nu(P) = omega(A(P)) (the clique number), and omega(A(P)) <= chi(A(P)) <= I(P) (chi the
chromatic number). Consequently HARD7(polytopes) holds if and only if both
  (G1) I(P) >= 7 implies chi(A(P)) >= 7, and (G2) chi(A(P)) >= 7 implies omega(A(P)) >= 7
hold for all polytopes P.

*Proof.* d lights both if and only if d.n < 0 on (N_x u N_y) \ {0} (Lemma 2.4); that is the first equivalence, and the
second is Lemma 2.5. nu = omega by Lemma 2.7(ii). An illumination by I directions partitions V(P) into I lit sets, i.e.
colour classes of A(P). If HARD7 holds: I >= 7 gives omega = I >= 7 (Corollary 4.6), so chi >= 7; and chi >= 7 gives
I >= 7, so omega = I >= 7. Conversely (G1) and (G2) give HARD7 directly. []

The gap between chi and I is of Helly type: pairwise co-lightable vertices need not be jointly lightable.

**Proposition 7.5 (odd prisms).** Let P be the prism over a regular m-gon, m odd, m >= 5. Then A(P) is the join of two
m-cycles, chi(A(P)) = 6, omega(A(P)) = 4, I(P) = 6 and nu(P) = 4. In particular HARD7 fails at threshold 6.

*Proof.* Let t_k, b_k be the top and bottom vertices. A witness g for t_k, t_j (top maximal, top minimal) satisfies
g_z >= 0 and g_z <= 0 (compare with b_k and b_j), so g is horizontal and is a witness in the polygon; conversely. In the
regular m-gon the normal arcs have length 2 pi/m, centred at 2 pi k/m, and k, j are antipodal if and only if the arc of
k meets the reflected arc of j, i.e. if and only if the angular distance between 2 pi k/m and 2 pi j/m + pi is at most
2 pi/m. For j - k = +-(m - 1)/2 that distance is pi/m; for every other j it is at least 3 pi/m. So the top
antipodality graph is the cycle k -> k + (m-1)/2, a single m-cycle because gcd((m-1)/2, m) = 1. Every top-bottom pair
has the witness e3. So A is the join of two m-cycles, with chi = 3 + 3 and omega = 2 + 2. Finally
I(P) = tau_top + tau_bot <= 3 + 3 (Theorem B.1(1) and Lemma 2.10), and I >= chi = 6. []

### 7.3 From polytopes to convex bodies

**Proposition 7.6.** Let AP_7 be the statement: for every convex body K in R^3 with I(K) >= 7 and every eps > 0 there
is a polytope P with d_H(P, K) < eps and I(P) >= 7. Then
  HARD7(polytopes) + AP_7  =>  HARD7(all convex bodies)  =>  AP_7.

*Proof.* (First implication.) If I(K) >= 7, AP_7 gives polytopes P_n -> K with I(P_n) >= 7; HARD7(polytopes) gives
nu(P_n) >= 7; Lemma 2.12 gives nu(K) >= 7. (Second.) Let x_1, ..., x_7 be pairwise antipodal in K with witnesses
f_ij. Let Phi_n be a finite (1/n)-dense set of unit vectors containing every +-f_ij/|f_ij|, and let P_n be the
intersection over f in Phi_n of the half-spaces {y : f.y <= h_K(f)}. Then K is contained in P_n, P_n -> K (circumscribed
polytopes with dense normal sets converge to K), and h_{P_n}(f) = h_K(f) for f in Phi_n, so the planes
f_ij.y = h_K(f_ij) still support P_n at x_i and x_j: the seven points are pairwise antipodal in P_n, and I(P_n) >= 7
(Lemma 2.5). []

Approximation alone does not give AP_7, because I is only upper semicontinuous: the cube with all eight corners cut off
slightly is close to the cube and has I = 4. (The four directions towards one colour class of the cube's vertices light
all 24 vertices of this body, so I <= 4; we do not prove the lower bound here. The example is motivation only.)

### 7.4 Open problems

1. **EQ7** (Section 1.5): nu(K) <= 6 implies I(K) <= 7. By Theorem 4.7 this is equivalent to (EC), given [AHZ26].
2. **HARD7**: I(K) >= 7 implies nu(K) >= 7. It implies EQ7; for polytopes it is equivalent to GD7 and CRIT7 (Theorem
   7.2), and to (G1) + (G2) (Proposition 7.4). By Proposition 7.6, HARD7 for polytopes and AP_7 together give HARD7 for
   all convex bodies, and HARD7 for all convex bodies implies AP_7.
3. **GD7 / CRIT7** (Definition 7.1). By Corollary 5.5(C), a counterexample P with conv(X) contained in P for some
   affine X_s must have outside vertices with tau_P >= 3, or the residual pair (tau = 2, eps = 1). Polytopes containing
   no seven-point antipodal set on their vertices are not touched by any result here.
4. **AP_7** (Proposition 7.6).
5. **DROP2**: in Theorem 5.3, I(P) <= 5 also when M = {c0, c1} and 0 <= v_y <= 1. Not needed anywhere in this note.
6. **Odd prisms at threshold 6.** Computations (Section 7.5) indicate that the prisms of Proposition 7.5 are
   vertex-critical at threshold 6 (I(P - v) = 5); this is not proved here.

**Results in preparation (not included).** Further partial results towards EQ7 have not yet been checked
independently and are left out of this note.

### 7.5 Computational evidence

The following computations are evidence, not proof. Unless marked otherwise they are exact (integer or rational
arithmetic). They were run by the author side, not by the referees, and their scripts are not in the scripts folder
of this release (see README.md).
* About 60,000 exact evaluations of I and nu on about 480 distinct polytopes with I >= 7: nu = I in every case.
* 2,138 polytopes with 9-12 vertices and I >= 7: GD7 held for all.
* 131,467 evaluations in a simulated-annealing search started from bodies other than the cube: no body with I >= 7 and
  nu <= 6 was found.
* 3,723 polytopes: (G1) of Proposition 7.4 failed only at I = 5; the 57 bodies with I = 7 all had I = chi = omega = 7.
Since HARD7 implies GD7, this is evidence for HARD7 rather than independent evidence for GD7. For odd prisms
(problem 6), a referee computation (`c5_prism.py`) found I = 6 and I(P - v) = 5 for rationalised regular m-gon prisms
with m = 5, 7, 9 at two scales.

---------------------------------------------------------------------------------------------------

## 8. Verification and use of AI

**How the results were produced.** The statements and proofs in this note were produced with AI assistance (Claude,
Anthropic), under the direction of the author, who chose the problem and is responsible for the text.

**How they were checked.** Each group of results was checked by at least one independent AI referee pass: a separate
AI session that read the proofs cold, re-derived them, and wrote its own exact-arithmetic code without importing the
authors' scripts. Every gap reported by a referee was fixed before this draft; no referee reported a false statement.
Finally the whole consolidated text was refereed once more as a unit. The referee computations, all exact unless stated,
were:

| results | referee passes | independent exact computations (counts) |
|---|---|---|
| Section 3, Appendix A (Lemmas A.1-A.20, Theorems 3.1-3.3) | six-point referee; consolidated referee | Exhaustive enumeration of antipodal subsets of the grid {0,1,2}^3 (6-sets 11,918; 7-sets 3,104; 8-sets 268, labelled) and of {0,..,3}^3 (6-sets 579,492 labelled / 12,737 orbits, all 3 + 3; 7-sets 142,144 / 3,087, all affine X_s; 8-sets 10,792, all parallelepipeds; 33,062 degree-3 vertices satisfy Lemmas A.7-A.8; no stacked hull; every octahedral hull has parallel opposite facets); {0,..,4}^3 partial, 34,477 six-set orbits, 0 failures. Symbolic check of the identities of Lemma A.15. 128,607 random octahedral configurations with 286,328 comparisons of Lemma A.14 against direct tests, 0 mismatches. Consolidated referee: degree bound (Lemma A.18) on all of {0,1,2}^3 and on 78,859 distinct antipodal 6-sets in {0,..,3}^3, 0 violations |
| Lemma 2.10 | consolidated referee | 684,098 polygons, I computed by brute force over vertex subsets: I = 4 exactly for the 137,858 parallelograms and I = 3 for all others |
| Theorem 4.5 with Lemmas 4.1-4.4 | CORE referee; consolidated referee | 359,187 polytopes conv(X_s u R), R random in Q, s in {0, 1/1000, 1/7, 1/3, 1/2, 2/3, 999/1000, 1}: the 14,969 with K = Q have I = 8, the other 344,218 have I = 7; the seven directions of the proof tested 688,436 times, 0 failures; control without the tilt (lam = 1): 112,638 bodies not illuminated; 22,822 bodies with one point just outside Q: some pair of X_s fails to be antipodal in each. (A floating-point test on curved bodies was written but not run.) |
| Theorem 5.3 with Lemmas 5.1-5.2 | ESC referee; consolidated referee | 134,114 + 62,125 + 7,121 exact instances, every admissible axis tested (278,575 + 99,213 + 14,803 direction tests), 0 failures, I <= 5 in every instance (including more than 45,000 in the residual case); control without the tilt: 5,159 failures in 36,343 |
| Theorem 5.4, Corollary 5.5, Lemma 7.3 | consolidated referee only | 172,810 exact instances of Theorem 5.4 (75,230 in the residual class), bound never exceeded, attained 17,906 times; 21,921 random polytopes and 175,221 pairs (P, v) for Lemma 7.3, 0 failures |
| Theorem 6.1, Appendix B | HT8 referee; consolidated referee | Lemma B.6 tested by direct antipodality on 825,210 plane points and 511,249 space points, 0 violations (consolidated referee: 42,377 + 324,947 further sets, 0 outside the predicted region); 5,746 eight-vertex polytopes over T_al (3,640 with the HT8 antipodality pattern, all prismatoids with a lit triple); 320,601 + 137,613 random polytopes in the cases of Theorem B.7, no counterexample; exhaustive search over 8-subsets of {0,1,2}^3 (833 surviving sets, all with nu = I), partial over {0,..,3} x {0,1,2}^2 (2,762); 33,590 six-point antipodal sets, all 3 + 3 |
| Section 7 | ESC referee (Theorem 7.2, Propositions 7.4-7.5); consolidated referee | odd prisms, see Section 7.5 |

The scripts of these referee computations are included in `scripts/` (see `scripts/RUN.md`).

**What has not been done.** No human expert has read the proofs. There is no formal (Lean or other) verification. The
computations check finitely many instances and support, but do not replace, the proofs. The background facts used
without proof are standard: separation theorems for convex sets, the face structure of polytopes (faces, edges, tangent
cones at vertices generated by edge directions, the boundary complex of a 3-polytope being a 2-sphere), Euler's formula,
and convergence of circumscribed polytopes with dense normal sets.

**Gaps.** While preparing this draft, no step was found that needs more than what is written; none is known to the author.

---------------------------------------------------------------------------------------------------

## References

[AHZ26] D. Aiger, S. Har-Peled, G. Zuzic, Hadwiger's covering conjecture in three dimensions, arXiv:2611.32334
(submitted 24 November 2026), math.MG.

[BK18] K. Bezdek, M. A. Khan, The geometry of homothetic covering and illumination, in: Discrete Geometry and Symmetry,
Springer Proc. Math. Stat. 234 (2018), 1-30; arXiv:1602.06040. (to be verified: second author's initials)

[BMS97] V. Boltyanski, H. Martini, P. S. Soltan, Excursions into Combinatorial Geometry, Springer, Berlin, 1997.
(to be verified: whole entry, and the location of the bound I >= nu)

[DG62] L. Danzer, B. Grunbaum, Uber zwei Probleme bezuglich konvexer Korper von P. Erdos und von V. L. Klee, Math. Z.
79 (1962), 95-99. (to be verified: volume, pages, umlauts in title)

[Lev55] F. W. Levi, Uberdeckung eines Eibereiches durch Parallelverschiebung seines offenen Kerns, Arch. Math. (Basel)
6 (1955), 369-370. (to be verified: volume, pages, umlauts in title)

[LT17] G. Livshyts, K. Tikhomirov, Cube is a strict local maximizer for the illumination number, arXiv:1710.05070
(submitted 13 October 2017). (to be verified: journal version, believed Discrete Comput. Geom. (2020), not shown on the arXiv
page)

[Pry23] A. Prymak, Every 3-dimensional convex body can be covered by 14 smaller homothetic copies, SIAM J. Discrete
Math. 37 (2023), no. 1, 17-24; arXiv:2112.10698.

[SS06] A. Schurmann, K. J. Swanepoel, Three-dimensional antipodal and norm-equilateral sets, Pacific J. Math. 228
(2006), 349-370; arXiv:math/0506240.

---------------------------------------------------------------------------------------------------

## Appendix A. Proofs for Section 3 (antipodal sets in R^3)

The theorems of this appendix are known ([DG62], [SS06]); the proofs are included for completeness and for
formalisation. Throughout, X is a finite antipodal set and P = conv X.

### A.1 Basic facts

**Lemma A.1 (= Lemma 3.0).** Every point of an antipodal set is a vertex of conv X.

*Proof.* If x in X lies in the relative interior of a face G of dimension >= 1, pick a vertex y != x of G (a vertex of
P, hence in X). Every supporting plane through x contains G (Lemma 2.7(ii)), hence y, so x and y never lie on two
distinct parallel supporting planes. []

**Lemma A.2 (subsets and sections).** Every subset of an antipodal set is antipodal. If Pi is a plane and Y = X n Pi,
then Y is antipodal as a planar set in Pi; in particular, if x, y are vertices of a facet F of a polytope P and are
antipodal in P, they are antipodal in the polygon F.

*Proof.* The planes through x, y that support conv X support every smaller convex set containing x and y. For
sections: the parallel planes H_v, H_w through v, w in Y are not parallel to Pi (a plane parallel to Pi through v is
Pi, which contains w), so they cut Pi in two distinct parallel lines with Y (respectively F = P n Pi) between them. []

**Lemma A.3 (planar antipodal sets).** A planar antipodal set has at most 4 points, and 4 points are the vertices of a
parallelogram. Two adjacent vertices u, v of a convex polygon are antipodal in the polygon if and only if
angle(u) + angle(v) <= pi. Consequently X is 3-dimensional if |X| >= 5, and every facet of conv X with more than three
vertices is a parallelogram.

*Proof.* By Lemma A.1 in the plane, the m points are the vertices of a convex m-gon. Let n be the outer normal of the
edge uv; the normal arcs are N_u = [n, n + (pi - angle(u))] and N_v = [n - (pi - angle(v)), n] (angles measured on the
circle). N_u meets -N_v if and only if the arcs [n, n + pi - angle(u)] and [n + angle(v), n + pi] meet, if and only if
pi - angle(u) >= angle(v). Summing over the m adjacent pairs of an antipodal m-gon gives
2(m - 2) pi = sum (angle(u) + angle(v)) <= m pi, so m <= 4; for m = 4 every adjacent sum is pi, so opposite sides are
parallel. The last sentence follows from Lemma A.2 applied to the plane of the facet. []

**Lemma A.4 (edges survive deletion).** Let X be the vertex set of a 3-polytope P, w in X, Q = conv(X \ {w}), and
[u, v] an edge of P with u, v != w. Then [u, v] is an edge of Q. Hence deg_Q(v) >= deg_P(v) - [vw is an edge of P].

*Proof.* A plane H with H n P = [u, v] supports Q (Q is contained in P and meets H), and H n Q is contained in [u, v]
and contains u and v. []

**Lemma A.5 (projection lemma).** Let q, r, s in X lie on a supporting plane z = 0 of P, with P in {z >= 0}, and let
m, t in X have heights 0 < h_m < h_t. If m is antipodal to each of q, r, s, then the central projection M of m from t
onto the plane z = 0 has two barycentric coordinates (with respect to q, r, s) that are >= 1.

*Proof.* q, r, s are not collinear (Lemma A.1). Write points as (horizontal part', height). Then
M = m' + lam (m' - t') with lam = h_m / (h_t - h_m). Fix the corner q. By Lemma 2.8 take g = (g', g3) != 0 with
g.m >= g.v >= g.q for all v in X (replacing g by -g if the witness has the other orientation). If g' = 0, then
g3 h_m >= 0 = g.q gives g3 >= 0 and g3 h_m >= g3 h_t gives g3 <= 0, so g = 0, impossible. Put G_i = g'.i for i in
{q, r, s}, u = G_r - G_q >= 0, v = G_s - G_q >= 0; (u, v) != (0, 0), since g' != 0 and the horizontal vectors r - q,
s - q span the plane. From g.m >= g.t: g3 <= g'.(m' - t')/(h_t - h_m). From g.m >= g.r and g.m >= g.s:
max(G_r, G_s) <= g'.m' + g3 h_m <= g'.M. In barycentric coordinates lam_i = lam_i(M) we have g'.M = sum lam_i G_i, so
  lam_r u + lam_s v >= max(u, v).                                                                    (*)
Suppose lam_r < 1, lam_s < 1 and lam_r + lam_s < 1; by symmetry u >= v, so u > 0. If lam_s >= 0, the left side of (*)
is at most (lam_r + lam_s) u < u; if lam_s < 0, it is at most lam_r u < u. Both contradict (*). So for every corner i:
lam_i(M) <= 0, or another coordinate is >= 1. M is not in the closed triangle qrs: otherwise m would lie in the open
segment from t to M, a segment of P, against Lemma A.1. So some coordinate is negative. Let Pos be the set of corners
with positive coordinate (non-empty, as the coordinates sum to 1). Each i in Pos needs some j != i with lam_j >= 1, and
such j is in Pos; hence |Pos| >= 2, and since some coordinate is negative, |Pos| = 2 and both positive coordinates are
>= 1. []

### A.2 Six points, the non-simplicial case

**Theorem A.6.** Let |X| = 6 and suppose P has a facet with more than three vertices. Then, after an affine map,
F = [0,1]^2 x {0} is a facet, P lies in {0 <= z <= 1}, the other two points e, f lie on z = 1, and (after a shear
fixing z = 0) their shadows e', f' lie on two opposite closed edges of the square; X is 3 + 3 on two parallel planes.
Steps 1 and 2 of the proof hold for any antipodal set X containing four points forming a facet F of conv X, with e, f
any two points of X off F.

*Proof.* F is a parallelogram (Lemma A.3); make it the unit square, with P in {z >= 0}; the points off F have positive
height.
*Step 1 (equal heights).* Suppose h_e < h_f and let E = e' + lam (e' - f'), lam = h_e/(h_f - h_e), the projection of e
from f to z = 0. For a corner q of F take a witness g = (g', g3) for (e, q) with g.e >= g.v >= g.q for all v in X
(Lemma 2.8). As in Lemma A.5, g' != 0, g' is minimised over the square at q, and g'.E >= max over the square of g'. For
q = (0,0): g1, g2 >= 0, the maximum is g1 + g2, and g1 (E1 - 1) + g2 (E2 - 1) >= 0 forces E1 >= 1 or E2 >= 1. In the
same way, q = (1,1) gives E1 <= 0 or E2 <= 0; q = (1,0) (g1 <= 0 <= g2, maximum g2) gives E1 <= 0 or E2 >= 1; q = (0,1)
gives E1 >= 1 or E2 <= 0. If E1 >= 1, the second and third give E2 <= 0 and E2 >= 1; if E1 < 1, the first and fourth
give E2 >= 1 and E2 <= 0. This is a contradiction; so all points off F have the same height, normalised to 1.
*Step 2 (shear).* Take a witness g for the adjacent corners (0,0,0), (1,0,0) with the maximum at (1,0,0). Then g1 > 0
(g1 = 0 would make the maximum equal to the minimum and flatten X); normalise g1 = 1. The corners (0,1,0), (1,1,0) give
0 <= g2 and 1 + g2 <= 1, so g2 = 0, and every point e off F satisfies 0 <= e_x + g3 <= 1. Likewise in y, with the pair
(0,0,0), (0,1,0) and a constant g3'. The shear (x, y, z) -> (x + g3 z, y + g3' z, z) fixes F and puts all shadows in
[0,1]^2.
*Step 3 (opposite edges).* For |X| = 6 and the pair (e, f), take g = (g', g3) with the maximum at e and the minimum at
f; g' != 0 since h_e = h_f. Then g'.e' + g3 >= max over the square of g' and g'.f' + g3 <= min over the square of g',
so g'.(e' - f') >= width_{g'}(square) >= g'.(e' - f') (both shadows lie in the square). Equality puts e' on the face of
the square maximising g' and f' on the face minimising it; these are two opposite corners or two opposite edges, and in
both cases e', f' lie on two opposite closed edges, say e' on x = 0 and f' on x = 1. The planes x = 0 (through
(0,0,0), (0,1,0), e) and x = 1 (through (1,0,0), (1,1,0), f) support P. []

### A.3 Degree three

**Lemma A.7 (degree 3).** Let q be a vertex of P of degree 3 with neighbours r, s, t. Then X lies in the parallelepiped
q + [0,1](r - q) + [0,1](s - q) + [0,1](t - q).

*Proof.* Affinely q = 0 and r, s, t = e1, e2, e3. The tangent cone at q is cone(e1, e2, e3) (Lemma 2.8), so X lies in
the closed positive orthant. Suppose y in X has y3 > 1, and take a witness g for (q, t). If g.t is the maximum and
g.q = 0 the minimum: g1, g2 >= 0 (as e1, e2 are in X), g3 >= g1, g2, and g3 >= g.y >= g3 y3 (as g1 y1, g2 y2 >= 0), so
g3 <= 0, hence g = 0. If g.q = 0 is the maximum: g1, g2 <= 0, g3 <= g1, g2, and g3 <= g.y <= g3 y3, which for g3 < 0
contradicts y3 > 1; so g3 = 0 and g = 0. Hence y3 <= 1, and likewise y1, y2 <= 1. []

**Lemma A.8 (degree 3, continued).** In the same coordinates every y in X \ {q, r, s, t} satisfies y_i + y_j >= 1 for
all i != j.

*Proof.* Fix k and the other two indices i, j. If y_k = 1, the inequalities involving k hold (y >= 0). If 0 < y_k < 1,
apply Lemma A.5 to the supporting plane y_k = 0 (containing q, e_i, e_j), m = y and top point e_k (height 1): the
projection is M = (y_i, y_j)/(1 - y_k) in the frame (q; e_i, e_j), with coordinates lam_{e_i} = y_i/(1 - y_k),
lam_{e_j} = y_j/(1 - y_k), lam_q = 1 - (y_i + y_j)/(1 - y_k). If lam_q >= 1, then y_i = y_j = 0 and only one coordinate
is >= 1; so lam_{e_i}, lam_{e_j} >= 1, i.e. y_i + y_k >= 1 and y_j + y_k >= 1. If y_k = 0, then y lies with q, e_i,
e_j on the face {y_k = 0}, which therefore has four points of X and is a parallelogram (Lemma A.3); [q, e_i] and
[q, e_j] are edges of P, so q's neighbours in it are e_i and e_j, and y = e_i + e_j; the inequalities hold. Every pair
{i, j} occurs as some {i, k} or {j, k}. []

### A.4 Six points, the simplicial types

**Lemma A.9 (simplicial types).** A simplicial 3-polytope with 6 vertices is combinatorially either the octahedron or
the *stacked* type (a triangular bipyramid with a tetrahedron glued on one facet).

*Proof.* The boundary is a triangulated 2-sphere with E = 3V - 6 = 12 edges, degree sum 24 and minimum degree >= 3. If a
vertex v has degree 3, remove v and its three triangles and add the triangle spanned by its link. That triangle was not
already a face: otherwise the four triangles would form a closed surface, hence the whole sphere, and V = 4. The result
is a triangulated sphere with 5 vertices (9 edges, degree sum 18), which has a vertex of degree 3 (otherwise the sum is
>= 20); removing it in the same way leaves the boundary of a tetrahedron. So the 5-vertex sphere is the triangular
bipyramid, and the 6-vertex sphere is a bipyramid with one face stacked; its six faces are equivalent under its
symmetries, so this is one type. If all degrees are >= 4, they are all 4; each vertex has exactly one non-neighbour, so
the vertices fall into three non-adjacent pairs and the edge graph is K_{2,2,2}; by Euler's formula there are 8 faces,
and K_{2,2,2} has exactly 8 triangles (one vertex from each pair), so the complex is the octahedron. []

**Lemma A.10 (stacked type impossible).** No 6-point antipodal set has a convex hull of stacked type.

*Proof.* Label the bipyramid with apexes S, N over abc, with p stacked on the facet Nab. Then S (neighbours a, b, c) and
p (neighbours a, b, N) have degree 3, and c is not a neighbour of p. Take S = 0 and a, b, c = e1, e2, e3. By Lemma A.7
at S, n := N and p lie in [0,1]^3, and p3 > 0 (Sab is a facet in the plane z = 0, and p on that plane would put p in
that facet). By Lemma A.7 at p, c = (1 - x - y - w) p + x e1 + y e2 + w n with x, y, w in [0,1]. The third coordinate
gives 1 = (1 - x - y - w) p3 + w n3 with w n3 <= 1, so (1 - x - y - w) p3 >= 0, hence 1 - x - y - w >= 0, and c is a
convex combination of p, e1, e2, n; so c is not a vertex, against Lemma A.1. []

**Lemma A.11 (octahedra with planar links).** Let P be a simplicial combinatorial octahedron on an antipodal set, with
non-adjacent pairs (a, a'), (b, b'), (c, c'). The link of c (and of c') is the 4-cycle a, b, a', b'. If two of the
three links are planar, then X is centrally symmetric and 3 + 3 on the planes of two opposite facets.

*Proof.* If the link a, b, a', b' is planar, the four points form a parallelogram (Lemmas A.2, A.3). The segments ab,
ba', a'b', b'a are edges of P, and two edges of a polytope never cross; if the cyclic order of the parallelogram were
a, a', b, b' (or a, b, b', a'), two of these edges would be its diagonals and would cross. So the order is a, b, a', b',
and aa', bb' are the diagonals: a + a' = b + b'. A second planar link (say that of a: b, c, b', c') gives
b + b' = c + c'. So a + a' = b + b' = c + c' = 2o; the point reflection in o maps X, hence P, to itself, and maps the
facet abc to the facet a'b'c', which is therefore parallel to it, and the six points lie on these two planes. []

### A.5 Octahedra with a non-planar link

**A.12 Normal form.** Let P be a simplicial combinatorial octahedron on an antipodal set X, labelled as in Lemma A.11,
such that the link a, b, a', b' of c and c' is not planar. Then tau = {a, b, a', b'} spans a tetrahedron.
*Which faces of tau survive.* Let Q = conv(tau u {c}). The four facets cab, cba', ca'b', cb'a of P are faces of Q (their
planes support P, which contains Q, and the triangles lie in Q), and they form a full cycle around c, so they are all
the facets of Q at c. The point c is not coplanar with a face of tau: each face of tau contains two consecutive edges
of the link cycle (abb' contains ab, ab'; a'bb' contains ba', a'b'; aa'b contains ab, ba'; aa'b' contains a'b', b'a),
so c on its plane would make two adjacent facets of P coplanar. The rest of bd Q is a disc bounded by the cycle
a b a' b', triangulated by faces of Q with vertices in tau, i.e. by faces of the tetrahedron conv(tau), with no interior
vertex; Euler's formula for a disc with 4 boundary vertices and no interior vertex gives exactly two triangles sharing
one diagonal. So bd Q contains exactly the two faces of tau through one diagonal (aa' or bb'). The same holds for
Q' = conv(tau u {c'}). The diagonals for c and c' differ: if both hulls kept the faces aa'b, aa'b', the plane of aa'b
would support Q and Q', hence P = conv(Q u Q'), and would cut P in a face containing the non-adjacent vertices a, a';
no face of the octahedron contains both. Name the pairs so that **Q keeps the faces through aa' and Q' keeps the faces
through bb'.**
*Coordinates.* Affinely
  a = (-1,-1,-1), a' = (1,1,-1), b = (-1,1,1), b' = (1,-1,1),   c = (al, be, ga),   c' = (al', be', -Ga).
**(A) and (B).** In Q the vertex b has degree 3 with neighbours a, a', c (its faces in Q are aa'b, cab, cba'), and
tau u {c} is antipodal (Lemma A.2). Apply Lemmas A.7 and A.8 at b to the point b': write
b' - b = y1 (a - b) + y2 (a' - b) + y3 (c - b), with a - b = (0,-2,-2), a' - b = (2,0,-2), c - b = (al+1, be-1, ga-1),
b' - b = (2,-2,0). The three coordinate equations give y3 = 4/ka, y2 = 1 - 2(al + 1)/ka, y1 = 1 + 2(be - 1)/ka with
ka = al - be + ga + 1 (ka = 0 is inconsistent, and y3 in [0, 1] forces ka >= 4). The conditions y in [0,1]^3 and
y_i + y_j >= 1 read: y3 <= 1 iff ga >= 3 - al + be; y1 + y2 >= 1 iff ga >= 3 + al - be; y1 + y3 >= 1 iff be >= -1;
y2 + y3 >= 1 iff al <= 1; y1 <= 1 iff be <= 1; y2 <= 1 iff al >= -1; and y1, y2 >= 0 then follow
(al + be + ga - 1 >= 2 + 2 min(al, be) >= 0 and -al - be + ga - 1 >= 2 - 2 max(al, be) >= 0). So
  **(A)  -1 <= al, be <= 1  and  ga >= 3 + |al - be|.**
The linear map sig(x, y, z) = (x, -y, -z) sends a, a', b, b' to b, b', a, a' and Q' to a hull of the previous kind,
with c replaced by sig(c') = (al', -be', Ga) (it keeps the faces through sig(bb') = aa'). So
  **(B)  -1 <= al', be' <= 1  and  Ga >= 3 + |al' + be'|.**
Consequently the shadow of P on the xy-plane is the square S = [-1,1]^2 with tau at its corners, the planes x = +-1 and
y = +-1 support P, c is the unique highest and c' the unique lowest vertex.
*The conclusion of Lemma A.17 in coordinates.* The four pairs of opposite facets of P are abc and a'b'c', etc.; two
opposite facets are parallel exactly when c and c' lie on opposite side planes:
  (al, al') = (1, -1) or (-1, 1), or (be, be') = (1, -1) or (-1, 1).                       (conclusion)
(For instance al = 1, al' = -1: the planes x = 1 and x = -1 contain {a', b', c} and {a, b, c'}.)
*Abbreviations.* A1 = 1 - al, A2 = 1 + al, B1 = 1 - be, B2 = 1 + be, and primed versions with al', be';
  g+ = ga - 3 + al - be,  g- = ga - 3 - al + be,  h+ = ga - 1 + al + be,  h- = ga - 1 - al - be,
  G+ = Ga - 1 - al' + be', G- = Ga - 1 + al' - be', H+ = Ga - 3 - al' - be', H- = Ga - 3 + al' + be'.
All sixteen are >= 0 under (A), (B): the A's and B's by the square; g+-, H+- by (A), (B); h+- >= ga - 3 >= 0;
G+ >= 2 + |al' + be'| - (al' - be') >= 2 - 2 min(al', -be') >= 0, with G+ = 0 only if (al', be', Ga) = (1, -1, 3),
and G- = 0 only if (al', be', Ga) = (-1, 1, 3). Ratios rho_X = n_X / d_X (always cross-multiplied):

| X | n_X | d_X | conclusion pattern when n_X = d_X = 0 |
|---|---|---|---|
| A+ | A1 | A2' | (al, al') = (1, -1) |
| B+ | B2 | B1' | (be, be') = (-1, 1) |
| A- | A2 | A1' | (al, al') = (-1, 1) |
| B- | B1 | B2' | (be, be') = (1, -1) |

Families (P, Q) and (P', Q'): T = (g+, G+), B = (g-, G-), R = (h+, H+), L = (h-, H-). Eight linear forms:
  tau_A+ = g+ A2' - G+ A1,  tau_B+ = g+ B1' - G+ B2   (family T),
  tau_A- = g- A1' - G- A2,  tau_B- = g- B2' - G- B1   (family B),
  sig_A+ = h+ A2' - H+ A1,  sig_B- = h+ B2' - H+ B1   (family R),
  sig_A- = h- A1' - H- A2,  sig_B+ = h- B1' - H- B2   (family L).
In every case tau_X = d_X P - n_X Q and sig_Y = d_Y P' - n_Y Q' for the family (P, Q), respectively (P', Q'), of the
form.

**Lemma A.13.** Under (A), (B): every n in N_c(P) has n_z >= 0, and every n with c' minimal (n in -N_c'(P)) has
n_z >= 0.

*Proof.* (al, be) is in S, so (al, be) = sum lam_v (v_x, v_y) with convex weights over v in tau. Then
sum lam_v (c - v) = (0, 0, ga - sum lam_v v_z), and ga - sum lam_v v_z >= ga - 1 > 0. For n in N_c, n.(c - v) >= 0 for
all v, so n_z >= 0. For c': sum lam'_v (c' - v) has third coordinate <= -Ga + 1 < 0, and n.(c' - v) <= 0. []

**Lemma A.14 (the four far pairs in closed form).** Under (A), (B):
  (c, b) antipodal  =>  tau_A+ >= 0 or tau_B+ >= 0;      (c, b') antipodal  =>  tau_A- >= 0 or tau_B- >= 0;
  (c', a') antipodal =>  sig_A+ <= 0 or sig_B- <= 0;     (c', a) antipodal  =>  sig_A- <= 0 or sig_B+ <= 0.

*Proof for (c, b).* A witness may be oriented with c maximal and b minimal over X. By Lemma A.13, n_z >= 0. Minimality
of b against a, a', b' gives n.(a - b), n.(a' - b), n.(b' - b) >= 0, which for n = (p, q, r) read -q - r >= 0,
p - r >= 0, p - q >= 0. With r >= 0 this gives n = r g0 + lam e1 + mu(-e2) with g0 = (1, -1, 1) and r, lam, mu >= 0.
The values over tau are n.a = mu - lam - r, n.a' = lam - mu - r, n.b = -r - lam - mu, n.b' = 3r + lam + mu, so b' is
maximal over tau, and the witness satisfies (i) n.c >= n.b' and (ii) n.c' >= n.b. Since g0.(c - b') = g+,
e1.(c - b') = -A1, -e2.(c - b') = -B2, g0.(c' - b) = -G+, e1.(c' - b) = A2', -e2.(c' - b) = B1':
  (i)  r g+ - lam A1 - mu B2 >= 0,       (ii)  -r G+ + lam A2' + mu B1' >= 0.
If r = 0, then (lam, mu) != 0 and lam A1 + mu B2 <= 0 force A1 = 0 or B2 = 0, so tau_A+ = g+ A2' >= 0 or
tau_B+ = g+ B1' >= 0. If r > 0, set r = 1 and suppose tau_A+ < 0 and tau_B+ < 0; then G+ > 0, A1 > 0 and B2 > 0.
Adding G+ times (i) and g+ times (ii) gives lam tau_A+ + mu tau_B+ >= 0, so lam = mu = 0, and (ii) reads -G+ >= 0, a
contradiction.
*The other three pairs.* The map nu(x, y, z) = (-x, -y, z) preserves the normal form, swaps a <-> a' and b <-> b', and
negates al, be, al', be'; it exchanges A1 <-> A2, B1 <-> B2 (and the primed versions), g+ <-> g-, G+ <-> G-,
h+ <-> h-, H+ <-> H-, maps the pair (c, b) to (c, b'), and turns tau_A+, tau_B+ into tau_A-, tau_B-. The map sig of
A.12 exchanges the roles of top and bottom: the new top is sig(c') = (al', -be', Ga), the new bottom sig(c) =
(al, -be, -ga), and the new parameters are al~ = al', be~ = -be', ga~ = Ga, al~' = al, be~' = -be, Ga~ = ga. Hence the
new A1 is A1', the new B2 is B1', the new A2' is A2, the new B1' is B2, the new g+ is H-, the new G+ is h-, and the new
tau_A+, tau_B+ equal -sig_A-, -sig_B+. The new pair (c, b) is (sig(c'), sig(a)), the image of (c', a). This gives the
(c', a) line; applying nu to it (h- <-> h+, H- <-> H+, A1' <-> A2', A2 <-> A1, B1' <-> B2', B2 <-> B1) turns
sig_A-, sig_B+ into sig_A+, sig_B- and gives the (c', a') line. []

**Lemma A.15 (identities).** For a lower index X (tau-family F1 in {T, B}) and an upper index Y (sig-family F2 in
{R, L}) let D_XY = n_X d_Y - n_Y d_X, and let (pi, pi') = (B2, B2') for (T, R), (A1, A1') for (T, L), (A2, A2') for
(B, R), and (B1, B1') for (B, L). Then
  (I1)  d_Y tau_X - d_X sig_Y = -Q_X D_XY - 2 d_X (pi d_Y + pi' n_Y), where Q_X = G+ if F1 = T and G- if F1 = B;
  (I2)  for X = Y (A+: (T,R); B+: (T,L); A-: (B,L); B-: (B,R)): sig_X - tau_X = 2 (pi d_X + pi' n_X);
  (I3)  D(A+, B-) + D(A-, B+) + D(A+, B+) + D(A-, B-) = 0.

*Proof.* (I1): with tau_X = d_X P - n_X Q and sig_Y = d_Y P' - n_Y Q',
d_Y tau_X - d_X sig_Y = d_X d_Y (P - P') - Q (n_X d_Y - n_Y d_X) + n_Y d_X (Q' - Q). Direct expansion gives the offsets
g+ - h+ = -2 B2, g+ - h- = -2 A1, g- - h+ = -2 A2, g- - h- = -2 B1 and H+ - G+ = -2 B2', H- - G+ = -2 A1',
H+ - G- = -2 A2', H- - G- = -2 B1', i.e. P - P' = -2 pi and Q' - Q = -2 pi'. (I2) is the same computation with X = Y.
(I3): D(A+, B-) = A1 B2' - B1 A2' and D(A-, B+) = A2 B1' - B2 A1' sum to 2(al' be - al be'); D(A+, B+) = A1 B1' - B2 A2'
and D(A-, B-) = A2 B2' - B1 A1' sum to 2(al be' - al' be). []

**Lemma A.16 (degenerate cases).** Under (A), (B), for a simplicial P as in A.12:
(E1) c and c' never lie on one common side plane (A1 = A1' = 0, A2 = A2' = 0, B1 = B1' = 0 or B2 = B2' = 0);
(E2) if the shadow of c' (or of c) is a corner of S, the conclusion holds;
(E3) if the shadow of c' is not a corner, then G+ > 0 and G- > 0.

*Proof.* (E1) That side plane supports P and contains c, c' and two vertices of tau: a face with four vertices, which a
simplicial polytope does not have. (E2) Let the shadow of c' be the shadow of x in tau, and take a witness n for (c, x)
with c maximal and x minimal. n_z >= 0 by Lemma A.13. Minimality of x against c' gives n.(c' - x) >= 0, where
c' - x = (0, 0, -Ga - x_z) has negative third coordinate (Ga >= 3), so n_z <= 0. Hence n = (n-bar, 0) with
n-bar != 0. Over the square, the shadow of x minimises n-bar, and the shadow of c (which is in S and beats every corner)
lies on the face of S maximising n-bar; that face does not contain the shadow of x (as max > min). The maximising face
is a side, or a corner lying on a side not through the shadow of x; so the shadow of c lies on a side of S not
containing the shadow of x, and the parallel side passes through the shadow of x, which is the shadow of c'. So c and
c' lie on opposite side planes: the conclusion. If c lies directly above a corner, the same argument applies to (c', x)
with -N_c' and c - x pointing up. (E3) This is the statement on G+, G- in A.12. []

**Lemma A.17 (octahedra with a non-planar link).** Let P be a simplicial combinatorial octahedron whose six vertices
form an antipodal set and which has a non-planar vertex link. Then P has two parallel opposite facets, and X is 3 + 3
on two parallel planes.

*Proof.* Use the normal form A.12 with the non-planar link at c, c'. Assume that all fifteen pairs are antipodal, that
the conclusion fails, and that (E1), (E2) do not occur. Then no rho_X is 0/0 (by the table), and Q_X > 0 for both lower
families (E3). By Lemma A.14 choose X_T in {A+, B+} and X_B in {A-, B-} with tau >= 0, and Y_R in {A+, B-} and Y_L in
{A-, B+} with sig <= 0.
*Case S: some lower choice equals some upper choice X.* Then tau_X >= 0 >= sig_X, and (I2) gives
pi d_X + pi' n_X <= 0; both terms are >= 0, so both vanish:
  A+: B2 A2' = B2' A1 = 0;  B+: A1 B1' = A1' B2 = 0;  A-: B1 A1' = B1' A2 = 0;  B-: A2 B2' = A2' B1 = 0.
Each line allows four zero patterns. For A+: (A1, A2') = 0 is the conclusion; (B2, B2') = 0 is a common side (E1);
(B2, A1) = 0 puts c at the corner (1, -1); (A2', B2') = 0 puts c' at the corner (-1, -1) (E2). For B+ (A1 or B1' zero,
and A1' or B2 zero): (A1, A1') is the common side x = 1; (A1, B2) puts c at a corner; (B1', A1') puts c' at a corner;
(B1', B2) is (be, be') = (-1, 1), the conclusion. For A- (B1 or A1', and B1' or A2): (B1, B1') common side; (B1, A2) c
at a corner; (A1', B1') c' at a corner; (A1', A2) the conclusion. For B- (A2 or B2', and A2' or B1): (A2, A2') common
side; (A2, B1) c at a corner; (B2', A2') c' at a corner; (B2', B1) the conclusion. All are excluded.
*Otherwise* no lower choice equals an upper one. If X_T = A+, then Y_R = B-, X_B = A- and Y_L = B+; if X_T = B+, then
Y_L = A-, X_B = B- and Y_R = A+. In the first case the available pairs (X, Y) (X lower with tau_X >= 0, Y upper with
sig_Y <= 0) are (A+, B-), (A+, B+), (A-, B-), (A-, B+); in the second they are (B+, A+), (B+, A-), (B-, A+), (B-, A-),
whose D-values are the negatives of the first four. By (I3) some available pair has D_XY >= 0. For it, (I1) with
tau_X >= 0 >= sig_Y and all d >= 0 gives 0 <= d_Y tau_X - d_X sig_Y = -Q_X D_XY - 2 d_X (pi d_Y + pi' n_Y) <= 0, so
D_XY = 0 and d_X (pi d_Y + pi' n_Y) = 0.
* If d_X = 0: then n_X d_Y = D_XY = 0 and n_X != 0 (no 0/0), so d_Y = 0. In every available pair one index is an
  A-index and the other a B-index, so one of A1', A2' and one of B1', B2' vanish: c' is at a corner (E2), excluded.
* If d_X > 0: pi d_Y = pi' n_Y = 0. The eight pairs:
  - (A+, B-), (T, R): B2 B2' = B2' B1 = 0; B2 = B1 = 0 is impossible, so B2' = 0, and D = A1 B2' - B1 A2' = -B1 d_X = 0
    gives B1 = 0: (be, be') = (1, -1), the conclusion.
  - (B+, A-), (T, L): A1 A1' = A1' A2 = 0 forces A1' = 0, then D = -A2 d_X = 0 gives A2 = 0: the conclusion.
  - (B-, A+), (B, R): A2 A2' = A2' A1 = 0 forces A2' = 0, then A1 = 0: the conclusion.
  - (A-, B+), (B, L): B1 B1' = B1' B2 = 0 forces B1' = 0, then B2 = 0: the conclusion.
  - (B+, A+) (T, R): B2 A2' = B2' A1 = 0; (A+, B+) (T, L): A1 B1' = A1' B2 = 0; (A-, B-) (B, R): A2 B2' = A2' B1 = 0;
    (B-, A-) (B, L): B1 A1' = B1' A2 = 0. These are the four lines of Case S: the conclusion, (E1) or (E2).
Every branch contradicts the assumptions. []

### A.6 Proofs of Theorems 3.2, 3.1 and 3.3

*Proof of Theorem 3.2.* All points are vertices (Lemma A.1) and P is 3-dimensional (Lemma A.3). If a facet has more
than three vertices, apply Theorem A.6. Otherwise P is simplicial, of one of the two types of Lemma A.9. The stacked
type is impossible (Lemma A.10). For the octahedron: if at least two of its three links are planar, apply Lemma A.11;
otherwise some link is non-planar, and Lemma A.17 applies after relabelling. []

**Proposition A.18 (degree bound).** If Y is a 6-point antipodal set, every vertex of conv Y has degree at most 4.
(This does not use Lemma A.17.)

*Proof.* If the hull is simplicial, it is an octahedron (4-regular), since the stacked type does not occur (Lemma
A.10). Otherwise Theorem A.6 gives coordinates a = (0,0,0), b = (1,0,0), c = (1,1,0), d = (0,1,0), e = (0, p, 1),
f = (1, q, 1) with p, q in [0,1], the square a b c d being a facet. A corner is not adjacent to the opposite corner (a
diagonal of a facet is not an edge), so the corners have degree at most 4. For e and f:
* p < q: [e, c] is not an edge. On the line l = {x = z = 1/2} the polytope contains the midpoints
  m1 = mid(e, c) = (1/2, (1+p)/2, 1/2), y1 = mid(a, f) = (1/2, q/2, 1/2) and y2 = mid(d, f) = (1/2, (1+q)/2, 1/2), and
  q/2 <= (1+p)/2 < (1+q)/2. If the first inequality is strict, m1 is in the open segment (y1, y2); if it is an equality
  (p = 0, q = 1), m1 = y1 is the midpoint of [a, f]. In both cases an edge [e, c] would be a face containing a
  relative-interior point of a segment of P that it does not contain. So e has at most the neighbours a, b, d, f. The
  map (x, y, z) -> (1 - x, 1 - y, z) preserves the square, exchanges e and f with the new parameters (1 - q, 1 - p)
  (still increasing), and sends c to a; so [f, a] is not an edge, and deg f <= 4.
* p > q: the reflection y -> 1 - y reduces this to p < q.
* p = q: the plane y = p z supports P (c, d have y = 1) and contains the parallelogram a b f e; the plane
  y = 1 - (1 - p) z supports P and contains d c f e. Their diagonals [a, f], [b, e], [d, f], [c, e] are not edges, so
  e is adjacent only to a, d, f, and f only to b, c, e. []

*Proof of Theorem 3.1.* Let |X| >= 7 and P = conv X; all points are vertices (Lemma A.1).
*All degrees are at most 4.* Suppose deg v >= 5. Delete points of X \ {v} one at a time until 6 remain: delete a
current non-neighbour of v if there is one (by Lemma A.4 the degree of v does not drop), otherwise any neighbour (then
the degree was m - 1 >= 6 for the current size m >= 7, and it drops by at most 1). The degree stays >= 5, and the final
6-set is antipodal (Lemma A.2), against Proposition A.18.
*Not simplicial.* A simplicial 3-polytope with V vertices has 3V - 6 edges, but here 2E <= 4V < 6V - 12 for V >= 7. So
P has a facet F with at least 4 vertices, a parallelogram (Lemma A.3); make it the unit square at z = 0, with P in
{z >= 0}.
*Two layers.* For any two points e, f off F, the 6-set F u {e, f} is antipodal and F is a facet of its hull, so Step 1
of Theorem A.6 gives h_e = h_f. So all points off F lie on one plane z = 1, which supports P; they form a planar
antipodal set (Lemma A.2), so there are at most 4 of them, and |X| <= 8.
*Eight points.* The top is then a parallelogram with four vertices. Step 2 of Theorem A.6 (applied in X) gives one
shear putting all four top shadows in [0,1]^2. For two top points e, f, the argument of Step 3 of Theorem A.6 (which
used only the four corners of F and e, f) puts e', f' on two opposite closed edges. If some shadow were in the relative
interior of an edge, every other shadow would lie on the opposite edge (the maximising face containing a
relative-interior point of an edge is that edge), so three top points would be collinear, which is impossible. So the
four shadows are corners, pairwise on opposite edges, hence the four distinct corners, and X = F u (F + e3) after the
shear: a parallelepiped. Conversely, the vertices of a parallelepiped are pairwise antipodal (opposite facet planes). []

**Lemma A.19 (four-cycle lemma).** Consider the 4-cycle with points 0, 1, 2, 3 in cyclic order. A *type* is a
singleton, an adjacent pair {i, i+1}, or the full set. For every finite non-empty family of types, the least number h
of points meeting every member equals the largest number p of pairwise disjoint members.

*Proof.* p <= h always. Full types meet every point and are disjoint from nothing, so we may ignore them (if only full
types occur, h = p = 1). Let S be the set of singletons present. If |S| = 0: two pairs are disjoint if and only if they
are complementary; if a complementary pair is present, p = 2 and {0, 2} meets every pair, so h = 2; otherwise at most two
pairs are present (any three adjacent pairs contain a complementary pair) and they share a point, so h = p = 1. If
|S| = 1, say S = {0}: the pairs avoiding 0 are among {1,2}, {2,3}, which share 2; so h <= 1 + [such a pair is present]
<= p. If S = {0, 1} (adjacent): the only pair avoiding both is {2, 3}; h <= 2 + [it is present] <= p. If S consists of
two opposite points: every adjacent pair meets S, and h = p = 2. If |S| >= 3: every pair meets S, so h <= |S| <= p. []

**Lemma A.20 (square layer).** Let K = conv(A x {0} u B x {1}) as in Lemma 2.13, with B = [-1,1]^2 and A a convex
polygon, segment or point.
(a) The four top corners are pairwise antipodal in K if and only if A has x-width <= 2 and y-width <= 2, i.e. A lies in
a translate of B. After the affine map (x, y, z) -> ((x, y) - (1 - z) w, z) for a suitable vector w in R^2 (it fixes the
top plane pointwise and translates the bottom plane by -w), A lies in B.
(b) Let A be contained in B. Choose 0 < delta < 1 smaller than the max-norm distance from every vertex of A to every
edge line of B not containing it, and let q_sig = (sig1 delta, sig2 delta) for sig in {+,-}^2. For a vertex a of A, the
type tp(a) = {sig : q_sig in S_a} is: all four if a is in int B; the two sig with sig2 = + if a is in the relative
interior of the edge y = -1 (similarly for the other edges: x = -1 gives sig1 = +, y = 1 gives sig2 = -, x = 1 gives
sig1 = -); the single sig = -(sign pattern of a) if a is a corner of B. If tp(a) is not full, S_a lies in the open
half-plane or open quadrant of its type ({y > 0} for the edge y = -1; the open quadrant of sign sig for a corner of type
{sig}).
(c) Two bottom vertices with intersecting types are co-lightable; with disjoint types they are antipodal.
(d) tau_bot = nu_bot. (e) tau_bot = 4 if and only if A = B.

*Proof.* (a) T_B((1,1)) = {p <= 0} coordinatewise, so R_(1,1) = int{p : p <= q - (1,1) for some q in A} =
{p : p < q - (1,1) for some q in A}; T_B((-1,1)) = {p_x >= 0, p_y <= 0}, so
R_(-1,1) = {p : p_x > q'_x + 1, p_y < q'_y - 1 for some q' in A}. These meet if and only if q_x - q'_x > 2 for some
q, q' in A (the y-conditions are both upper bounds). The other adjacent pairs are similar, and R_(1,1) n R_(-1,-1)
non-empty needs q - q' > (2, 2) coordinatewise, which is already excluded. Apply Lemma 2.13(ii).
(b) S_a = int((B - a) + T_A(a)). (i) S_a is contained in int T_B(a): T_A(a) = cone(A - a) is contained in
cone(B - a) = T_B(a) since A is in B, and B - a is in T_B(a). (ii) S_a contains int B - a, since 0 is in T_A(a). For a
in int B, a + q_sig is in int B by the choice of delta, so every q_sig is in S_a. For a in the relative interior of the
edge y = -1, int T_B(a) = {y > 0}, so S_a lies there and the q_sig with sig2 = - are not in S_a, while
a + q_(+-,+) = (a_x +- delta, -1 + delta) is in int B. For the corner a = (1,1), int T_B(a) is the open quadrant
{x < 0, y < 0}, and a + q_(-,-) is in int B. Other edges and corners follow by symmetry.
(c) A common sig puts q_sig in S_a n S_a', and the direction (q_sig, 1) lights both. Two disjoint types are disjoint
arcs of the 4-cycle (++, -+, --, +- in cyclic order), and their regions are separated by a coordinate axis: e.g.
{y > 0} and the quadrant {x < 0, y < 0}, or {y > 0} and {y < 0}, or two different open quadrants. Apply Lemma
2.13(ii).
(d) If points q_sig, sig in H, meet every type, they pierce every S_a; so tau_bot <= h. Pairwise disjoint types belong
to pairwise antipodal vertices by (c); so p <= nu_bot. By Lemma A.19, tau_bot <= h = p <= nu_bot <= tau_bot.
(e) tau_bot = 4 needs four pairwise disjoint types, i.e. four singletons: A has a vertex at every corner of B, so A = B;
conversely the four corners of A = B have disjoint types. []

*Proof of Theorem 3.3.* By Theorem 3.1, conv X has a parallelogram facet F, and the other three points lie on one plane
parallel to F, with no point of X between; three points off F are not collinear (Lemma A.1). So conv X is a prismatoid
(Lemma 2.13) with top layer F and bottom layer a triangle A; make F = B = [-1,1]^2 at height 1 and A at height 0. The
four top corners are pairwise antipodal, so by Lemma A.20(a) we may assume A is contained in B. The three bottom
vertices are pairwise antipodal, so by Lemma A.20(c) their types are pairwise disjoint and not full (a full type meets
everything). Three pairwise disjoint arcs of size 1 or 2 on a 4-cycle are either three singletons (three corners of B)
or one adjacent pair together with the two singletons complementary to it (a point in the relative interior of an edge
and the two corners of the opposite edge). Map B to [0,1]^2 (top at z = 1, bottom at z = 0). In the first case, rotate
so that the missing corner is (0,1): X = X_0. In the second, rotate so that the edge point is (0, s', 0) on x = 0 and
the corners are (1,0,0), (1,1,0), with 0 < s' < 1; reflect y -> 1 - y if s' > 1/2. Conversely, X_s is antipodal for
every s in [0, 1]: each pair of its points differs in a coordinate in which one point has value 0 and the other value 1
(top against bottom: z; inside the top square or the bottom triangle: x or y; b = (0,s,0) against (1,0,0) or (1,1,0):
x), and those coordinate planes support conv X_s. []

---------------------------------------------------------------------------------------------------

## Appendix B. Prismatoids and the proof of Theorem 6.1

### B.1 Prismatoids

**Theorem B.1 (prismatoids).** Let K = conv(A x {0} u B x {1}) be 3-dimensional, with A and B convex polygons,
segments or points. Then
(1) I(K) = tau_top + tau_bot <= I(A) + I(B) <= 8, with the convention I(segment) = 2, I(point) = 1;
(2) if I(K) >= 7, then nu(K) = I(K);
(3) I(K) = 8 if and only if K is a parallelepiped.

*Proof.* The first equality is Lemma 2.13(iii).
*tau_top <= I(B).* If B is a segment or a point, tau_top is at most the number of top vertices, which is 2 = I(B) or 1.
If B is a polygon, fix a in A and c in int B, and let d_1, ..., d_m (m = I(B)) illuminate B in its plane. For each top
vertex b some d_i lights b in B, i.e. d_i is in int T_B(b) (Lemma 2.4 and Remark 2.9). R_b contains
(a - b) + int T_B(b) (Lemma 2.13(i)). The point p_i = a - c + t d_i is in (a - b) + int T_B(b) if and only if
t d_i + (b - c) is in int T_B(b), if and only if d_i + (b - c)/t is in int T_B(b); for t large this holds for all of the
finitely many pairs (b, i) with d_i in int T_B(b) (an open condition). So p_1, ..., p_m pierce every R_b. Symmetrically
tau_bot <= I(A). Lemma 2.10 gives I(A), I(B) <= 4, which proves (1).
*(2).* A layer that is a segment or a point gives I(K) <= 2 + 4 = 6, so both layers are polygons. Since
tau_top, tau_bot <= 4 and the sum is >= 7, one of them is 4 and the other is >= 3; by the symmetry z -> 1 - z let
tau_top = 4. Then I(B) >= 4, so B is a parallelogram (Lemma 2.10); affinely B = [-1,1]^2. B has four vertices and
tau_top = 4, so the four sets R_b are pairwise disjoint (two meeting sets could share a point, giving tau_top <= 3);
so nu_top = 4, the four top corners are pairwise antipodal, and by Lemma A.20(a) we may assume A is contained in B.
Lemma A.20(d) gives tau_bot = nu_bot. Hence nu(K) = nu_top + nu_bot = tau_top + tau_bot = I(K).
*(3).* If I(K) = 8, the proof of (2) applies with tau_bot = 4, so A = B (Lemma A.20(e)) and K is a prism over a
parallelogram, a parallelepiped. Conversely, a parallelepiped has 8 pairwise antipodal vertices, so I >= 8, and the
eight directions -sig_w (in the cube picture) light its vertices. []

*Remark.* Every vertex must lie in one of the two layers: a vertex strictly between the two planes can be lit by a
horizontal direction, and Lemma 2.13(iii) fails.

### B.2 The slice lemma

Notation. For a facet F = P n {z = 1} of a polytope P contained in {z <= 1}, bars denote (x, y)-parts, and
T_F(v) = cone(F-bar - v-bar) is the planar tangent cone of the polygon F at its vertex v.

**Lemma B.2 (slice lemma).** For a vertex v of F, the directions (delta, -1) lighting v are exactly those with delta in
int(Sigma_v), where
  Sigma_v = X_v + T_F(v),   X_v = conv{ (w-bar - v-bar)/(1 - w_z) : w a vertex of P with w_z < 1 }.
Every direction lighting v has d_z < 0. Two vertices v, w of F are co-lightable if and only if int Sigma_v meets
int Sigma_w, and antipodal if and only if there is f != 0 with f in N_F(v), -f in N_F(w) and
max f(X_v) <= min f(X_w) (N_F(v) the planar normal cone of F at v). In absolute coordinates, X_v + v-bar is the central
projection from v onto the plane z = 0 of the vertices of P below F.

*Proof.* T_v(P) is generated by w - v over the vertices w. Those with w_z < 1 scale to ((w-bar - v-bar)/(1 - w_z), -1);
those in F give the horizontal generators w-bar - v-bar. The section at height -1 of a cone generated by vectors with
z <= 0 (some < 0) is the convex hull of the scaled negative ones plus the cone of the horizontal ones, i.e. Sigma_v.
T_v is 3-dimensional and the plane d_z = -1 meets its interior, so the section of int T_v is int Sigma_v; T_v lies in
{d_z <= 0}, so lighting directions have d_z < 0 and can be scaled to height -1. For co-lightability apply Lemma 2.5
within this plane. The open convex sets int Sigma_v, int Sigma_w are disjoint if and only if some f != 0 separates
them: sup over Sigma_v of f <= inf over Sigma_w of f. The sup is finite only if f <= 0 on T_F(v) (f in N_F(v)), and
the inf only if f >= 0 on T_F(w) (-f in N_F(w)); for such f the cone parts contribute 0, so the condition is
max f(X_v) <= min f(X_w). Conversely such an f separates. []

**Lemma B.3 (quadrant rules).** Let (u, w) be linear coordinates in the plane z = 0, and int(X + C), int(X' + C') sets
as in Lemma B.2, with X, X' compact convex and C, C' closed cones with non-empty interior. They meet if and only if
x' - x is in int C - int C' for some x in X, x' in X'. In particular:
(Q1) if C = {u >= 0, w >= 0} and C' = {u <= 0, w >= 0}, they are disjoint if and only if max u(X') <= min u(X);
(Q2) if C = {u <= 0, w >= 0} and C' = {u >= 0, w <= 0}, they meet if and only if some x in X, x' in X' have
x'_u < x_u and x'_w > x_w.

*Proof.* int(X + C) = X + int C for compact convex X. A common point x + c = x' + c' gives x' - x = c - c'. Here
int C - int C' is {u > 0} in (Q1) and {u < 0, w > 0} in (Q2). []

### B.3 HT8 configurations

**Definition.** A *layering* of a 5-point set T is a split T = A u D with |A| = 3, |D| = 2, the line through D
parallel to aff A, and D not in aff A. Its plane Pi'(A, D) is the plane through D parallel to aff A.

From now on until Theorem B.7, P is an HT8 configuration (Lemma 2.11(b)): V(P) = S u T, S = {a, b, c}, |T| = 5, the
pairs ab, bc, ca are co-lightable, no direction lights a, b, c together, and all other 25 pairs are antipodal. Two
facts: **(P0)** if P lies between two distinct parallel planes and v, w are vertices on different ones, then v and w are
antipodal (by definition); **(Pr)** not all 8 vertices lie on two parallel planes: otherwise P is a prismatoid with
I = 7 and nu = 6, against Theorem B.1(2).

**Lemma B.4.** (i) For every x in S there is a layering (A_x, D_x) of T with x in Pi'(A_x, D_x).
(ii) No layering has all three S-vertices on its plane.
(iii) T is affinely equivalent to
  T_al = {s = (0,0,0), t = (1,0,0), r = (0,1,0), q = (0,0,1), p = (al,1,1)}  for some real al,
with the two layerings L1 = ({r,s,t}, {p,q}) (plane Pi' = {z = 1}) and L2 = ({q,s,t}, {p,r}) (Pi' = {y = 1}).

*Proof.* (i) T u {x} is pairwise antipodal in P, hence an antipodal set (Lemma A.2); by Theorem 3.2 it lies on two
parallel planes with three points each. x has two T-points D_x on its plane, the other three A_x are on the other
plane, and A_x is not collinear (Lemma A.1). (ii) Otherwise all 8 vertices lie on the two planes, against (Pr).
(iii) By (i) and (ii), T has two different layerings (A, D) != (A', D'); since A = T \ D, D != D'.
*Case |D n D'| = 1:* D = {p, q}, D' = {p, r}, A = {r, s, t}, A' = {q, s, t}. The points s, t, r, q are affinely
independent: otherwise q is in aff A, then so is p (on a line through q parallel to aff A), and T is planar; but then
T u {x} would contain five coplanar points of an antipodal set, against Lemmas A.2-A.3. Map s, t, r, q to 0, e1, e2, e3.
aff A = {z = 0} and pq parallel to it give p_z = 1; aff A' = {y = 0} and pr parallel to it give p_y = 1. So
p = (al, 1, 1).
*Case D n D' empty:* D = {p, q}, D' = {r, s}, A = {r, s, t}, A' = {p, q, t}. Both planes aff A and aff A' contain t
and are parallel to both directions pq and rs. If pq and rs were not parallel, the planes would coincide and T would be
planar. So pq is parallel to rs, p, q, r, s are coplanar, hence (Lemmas A.2, A.3) a parallelogram, and T is a
parallelogram plus an apex; affinely T = T_0 = {0, e1, e2, e3, (0,1,1)} (the square s, r, p, q in x = 0, apex t). []

**Lemma B.5 (layerings and symmetries of T_al).** For each 2-subset D of T_al, "D parallel to aff(T_al \ D)" is one
linear condition on al: {p,q}, {p,r}: always; {p,s}: al = -2; {p,t}: al = 1; {q,s}, {r,s}: al = 0; {q,t}, {r,t}:
al = -1; {q,r}, {s,t}: never. So T_al has exactly the layerings L1 and L2, plus one more if al is in {-2, 1} and two
more if al is in {-1, 0}. The map sig(x, y, z) = (x, z, y) fixes T_al (exchanging q and r) and swaps L1 and L2. The map
phi(x, y, z) = (1 - x - y - z, y, z) maps T_al to T_{-1-al} (exchanging s and t), fixes the planes y = 1 and z = 1 and
the layerings L1, L2, and is an involution. T_0 and T_{-1} are square pyramids (with squares s, r, p, q and t, r, p, q).

*Proof.* Normals of the planes aff(T \ D): {p,q}: z = 0; {p,r}: y = 0; {p,s}: plane qrt, normal (1,1,1), and
(1,1,1).(p - s) = al + 2; {p,t}: plane x = 0, (p - t)_x = al - 1; {q,s}: plane prt, normal (1, 1, -al), q - s = e3
gives -al; {r,s}: plane pqt, normal (-1, al, -1), r - s = e2 gives al; {q,t}: plane prs, normal (1, 0, -al),
q - t = (-1, 0, 1) gives -1 - al; {r,t}: plane pqs, normal (-1, al, 0), r - t = (-1, 1, 0) gives 1 + al; {q,r}: plane
pst, normal (0, -1, 1), q - r = (0, -1, 1) gives 2; {s,t}: plane pqr, normal (-1, al, al), t - s gives -1. In each case
D is off the plane. phi: s -> (1,0,0) = t, t -> s, r -> r, q -> q, p -> (-1 - al, 1, 1). []

**Lemma B.6 (location lemma).** For x = (w1, w2, 1) write w = (w1, w2), d = (al, 1), and let
Delta1 = conv{(1, 0), (1 + al, 1), (1 + al, -al)} and Delta2 = d - Delta1. If T_al u {x} is antipodal and x is on z = 1,
then:
(a) al > 1 is impossible;
(b) if 0 < al <= 1: w is in {(1, 0), (al - 1, 1)};
(c) if -1 < al < 0: w is in Delta1 u Delta2 (in particular 0 <= w2 <= 1 and w1 is in [1 + al, 1] u [al - 1, -1]);
(d) if al = 0: w1 = +-1, with w2 in [-1, 1] when w1 = 1 and w2 in [0, 2] when w1 = -1.
By phi, al < -2 is impossible and -2 <= al < -1 gives w in {(-1, 0), (al + 1, 1)}; al = -1 is the phi-image of (d). By
sig, the same statements hold on the plane y = 1 with (x, z) in place of (x, y).

*Proof.* Y = T_al u {x} has s, t, r at z = 0 and q, p, x at z = 1. By Lemma 2.6, Y is antipodal if and only if every
difference of two of its points lies on bd conv(Y - Y). The cross differences have z = +-1 and lie on the supporting
planes z = +-1. The differences with z = 0 form H1 = +-{(1,0), (0,1), (1,-1)} (from the bottom) and
H2 = +-{d, w, w - d} (from the top). The section of conv(Y - Y) at z = 0 is K := conv(H1 u H2): a point of
conv(Y - Y) at height 0 is a convex combination in which the weight at height +1 equals the weight at height -1;
pairing them, (top_i - bot_j) + (bot_k - top_l) = (top_i - top_l) + (bot_k - bot_j) is twice an average of a point of
H2 u {0} and a point of H1 u {0}, and 0 is in conv H1. A point in the relative interior of a middle section of a
3-polytope is interior to it, and a relative boundary point of the section is a boundary point. So **Y is antipodal if
and only if the 12 points of H1 u H2 lie on bd K**.
K is centrally symmetric. Let rho(y) = max{x : (x, y) in K} (concave on the y-range of K); then
min{x : (x, y) in K} = -rho(-y), and for y strictly inside the y-range a point of K at height y is on bd K if and only
if it or its negative is on the graph of rho.
*The line y = 1* carries (-1, 1), (0, 1) (from H1) and d = (al, 1). If al is not in {-1, 0}, these are three distinct
points, and the middle one would be interior if K had a point with y > 1 (K also has points with y < 1). So K is
contained in {|y| <= 1}, and since w and w - d are in K, 0 <= w2 <= 1.
*Values of rho.* (1, 0) is on bd K and (-1, 0) is in K, so rho(0) = 1. Also rho(-1) >= 1 (as (1, -1) is in K) and
rho(1) >= max(0, al).
(a) al > 1: rho(0) >= (rho(1) + rho(-1))/2 >= (al + 1)/2 > 1, a contradiction.
(b) 0 < al < 1. Concavity with rho(0) = 1, rho(-1) >= 1, rho(1) >= al gives: rho >= 1 on [-1, 0]; rho <= 1 on [0, 1]
  (writing 0 as the convex combination (y/(1 + y)).(-1) + (1/(1 + y)).y, concavity gives
  1 = rho(0) >= (y rho(-1) + rho(y))/(1 + y) >= (y + rho(y))/(1 + y) for y in (0, 1]); rho(y) >= 1 + (al - 1) y on
  [0, 1]; rho(y) <= 1 + (al - 1) y for y < 0 (from rho(0) >= (rho(y) - y rho(1))/(1 - y)).
  Let 0 < w2 < 1. If w is on the graph: w1 = rho(w2) <= 1; then "w - d on the graph" gives w1 - al = rho(w2 - 1) >= 1,
  i.e. w1 >= 1 + al > 1, and "d - w on the graph" gives al = rho(w2) + rho(1 - w2) >= 2 + (al - 1) = 1 + al. Both are
  false. So -w is on the graph: -w1 = rho(-w2) >= 1, i.e. w1 <= -1; then "w - d on the graph" needs w1 >= 1 + al, and
  "d - w on the graph" gives al - w1 = rho(1 - w2) <= 1, i.e. w1 >= al - 1 > -1. Both are false. So w2 is 0 or 1.
  If w2 = 1, w - d = (w1 - al, 0) is on bd K, so w1 = al +- 1; w1 = al + 1 puts (1 + al, 1) in K, so rho(1) >= 1 + al
  and rho(0) >= (2 + al)/2 > 1. If w2 = 0, then w1 = +-1, and w1 = -1 puts d - w = (al + 1, 1) in K, the same
  contradiction. Remaining: (al - 1, 1) and (1, 0).
  al = 1: rho(0) = 1 >= (rho(1) + rho(-1))/2 >= 1 forces rho(1) = rho(-1) = 1 and rho = 1 on [-1, 1]; with K in
  {|y| <= 1} and (1, 1), (1, -1) in K, K = [-1,1]^2. Then w - d = (w1 - 1, w2 - 1) in K gives w1, w2 >= 0, and w, w - d
  on the boundary give (w1 = 1 or w2 = 1) and (w1 = 0 or w2 = 0): w is (1, 0) or (0, 1) = (al - 1, 1).
(c) -1 < al < 0. Now rho(1) >= 0, so rho >= 1 - y on [0, 1], rho >= 1 on [-1, 0], rho <= 1 on [0, 1], and
  rho(y) <= (1 - y) + y rho(1) <= 1 - y on [-1, 0]. Let 0 < w2 < 1; w must satisfy one of four combinations.
  (A) w and d - w on the graph: al = rho(w2) + rho(1 - w2) >= (1 - w2) + w2 = 1 > al. False.
  (D) -w and w - d on the graph: w1 <= -1 and w1 - al = rho(w2 - 1) >= 1, so w1 >= 1 + al > 0. False.
  (B) w and w - d on the graph: w1 = rho(w2) <= 1, w1 - al = rho(w2 - 1) >= 1, and concavity at
  0 = w2 (w2 - 1) + (1 - w2) w2 gives 1 = rho(0) >= w2 (w1 - al) + (1 - w2) w1 = w1 - al w2; with rho(w2) >= 1 - w2,
  w1 + w2 >= 1. With w1 >= 1 + al these three inequalities define Delta1 (its edges lie on w1 + w2 = 1 through (1,0)
  and (1+al,-al), on w1 - al w2 = 1 through (1,0) and (1+al,1), and on w1 = 1 + al). So w is in Delta1.
  (C) -w and d - w on the graph: this is (B) for d - w, so w is in Delta2.
  If w2 = 1: w1 = al +- 1, the vertices (1 + al, 1) of Delta1 and (al - 1, 1) of Delta2. If w2 = 0: w1 = +-1, the
  vertices (1, 0) of Delta1 and (-1, 0) of Delta2.
(d) al = 0. Now d = (0, 1) is in H1. The map psi(x, y) = (-x, x + y) preserves H1 and d and maps {+-w, +-(w - d)} to
  the same set for psi(w); it changes the sign of w1. If w1 = 0, q, p, x are collinear and Y is not antipodal (Lemma
  A.1). Let w1 > 0. *If w1 > 1:* (1, 0) and (1, -1) are on bd K and K has points with x > 1 (namely w) and with x < 1,
  so the fibre of K at x = 1 is exactly [-1, 0] (a longer fibre would put (1, 0) or (1, -1) in the interior). The upper
  boundary U of K is concave with U(0) >= 1, U(1) = 0, U(w1) >= w2; so 0 = U(1) >= ((w1 - 1) U(0) + U(w1))/w1 gives
  w2 <= 1 - w1 < 0. The lower boundary Lo is convex with Lo(0) <= -1, Lo(1) = -1, Lo(w1) <= w2 - 1; so
  -1 <= ((w1 - 1)(-1) + w2 - 1)/w1 gives w2 >= 0. Contradiction. *If 0 < w1 < 1:* the fibre of K at x = w1 contains
  [-1, 1 - w1] (segments from (0,1) to (1,0) and from (0,-1) to (1,-1)), of length 2 - w1 > 1; but w and w - d are
  distinct boundary points at the same abscissa w1, strictly inside the x-range [-1, 1] of K, so they are the two ends
  of that fibre, at distance 1. Contradiction. So w1 = 1 (and w1 = -1 when w1 < 0, by psi). *For w1 = 1:* all points of
  H1 u H2 have |x| <= 1, so the lines x = +-1 support K; U(1) = max(0, w2), U(-1) = max(1, 1 - w2), and (0, 1) on bd K
  gives U(0) = 1, so concavity gives (max(0, w2) + max(1, 1 - w2))/2 <= 1, i.e. -1 <= w2 <= 1. psi maps (1, v) to
  (-1, 1 + v), giving 0 <= w2 <= 2 for w1 = -1. []

**Square-pyramid form.** For al = 0 the map (Y, Z, H) = (2y - 1 + x, 2z - 1 + x, x) sends T_0 to the square
Q4 = {(+-1, +-1, 0)} (s, r, q, p to (-1,-1), (1,-1), (-1,1), (1,1)) with apex t = (0, 0, 1). The four layerings of T_0
have D = a side of the square. For D = {p, q} (the side Z = 1), Lemma B.6(d) says that x lies on
{(Y, 2, 1) : |Y| <= 2} (w1 = 1) or on {(Y, 0, -1) : |Y| <= 2} (w1 = -1). The affine symmetries of the square pyramid act
transitively on the sides, so every S-vertex has height H = +-1, and those at H = -1 lie on the cross
{(Y, 0, -1) : |Y| <= 2} u {(0, Z, -1) : |Z| <= 2}. For al = -1 the same holds after phi.

**Theorem B.7.** No HT8 configuration exists.

*Proof.* By Lemma B.4, T = T_al for some al, and every S-vertex lies on the plane of some layering of T_al, in the set
given by Lemma B.6 (or its images under sig, phi and, at al = 1, the permutation symmetry); not all three lie on one
plane (Lemma B.4(ii)). The values of al split into the cases SP, E, I and II.
**Case SP: al in {0, -1} (square-pyramid form).** The vertex heights are H = 0 (square), 1 (t) and +-1 (S), so the
planes H = 1 and H = -1 support P. An S-vertex at H = 1 and one at H = -1 would be antipodal (P0); all of them at H = 1
would put all vertices on H in {0, 1}, against (Pr). So all three lie on the cross at H = -1; they are not collinear
(Lemma A.1), so after relabelling (and possibly exchanging Y and Z) a = (Y1, 0, -1), b = (Y2, 0, -1) with Y1 < Y2, and
c = (0, Z3, -1) with Z3 != 0. F_b = conv(a, b, c) = P n {H = -1} is the bottom facet. Apply Lemma B.2 upside down to
F_b: the vertices above it are the square (one unit up) and t (two units up); the projection of t from v onto H = 0 is
v-bar/2, which lies in Q4-bar = [-1,1]^2 because |Y|, |Z| <= 2 on the cross. So X_v + v-bar = Q4-bar for v = a, b, c.
Hence:
* v, w in S are antipodal if and only if some f in N_F(v) with -f in N_F(w) has
  width_f(Q4-bar) <= f(v-bar) - f(w-bar) = width_f(F_b);
* if a translate z + F_b lies in int Q4-bar, then z is in int(Q4-bar - v-bar) = int X_v for v = a, b, c, and the
  direction (z, 1) lights a, b, c together.
The triple is not lit, so F_b does not fit in the open square: its Y-width or its Z-width is >= 2. The Z-width is
|Z3| <= 2; if it is 2, f = (0, sign Z3) is maximal on F_b at c and minimal at a, with width 2 = width_f(Q4-bar), so a
and c are antipodal. If the Y-width is >= 2, f = +-e_Y between the leftmost and the rightmost of a, b, c (a and b if
Y1 < 0 < Y2; a and c if Y2 <= 0; c and b if Y1 >= 0) gives width >= 2: an antipodal S-pair. Contradiction.
**From now on al is not in {0, -1}.**
**Case E: al > 1 or al < -2.** Only L1 and L2 exist (Lemma B.5), and Lemma B.6(a) and its sig- and phi-images leave no
place for an S-vertex.
**Case I: 0 < al <= 1 or -2 <= al < -1.** By phi we may assume 0 < al <= 1. If al < 1, only L1 and L2 exist, and Lemma
B.6(b) with sig confines S to {(1,0,1), (al-1,1,1)} u {(1,1,0), (al-1,1,1)}, a 3-point set, so S is that set. But
(1,0,1) and (1,1,0) lie on y = 0 and y = 1, which support P (all vertices have 0 <= y <= 1): they are antipodal (P0), a
contradiction. If al = 1, T_1 = {0, e1, e2, e3, (1,1,1)} is invariant under coordinate permutations, the third layering
({p,t}, plane x = 1) is the image of L1, and Lemma B.6(b) on the three planes gives S contained in
{(1,0,1), (0,1,1), (1,1,0)}; so P is the unit cube, all of whose vertex pairs are antipodal. Contradiction.
**Case II: -1 < al < 0.** Only L1 and L2 exist. If at least two S-vertices are on z = 1, call them a, c; otherwise at
least two are on y = 1 and not on z = 1, and sig exchanges the planes; so we may assume a, c on z = 1 and b on y = 1. If
b were on z = 1 too, all 8 vertices would be on z in {0, 1}, against (Pr). By Lemma B.6(c) (and sig for b), every
S-vertex has y and z in [0, 1], so P is contained in {0 <= y <= 1, 0 <= z <= 1}; b = (b1, 1, b3) with 0 < b3 < 1
(b3 = 0 would put all vertices on z in {0, 1}). F = P n {z = 1} = conv(q, p, a, c) is a facet; below it are r, s, t
(z = 0) and b. Let ka(x, y) = x - al y, which vanishes on the line qp (q-bar = 0, p-bar = d). ka > 0 on Delta1 (values
1, 1, 1 + al + al^2 at its vertices) and ka < 0 on Delta2 = d - Delta1, so a and c are off the line qp. In Lemma B.2 for
F, the projection of b from v onto z = 0 is beta_v = v-bar + lam (b-bar - v-bar) with lam = 1/(1 - b3) > 1 and
b-bar = (b1, 1), and X_v + v-bar = conv(r-bar, s-bar, t-bar, beta_v) =: A_v^+. Write A = conv(r-bar, s-bar, t-bar).
*Case II(ii): a and c on opposite sides of qp.* Then q, a, p, c are in convex position in this cyclic order. The four
adjacent pairs qa, ap, pc, cq are antipodal in P, hence in the polygon F (Lemma A.2), so each pair of adjacent angles
sums to at most pi (Lemma A.3); the four sums total 4 pi, so all equal pi and F is a parallelogram. In the frame
u = a-bar - q-bar, w = c-bar - q-bar (origin q-bar), the cones T_F(q), T_F(a), T_F(p), T_F(c) are the quadrants ++, -+,
--, +-. (Q1) for (q, a) gives max u(A_a^+) - 1 <= min u(A_q^+) =: m. Since u(c-bar) = u(q-bar) = 0,
u(beta_c) = lam u(b-bar) = u(beta_q), so min u(A_c^+) = m too. Hence y_u - y'_u <= (m + 1) - m = 1 for y in A_a^+ and
y' in A_c^+. With X_a = A_a^+ - (1, 0) and X_c = A_c^+ - (0, 1), (Q2) for (a, c) needs x'_u < x_u, i.e.
y'_u < y_u - 1, which is impossible. So a and c are antipodal: a contradiction.
*Case II(i): a and c on the same side.* phi maps Case II to itself (al -> -1 - al stays in (-1, 0)), fixes the planes
y = 1 and z = 1 and reverses the sign of ka; so we may assume a, c in Delta1, named so that F has cyclic order
q, a, c, p. The adjacent pairs qa, cp, pq are antipodal, so angle(q) + angle(a) <= pi and angle(c) + angle(p) <= pi,
with total 2 pi: both are equalities, so ac is parallel to qp, c = a + tau d with tau > 0. Let
om = ka(a-bar) = ka(c-bar) > 0.
* (s, t) antipodal gives om <= 1. The fibre of P over (y, z) = (a2, 1) contains the point (al a2, a2, 1) of qp and a,
  so (om, 0, 0) is in P - P. If om > 1, t - s = (1, 0, 0) is interior to the octahedron
  conv{+-(om, 0, 0), +-(r - s), +-(q - s)} = conv{+-(om,0,0), +-e2, +-e3}, a subset of P - P, so s and t are
  co-lightable (Lemma 2.6), a contradiction.
* (q, a) antipodal gives om >= 1 and al <= b1 <= 1 + al. In the frame (a-bar, d), T_F(q) = cone(a-bar, d) and
  T_F(a) = cone(-a-bar, d) are the quadrants ++ and -+, and the first coordinate is u = ka/om. (Q1) gives
  max u(A_a^+) - 1 <= min u(A_q^+). A lies in both A_a^+ and A_q^+, so width_u(A) <= 1. The ka-values of r-bar, s-bar,
  t-bar are -al, 0, 1 with -al in (0, 1), so width_u(A) = 1/om and om >= 1. Hence om = 1 and u = ka. Then
  0 = max u(A) - 1 <= u(beta_q) = lam (b1 - al) gives b1 >= al, and u(beta_a) - 1 <= min u(A) = 0 with
  u(beta_a) = 1 + lam (b1 - al - 1) gives b1 <= 1 + al.
* Lemma B.6(c) for b (via sig: b1 in [1 + al, 1] u [al - 1, -1]) together with al <= b1 <= 1 + al gives b1 = 1 + al.
* Then (b, r) is not antipodal. Apply Lemma B.2 to the facet G = P n {y = 1} (P is in {y <= 1}) in (x, z)
  coordinates: r = (0, 0), p = (al, 1), b = (1 + al, b3) (not collinear, since al b3 != 1 + al), and c = (1 + al, 1) if
  c2 = 1 (c2 = a2 + tau > a2, so a is never in G). Suppose f = (f1, f2) != 0 is maximal on G at b and minimal at r.
  If c is not in G: f(b) >= f(p) gives f1 >= (1 - b3) f2, and f(p) >= f(r) = 0 gives f2 >= -al f1; together,
  -al f1 <= f2 <= f1/(1 - b3), so f1 (1/(1 - b3) + al) >= 0, and since 1/(1 - b3) > 1 > -al this gives f1 >= 0; if
  f1 = 0, then 0 <= f2 <= 0 and f = 0. So f1 > 0, and then f2 >= -al f1 > 0. Below G lie s (at
  y = 0, projecting to (0, 0) = r-bar) and a (at y = a2 < 1). So min f(X_r) <= 0, while
  max f(X_b) >= f((a-bar - b-bar)/(1 - a2)) with a-bar - b-bar = (1 + al a2 - 1 - al, 1 - b3) = (-al(1 - a2), 1 - b3),
  whose components are >= 0 and > 0, so the value is > 0. The criterion of Lemma B.2 fails: b and r are co-lightable.
  If c is in G: f(b) >= f(c) gives f2 <= 0, and with f2 >= -al f1 and f1 >= (1 - b3) f2 one gets (writing f1 = -A,
  f2 = -B with A, B >= 0) A <= (1 - b3) B <= (1 - b3)(-al) A < A unless A = 0, hence f = 0: b and r are not antipodal
  even in G, hence not in P (Lemma A.2).
This contradicts the assumption that (b, r) is antipodal. All cases are contradictory. []

*Remarks.* (1) The results used from earlier sections are Theorem 3.2 (in Lemma B.4) together with Lemmas A.1-A.3,
and, through (Pr), Theorem B.1(2), whose proof uses Lemmas 2.10, A.19 and A.20. (2) Lemma B.4 uses every T-x pair (each
T u {x} must be antipodal); the case analysis then uses the pairs (q,a), (a,p), (p,c), (c,q), (s,t), (b,r), the
co-lightable S-pairs, and the unlit triple (in Case SP only).

This completes the proof of Theorem 6.1.
