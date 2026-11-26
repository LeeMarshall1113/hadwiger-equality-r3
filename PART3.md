# Part III. Shadow boundaries: certificates for seven directions

Lee Marshall

Draft v0.3, 25 November 2026. AI-assisted; checked by an independent AI referee pass with its own exact computations;
not yet read by a human expert. A working draft: it will be revised.

This part continues Part I ("The equality case of Hadwiger's covering problem in R^3 for bodies with seven antipodal
points") and Part II ("Polytopes with at least four vertices of a circumscribed parallelepiped"). Results of Parts I and
II are cited by their numbers there (Lemma 2.4, Theorem 4.5, Theorem 9.1, Lemma 11.4, ...) and are not re-proved.
Sections and statements of this part are numbered from 17 on. (Section 17 of Part II, "What remains open", contains no
numbered statements; every statement number 17.x and every section number from 17 on refers to this part.) Notation is
plain text as in Parts I and II.

---------------------------------------------------------------------------------------------------

## 17. Introduction

### 17.1 Results

By Part I, Theorem 4.7, and the bound I(K) <= 8 of Aiger, Har-Peled and Zuzic [AHZ26], the equality case of the
illumination conjecture in R^3 is equivalent to EQ7: every convex body K with nu(K) <= 6 has I(K) <= 7. The proof of
I(K) <= 8 in [AHZ26] takes a direction w for which the shadow boundary Gamma_w of K is a closed curve of S-length
L < 12 (S = (K - K)/2), lights the complement of Gamma_w with +-w, and cuts Gamma_w into six arcs of S-length < 2, each
lit by one direction. Seven directions would follow if Gamma_w could be covered by five lit arcs. This part studies
when that is possible.

* **Section 18.** A compact set A of boundary points is lit by one direction if and only if the normal cones at its
  points lie in a common open half-space, if and only if every four points of A are lit by one direction (Lemma 18.1).
  Consequences: I(K) <= 2 + tau(Gamma_w) for every w (Lemma 18.3), the projection lemma (Lemma 18.5) and the circular
  covering lemma (Lemma 18.6).
* **Section 19.** The planar mechanism (Theorems 19.4 and 19.5, two proofs) and S-lengths of shadow boundaries
  (Lemmas 19.6-19.9: the formula for polytopes, the contraction to the planar shadow, planar shadow boundaries, prisms).
* **Section 20.** A greedy calculus on Gamma_w (Lemmas 20.1-20.3, Corollary 20.4): one lit arc of S-length > L - 8
  suffices for five lit arcs. The straight-segment lemma EDGE2 (Lemma 20.5), the lemma SMALL-M (Lemma 20.6), the
  unique-normal case (Lemma 20.7), and the **Certificate Theorem 20.8**: a convex body that is not a parallelepiped has
  I(K) <= 7 if some segment-free w satisfies one of four explicit conditions.
* **Section 21.** The **cuboctahedron theorem (Theorem 21.3)**: if Q is a parallelepiped and the convex body K contains
  the twelve edge midpoints of Q and lies in Q, then I(K) <= 7 or K = Q. A conditional version for other contact points
  (Theorem 21.2), and an explicit family (Example 21.5) that satisfies none of the conditions of Theorem 20.8 at any
  direction for the parameters computed, but is covered by Theorem 21.3.
* **Section 22.** Theorem TRI7 (Theorem 22.1): a convex polytope K in a parallelepiped P that contains the three
  neighbours of a vertex of P has I(K) <= 7 or K = P. This result uses the methods of Part II, not shadow boundaries;
  it is placed in its own section for that reason.
* **Section 23.** The equality case for polytopes with at most nine vertices (Proposition 23.1), and the ten-vertex
  case up to one open pattern (Proposition 23.2, Theorem 23.3, Corollary 23.4).
* **Section 24.** Open problems: the sharp inequality SL-12, which implies the full equality case (Theorem 24.2); a
  stronger pointwise conjecture; a missing-corner formulation. Computational evidence is stated with counts.
* **Section 25.** Verification and use of AI.

### 17.2 What is used from [AHZ26]

The following statements of [AHZ26] are used as black boxes. Their numbers were checked against the arXiv HTML version
(v1) of [AHZ26]. In [AHZ26], S = (1/2)(K - K) (Definition 2.7), the S-length L_S of a curve is its length in the norm
||.||_S whose unit ball is S (Definition 2.8), the shadow boundary is Sigma(K, w) = bd K n pi_w^{-1}(bd pi_w(K)), where
pi_w is the projection along w onto w-perp (Definition 2.9), and a unit vector w is *segment-free* for K if bd K
contains no non-degenerate segment parallel to w (Definition 2.10).

* **(A1) [AHZ26, Lemma 3.4].** Let K be a convex body with 0 in int K and gamma : [a, b] -> R^3 a continuous curve with
  L_S(gamma) < 2, and lam0 = max(L_S(gamma)/2, 1/2). Then gamma([a, b]) is contained in lam0 K + v for some v; if
  gamma([a, b]) is contained in bd K, then v != 0 and -v illuminates gamma([a, b]).
* **(A2) [AHZ26, Lemma 4.1].** (i) pi_w(K) is a planar convex body, and every point of bd K \ Sigma(K, w) is lit by w
  or by -w. (ii) If w is segment-free, then for every z in the relative boundary of pi_w(K) the fibre
  K n pi_w^{-1}(z) is a single point, and it lies in Sigma(K, w). (iii) If 0 is in int K and w is segment-free, then
  pi_w restricted to Sigma(K, w) is a homeomorphism onto the relative boundary of pi_w(K); in particular Sigma(K, w)
  is a simple closed curve.
* **(A3) [AHZ26, Theorem 4.4].** For every convex body K in R^3 the set of segment-free directions has full measure in
  S^2.
* **(A4) [AHZ26, Section 6.1: Theorem 6.5 together with Theorems 5.2 and 5.3].** If K is not a parallelepiped, then
  after a linear map (putting S into John position) there is a segment-free direction w with
  0 < L_S(Sigma(K, w)) < 12. Since segment-freeness, shadow boundaries and S-lengths are invariant under invertible
  affine maps (the map carries S to the halved difference body of the image and lines parallel to w to lines parallel
  to the image of w), the same holds for K itself.

The main theorem of [AHZ26] (Theorem 1.1) is that every convex body in R^3 is covered by eight smaller homothets of
itself, i.e. I(K) <= 8. It is used only where stated (Theorem 24.2 and the remarks after Corollary 23.4). Lemma 3.4 and
Theorem 6.5 are not used in Sections 21-23.

Translations do not change lighting, S, shadow boundaries or S-lengths, so the hypothesis 0 in int K of (A1) and
(A2)(iii) is never a restriction; we do not repeat it.

### 17.3 Notation

K is a convex body in R^3. As in Part I: N_p = N_p(K) is the normal cone at p, h_K the support function,
F_K(n) the face of K maximising n; a direction d lights p if p + t d is in int K for some t > 0; a set A of boundary
points is *lit* if one direction lights every point of A (Part I, Definition 2.1). By Part I, Lemma 2.4, d lights p if
and only if d.n < 0 for every n in N_p \ {0}. N^1_p = N_p n S^2 is the set of unit outer normals at p, and for a set A of
boundary points N^1(A) is the union of the N^1_p over p in A. tau(A) is the least number of directions lighting every
point of A (as boundary points of K).

S = (K - K)/2, ||.||_S its gauge (a norm), and L_S the length of a curve in this norm. For x, y in K, x - y is in
K - K = 2S, so ||x - y||_S <= 2; by Part I, Lemma 2.6, for x != y, ||x - y||_S = 2 if and only if x and y are
antipodal. The S-length of a segment [x, y] is ||x - y||_S.

For a direction w != 0,

  Gamma_w = { p in bd K : N_p contains a non-zero vector orthogonal to w }.

By Lemma 18.2 below, Gamma_w = Sigma(K, w). When w is segment-free, Gamma_w is a simple closed curve by (A2)(iii); its
S-length is L = L(w) = L_S(Gamma_w), possibly infinite; every statement below that uses L assumes it finite, and (A4)
provides directions where it is. An *arc*
of Gamma_w is a connected subset; a *closed arc* is a compact arc. Arcs of S-length < 2 are lit by (A1).

---------------------------------------------------------------------------------------------------

## 18. One direction, and the shadow bound

### 18.1 The one-direction criterion

**Lemma 18.1 (one direction).** Let A be a non-empty compact subset of bd K. The following are equivalent:
(a) A is lit (some direction d lights every point of A);
(b) A + t d is contained in int K for some direction d and some t > 0;
(c) A is contained in int K + v for some v;
(d) A is contained in lam K + v for some lam in (0, 1) and some v;
(e) 0 is not in conv N^1(A), i.e. the normal cones N_p, p in A, lie in a common open half-space {n : n.d < 0};
(f) every subset of A with at most four points is lit.
Moreover, two distinct points of bd K form a lit set if and only if they are not antipodal, if and only if their
S-distance is less than 2.

*Proof.* (a) => (b): for p in A choose t_p > 0 with p + t_p d in int K; then p + t d is in int K for 0 < t <= t_p (the
half-open segment from a point of K to an interior point lies in int K). The sets O_t = {q in A : q + t d in int K} are
open in A, increase as t decreases, and cover A; by compactness A = O_t for one t.
(b) => (c): v = t d.
(c) => (d): fix c in int K. For x in int K the point c + (x - c)/lam is in int K for lam < 1 close to 1, so x is in
int(lam (K - c) + c). The open sets int(lam (K - c) + c) increase with lam (K - c is convex and contains 0) and cover
int K, so the compact set A - v lies in one of them: A is contained in lam K + (1 - lam) c + v.
(d) => (c): lam K + v = (lam (K - c) + c) + (v - (1 - lam) c), and lam (K - c) + c is contained in int K (each of its
points is on the open segment from the interior point c to a point of K).
(c) => (a): v != 0 because A is a non-empty subset of bd K. With d = -v, p + d is in int K for every p in A.
(a) <=> (e): by Part I, Lemma 2.4, d lights every point of A if and only if d.n < 0 for all n in N^1(A). N^1(A) is
compact (the normal-cone map has closed graph and A is compact), so conv N^1(A) is compact, and such a d exists if and
only if 0 is not in conv N^1(A) (separation).
(e) <=> (f): if 0 is in conv N^1(A), Caratheodory's theorem in R^3 writes 0 as a convex combination of at most four
vectors n_j in N^1_{p_j}, p_j in A; then {p_1, ..., p_4} is not lit, by (a) <=> (e) applied to it. Conversely subsets
of lit sets are lit.
The last sentence is Part I, Lemmas 2.5 and 2.6. []

So a compact piece of bd K is lit by one direction exactly when it lies in a strictly smaller homothet of K. For two
points the only obstruction is antipodality; three or four points can fail to be lit while every pair is lit (Section
24.2 records examples on shadow boundaries).

### 18.2 The shadow bound

**Lemma 18.2.** Gamma_w = Sigma(K, w) for every w != 0.

*Proof.* Write pi = pi_w. For g orthogonal to w, h_{pi K}(g) = h_K(g) and g.pi(p) = g.p. If p is in bd K and pi(p) is
on the relative boundary of pi K, a supporting line of pi K at pi(p) has a normal g != 0 in w-perp with
g.pi(p) = h_{pi K}(g), i.e. g.p = h_K(g): g is in N_p. Conversely, if g != 0 in N_p is orthogonal to w, then
g.pi(p) = h_{pi K}(g) and pi(p) is on the relative boundary of pi K. []

**Lemma 18.3 (shadow bound).** For every convex body K and every w != 0, every point of bd K \ Gamma_w is lit by w or
by -w. Hence I(K) <= 2 + tau(Gamma_w).

*Proof.* This is (A2)(i) by Lemma 18.2. Directly: for p off Gamma_w, the set N_p \ {0} is connected (N_p is a closed
convex cone containing no line, since K has interior) and n.w != 0 on it, so n.w has one sign on it; if n.w > 0, then
-w lights p, and if n.w < 0, then w lights p (Part I, Lemma 2.4). []

**Lemma 18.4 (polytopes).** Let P be a polytope and w a direction with n_F.w != 0 for every facet normal n_F. Then w is
segment-free, Gamma_w is the union of the edges of P whose two facet normals have opposite signs against w, and
Gamma_w is a closed polygon whose vertices are vertices of P. Conversely a direction parallel to a facet is not
segment-free.

*Proof.* A segment in bd P lies in a facet (the minimal face containing its midpoint contains it), so a segment parallel
to w forces n_F.w = 0 for that facet, and conversely a facet parallel to w contains such a segment. A point in the
relative interior of a facet F has N_p = R_+ n_F, which misses w-perp \ {0}. A point in the relative interior of an edge
has N_p = cone(n_F, n_G), which meets w-perp \ {0} if and only if n_F.w and n_G.w have opposite signs. A vertex lies on
Gamma_w if and only if the facet normals at it take both signs on w, which happens if and only if one of the edges at it
is of the kind just described (the facets around a vertex are cyclically ordered, consecutive ones sharing an edge).
So Gamma_w is a finite union of edges; it is a simple closed curve by (A2)(iii), hence a closed polygon. []

For polytopes (A2) is elementary: the fibre of P over a boundary point of pi_w P is a face of P parallel to w or a
point, so it is a point when no facet is parallel to w.

### 18.3 Projection and circular covering

**Lemma 18.5 (projection).** Let pi = pi_w.
(i) pi maps Gamma_w onto the relative boundary of pi K, and for p in Gamma_w the planar normal cone of pi K at pi(p) is
N_p n w-perp.
(ii) If A in Gamma_w is lit by d, then pi(d) != 0 and pi(A) is lit by pi(d) in pi K.
(iii) If pi(p), pi(q) (p, q in Gamma_w) are antipodal in pi K, then p and q are antipodal in K.
Hence tau(Gamma_w) >= I(pi K) >= 3, tau(Gamma_w) >= 4 if pi K is a parallelogram, and tau(Gamma_w) >= nu(pi K).

*Proof.* For g in w-perp, h_{pi K}(g) = h_K(g) and g.pi(p) = g.p; this gives the formula in (i). pi(Gamma_w) lies on
the relative boundary by Lemma 18.2. If z is on the relative boundary of pi K with normal g, every p in the non-empty
fibre K n pi^{-1}(z) satisfies g.p = g.z = h_K(g), so g is in N_p and p is in Gamma_w: pi(Gamma_w) is the whole
relative boundary. (ii) If d were parallel to w, then d.n = 0 for every n in N_p n w-perp \ {0}, which is non-empty for
p in Gamma_w, so d would not light p. If p + t d is in int K, then pi(p) + t pi(d) is in pi(int K), an open subset of
the plane w-perp contained in pi K, hence in the relative interior of pi K. (iii) A planar witness g in w-perp
(g.pi(p) = h_{pi K}(g), -g.pi(q) = h_{pi K}(-g)) is a witness in K by the same identities, and p != q.
For the bounds: by (i) and (ii), a cover of Gamma_w by tau lit sets is mapped onto a cover of the relative boundary of
pi K by tau lit sets, so I(pi K) <= tau(Gamma_w). Every planar convex body B has I(B) >= 3: if two directions d_1, d_2
lit B, some g != 0 has g.d_1 >= 0 and g.d_2 >= 0, and a point of F_B(g) is lit by neither (Remark 2.9 of Part I and
the planar Lemma 2.4). A parallelogram has four pairwise antipodal vertices. Finally pairwise antipodal points of pi K
lie on the relative boundary, lift by (i) to points of Gamma_w that are pairwise antipodal by (iii), and no lit set
contains two of them. []

So the bound of Lemma 18.3 is never better than 2 + 3 = 5.

**Lemma 18.6 (circular covering).** Let p_1, ..., p_m be points in cyclic order on a closed curve, and call a set of
cyclically consecutive points a *run*. Call a run *good* if it is a lit set (sub-runs of good runs are good; single
points are good, since normal cones contain no line). Let alpha be the least number of good runs covering all the p_i,
and beta the largest number of the p_i no two of which lie in a common good run. Then beta <= alpha <= beta + 1, and
beta is at least the largest number of pairwise antipodal points among the p_i.

*Proof.* beta <= alpha: each run of a cover contains at most one of the beta points. For alpha <= beta + 1, start at any
point s_1 and run the greedy procedure: A_j is the longest good run starting at s_j (cut short if it would reach s_1
again), and s_{j+1} is the point after A_j; stop after k runs, when the points are covered. So alpha <= k. Let
2 <= i < j <= k. The run from s_i forward to s_j contains A_i and the point s_{i+1} after it, so it is not good. The
run from s_j forward to s_i contains A_j and s_{j+1} if j < k; if j = k it passes s_1 and contains A_1 and s_2. In
both cases it is not good. Any run containing s_i and s_j contains one of these two runs, so no good run contains both:
s_2, ..., s_k are k - 1 points as in the definition of beta, and beta >= k - 1 >= alpha - 1. Pairwise antipodal points
lie in no common lit set (Part I, Lemma 2.5). []

---------------------------------------------------------------------------------------------------

## 19. The planar mechanism and S-lengths

### 19.1 The plane

In this subsection B is a planar convex body, S_B = (B - B)/2, and the *self-perimeter* of B is
p(B) = L_{S_B}(bd B). We use Golab's theorem [Gol32]: 6 <= p(B) <= 8, with p(B) = 8 if and only if B is a
parallelogram. (The equality case p(B) = 6 occurs exactly when S_B is an affinely regular hexagon; it is used only in a
remark after Lemma 19.9.) For x in bd B, N^1(x) is a closed arc of the unit circle of length < pi; as x runs once
around bd B, these arcs advance monotonically and cover the circle once. For an arc alpha of bd B, N(alpha), the union
of the N^1(x) over x in alpha, is therefore an arc of the circle, closed if alpha is closed.

**Lemma 19.1 (planar lit arcs).** A closed arc alpha of bd B is lit if and only if N(alpha) has length < pi.

*Proof.* The plane version of Lemma 18.1, (a) <=> (e) (with Part I, Remark 2.9), says that alpha is lit if and only if
the closed arc N(alpha) lies in an open half-circle, i.e. has length < pi. []

**Lemma 19.2 (planar version of (A1)).** If L_{S_B}(alpha) < 2, then alpha is lit.

*Proof.* If N(alpha) has length >= pi, it contains some n and -n. Take x, y in alpha with n in N^1(x) and -n in N^1(y).
Then n.(x - y) = h_B(n) + h_B(-n) = h_{B-B}(n), so x - y is in bd(B - B) = bd(2 S_B) and ||x - y||_{S_B} = 2. The
S_B-length of an arc is at least the S_B-distance of any two of its points, so L_{S_B}(alpha) >= 2. []

**Lemma 19.3 (halves).** For a unit vector u let U_u = {x in bd B : N^1(x) is contained in {n : n.u > 0}}, and let v be
a unit vector orthogonal to u. Then U_u is an open arc, every compact subset of U_u is lit by -u, and bd B is the
disjoint union of U_u, U_{-u}, F_B(v) and F_B(-v) (each of the last two a point or a segment).

*Proof.* By monotonicity U_u is an arc; it is open because the normal map is upper semicontinuous and the half-circle
{n.u > 0} is open. A compact subset of U_u has its normals in {n.u > 0}, so -u lights it (Part I, Lemma 2.4). If x is
in neither U_u nor U_{-u}, the connected arc N^1(x) contains a vector n with n.u <= 0 and a vector n' with n'.u >= 0,
hence a vector orthogonal to u: x is in F_B(v) or F_B(-v). Disjointness is clear. []

**Theorem 19.4 (planar, length form).** If p(B) < 8, then bd B is covered by three lit closed arcs; hence I(B) <= 3
unless B is a parallelogram.

*Proof.* B has at most countably many boundary segments, so for all but countably many u the faces F_B(+-v) are points,
and L(U_u) + L(U_{-u}) = p(B) (lengths in S_B). Choose such a u with L(U_u) = l >= p(B)/2, and put
eps = (8 - p(B))/2 > 0. A closed sub-arc A of U_u with L(A) > l - eps is lit (Lemma 19.3). The complementary closed arc
has length p(B) - L(A) < p(B) - l + eps <= p(B)/2 + eps = 4; cut it at its midpoint into two closed arcs of length < 2,
lit by Lemma 19.2. If B is not a parallelogram, p(B) < 8 by Golab's theorem. []

**Theorem 19.5 (planar, normal form; no lengths).** bd B is covered by three lit closed arcs if and only if B is not a
parallelogram.

*Proof.* A parallelogram has I(B) = 4 (four pairwise antipodal vertices), so it has no such cover. Let B not be a
parallelogram. Call x in bd B a *corner* if N^1(x) is an arc of positive length; there are countably many corners, with
disjoint open normal arcs. Let Phi be the set of normals n such that N^1(x) = {n} for some x in bd B.
*Step 1: cl(Phi) = E := S^1 minus the union of the open corner arcs.* Phi is contained in the closed set E. Let n be in
E \ Phi. Then n is an endpoint of the arc N^1(x) of a corner x and F_B(n) = {x} (a boundary segment with normal n would
have non-corner points with normal n). Points x' of bd B approaching x from the side of n have normals converging to n,
and among them there are non-corners (an arc of positive length is uncountable), so n is in cl(Phi).
*Step 2: 0 is in int conv(E).* Otherwise some d != 0 has n.d >= 0 on E, so the open half-circle {n.d < 0} lies in the
union of the disjoint open corner arcs; being connected, it lies in one of them, which has length < pi. Impossible.
*Step 3: a planar Steinitz-type fact.* Let X be a subset of S^1 with 0 in int conv X such that no three points of X have
0 in the interior of their triangle. By Caratheodory 0 is in the triangle of three points of X, hence on a side: x and
-x are in X. Since 0 is in int conv X, X has points u, v strictly on the two sides of the line R x, at angles alpha in
(0, pi) and beta in (pi, 2 pi) measured from x. The triangle x u v contains 0 in its interior if beta - alpha < pi, and
the triangle (-x) u v if beta - alpha > pi; so beta = alpha + pi for every such pair, which forces exactly one point on
each side, v = -u. Hence X = {+-x, +-u}.
*Step 4.* If E = {+-a, +-b}, every boundary point outside F_B(+-a), F_B(+-b) is a corner, so bd B minus these four faces
is countable; being relatively open in the curve bd B, it is empty. So bd B is the union of four faces with normals
+-a, +-b; a convex polygon whose edge normals lie in {+-a, +-b} and positively span the plane has exactly these four
edge normals and is a parallelogram. So E is not of this form, and by Step 3 some three points of E have 0 in the
interior of their triangle. This is an open condition, so by Step 1 we may take them in Phi: n_1, n_2, n_3 with all
three cyclic gaps < pi. Choose x_i with N^1(x_i) = {n_i}. The three closed arcs of bd B between consecutive x_i have as
normal images the closed arcs between consecutive n_i, of length < pi; they are lit by Lemma 19.1 and cover bd B. []

Theorem 19.4 needs exactly two facts: arcs of length < 2 are lit, and one lit arc has length >= p/2. The equality
object is the parallelogram, where p = 8 and the longest lit arc has length 4 = p/2. Section 20 transfers this to
shadow boundaries in R^3, where the corresponding equality object is the cube (L = 12, longest lit arc 4 = L/3).

### 19.2 S-lengths

**Lemma 19.6 (S-length of a vector; polytopes).** For v != 0 let c(v) be the length of a longest chord of K parallel
to v. Then ||v||_S = 2|v|/c(v). If K is a polytope, ||v||_S = 2 max_g |g.v|/w_K(g), where w_K(g) = h_K(g) + h_K(-g) and
g runs over the facet normals of K together with the cross products of pairs of non-parallel edge directions of K; for
a segment-free w, L_S(Gamma_w) is the sum of the S-lengths ||e||_S of the edges e of the polygon Gamma_w (Lemma 18.4).

*Proof.* t v/|v| is in K - K if and only if K has a chord of length t parallel to v, so the ray R_+ v leaves K - K at
c(v) v/|v|; hence ||v||_{K-K} = |v|/c(v) and ||v||_S = 2 ||v||_{K-K}. For a polytope, K - K is a polytope with support
function w_K, and its gauge is the maximum of g.v/w_K(g) over its facet normals g; the facets of the Minkowski sum
K + (-K) are sums of faces of K and -K with a common outer normal and dimensions adding to at least 2, so their normals
are facet normals of K or of -K or normals of planes spanned by two non-parallel edge directions. Further candidates g
only add valid inequalities, since g.v/w_K(g) <= ||v||_{K-K} for every g != 0. The length of a polygon in a norm is the
sum of the norms of its edge vectors. []

**Lemma 19.7 (contraction).** For every w, pi = pi_w satisfies pi(S) = (pi K - pi K)/2 =: S', hence ||pi v||_{S'} <=
||v||_S and L_{S'}(pi gamma) <= L_S(gamma) for every curve gamma. For segment-free w,
  L_S(Gamma_w) >= p(pi_w K) >= 6.

*Proof.* pi is linear, so pi(K - K) = pi K - pi K. If v is in t S, then pi v is in t S'. By (A2)(iii) pi maps Gamma_w
homeomorphically onto the relative boundary of pi K, whose S'-length is p(pi K); Golab's theorem gives >= 6. []

**Lemma 19.8 (planar shadow boundaries).** Let w be segment-free and suppose Gamma_w lies in a plane H. Then
C = K n H satisfies L_S(Gamma_w) = p(C) <= 8. Consequently I(K) <= 7, and I(K) <= 6 unless C is a parallelogram.

*Proof.* pi(Gamma_w) is the relative boundary of the planar body pi K (Lemma 18.5(i)), not contained in a line, so H is
not parallel to w and pi restricted to H is an affine bijection onto w-perp. pi(C) is contained in pi K and contains
pi(Gamma_w), hence its convex hull: pi(C) = pi K, and Gamma_w = (pi|_H)^{-1}(relative boundary of pi K) = relative
boundary of C. For v parallel to H, c_K(v) >= c_C(v) (C is contained in K), so ||v||_S <= ||v||_{(C-C)/2} by Lemma
19.6 and its planar analogue; hence L_S(Gamma_w) <= p(C) <= 8. By Lemma 19.7 and the affine invariance of p,
L_S(Gamma_w) >= p(pi K) = p(C). If L < 8, cut Gamma_w into four arcs of S-length L/4 < 2: they are lit by (A1), and
with +-w (Lemma 18.3) I(K) <= 6. If L = 8, five arcs of length 8/5 give I(K) <= 7. L = p(C) = 8 only if C is a
parallelogram (Golab). []

**Lemma 19.9 (prisms).** Let B be a convex polygon and K = B x [0, 1]. For every segment-free w,
  L_S(Gamma_w) = 4 + p(B) >= 10.

*Proof.* K - K = (B - B) x [-1, 1], so S = S_B x [-1/2, 1/2], ||(u, 0)||_S = ||u||_{S_B} and ||(0, 0, t)||_S = 2|t|. By
Lemma 18.4, w is segment-free if and only if it is parallel to no facet: w_z != 0 and nu.w_h != 0 for the outer normal
nu of every edge of B (w_h the horizontal part of w). For an edge of B with normal nu, the top copy is in Gamma_w if and
only if nu.w_h and w_z have opposite signs, and the bottom copy if and only if nu.w_h and -w_z have opposite signs:
exactly one of the two. A vertical edge over a vertex of B is in Gamma_w if and only if the normals of the two edges of
B at that vertex have opposite signs against w_h: exactly two vertical edges (the vertices of B where w_h-perp
supports B). So Gamma_w consists of one copy of each edge of B and two vertical edges of S-length 2:
L = p(B) + 4 >= 10 by Golab. []

*Remark.* By the classical equality case of the lower bound in Golab's theorem, L_S(Gamma_w) = 10 for prisms exactly
when S_B is an affinely regular hexagon (for instance for triangles). So the bound L < 10 of Theorem 20.8(a) below is
never available for prisms, although they have I(K) = 2 I(B) <= 6 (Part I, Theorem B.1).

---------------------------------------------------------------------------------------------------

## 20. Lit arcs on a shadow boundary, and the Certificate Theorem

Throughout this section w is segment-free, Gamma = Gamma_w, and L = L_S(Gamma) is finite. Parametrise Gamma by
S-arclength and lift to R with period L; since ||.||_S is a norm, S-arclength is strictly increasing along Gamma, so
this is a homeomorphism from R/LZ onto Gamma. For s <= t < s + L, [s, t] denotes the closed arc from s to t. Gamma
contains an antipodal pair (a planar antipodal pair of pi_w K lifts, Lemma 18.5(iii)), so Gamma is not lit and
L >= 4 (each of the two arcs between an antipodal pair has S-length >= 2).

For s in R let

  T(s) = sup { t >= s : the closed arc [s, t] is lit },   Lambda = Lambda(w) = sup_s (T(s) - s).

Lambda is the supremum of the S-lengths of lit closed arcs of Gamma (the *longest lit arc*).

### 20.1 The greedy calculus

**Lemma 20.1.** (i) T(s) >= s + 2. (ii) T is non-decreasing. (iii) T is left-continuous. (iv) [s, t] is lit for every
t < T(s). (v) [s, t] is not lit for t < s + L close to s + L; hence T(s) < s + L.

*Proof.* (i) Arcs of S-length < 2 are lit by (A1). (ii), (iv): sub-arcs of lit arcs are lit. (iii) Let t < T(s), and
choose t' in (t, T(s)) with [s, t'] lit. By Lemma 18.1(c) the compact set [s, t'] lies in the open set int K + v for
some v, at positive distance from its complement; by continuity of the parametrisation, [s - delta, t'] lies in
int K + v for small delta > 0, and it is in bd K, so it is lit (Lemma 18.1, (c) => (a)). Hence T(s - delta) >= t' > t,
and with (ii), T(s') -> T(s) as s' increases to s. (v) An antipodal pair of Gamma consists of two distinct points; both
lie in [s, t] once t is close enough to s + L, and an antipodal pair is not lit; so T(s) is at most such a t. []

So T(s) - s < L for every s, although the supremum Lambda may equal L (for instance when every closed sub-arc of
Gamma minus one point is lit); no closed arc of S-length L is lit.

**Lemma 20.2 (cover criterion).** If sup_s (T^k(s) - s) > L for some k >= 1, then Gamma is covered by k lit closed
arcs.

*Proof.* A composite of non-decreasing left-continuous maps is non-decreasing and left-continuous (if x increases to
x0, f(x) increases to f(x0), and g(f(x)) -> g(f(x0)) either because f is eventually constant or by left-continuity of
g). Fix s_0 with T^k(s_0) > s_0 + L. Given s_j (0 <= j < k) with T^{k-j}(s_j) > s_0 + L, choose s_{j+1} < T(s_j) so
close to T(s_j) that T^{k-j-1}(s_{j+1}) > s_0 + L (left-continuity of T^{k-j-1} at T(s_j); T^0 is the identity) and
s_{j+1} > s_j (possible since T(s_j) >= s_j + 2). Then [s_j, s_{j+1}] is lit by Lemma 20.1(iv), and s_k > s_0 + L, so
the k arcs [s_j, s_{j+1}] cover a full period. []

(Conversely a cover by k lit closed arcs gives sup >= L. Equality without a cover occurs: for the cube and k = 5 the
supremum equals 12 = L and is not attained.)

**Lemma 20.3 (polygonal shadow boundaries).** Suppose Gamma is a closed polygon with vertices p_0, ..., p_{m-1} in
cyclic order (for instance, K a polytope, Lemma 18.4). Then a closed arc of Gamma is lit if and only if the set of
vertices it contains is lit (an arc containing no vertex is lit). Let P_i be the S-arclength position of p_i (lifted,
P_{i+m} = P_i + L), r_i the largest r such that {p_i, ..., p_{i+r-1}} is lit, and F(i) = i + r_i. Then for s in
(P_{i-1}, P_i], T(s) = P_{F(i)}; hence sup_s (T^k(s) - s) = max_i (P_{F^k(i)} - P_{i-1}) and
Lambda = max_i (P_{i+r_i} - P_{i-1}).

*Proof.* A point x in the relative interior of an edge [p_i, p_{i+1}] of Gamma has N_x contained in N_{p_i} and in
N_{p_{i+1}}: a supporting plane at an interior point of a segment of K contains the segment. A closed arc with no vertex
lies in one edge, and all its points have the normal cone of that edge's relative interior, a pointed cone, so it is lit.
A closed arc J containing a vertex is a union of vertices, full edges between consecutive vertices of J, and at its two
ends partial edges that end at a vertex of J; so N^1(J) is the union of the N^1(p) over the vertices p in J, and
Lemma 18.1(e) gives the first claim. An arc [s, t] with s in (P_{i-1}, P_i] contains the vertices p_i, p_{i+1}, ...
with position <= t; it is lit exactly while its vertex set is contained in {p_i, ..., p_{i + r_i - 1}}, i.e. for
t < P_{i + r_i}. The formulas follow, the suprema being approached as s decreases to P_{i-1}. []

**Corollary 20.4 (one long arc suffices).** If Lambda > L - 2(k - 1), then Gamma is covered by k lit closed arcs. In
particular five lit arcs cover Gamma if L < 10, or if Lambda > L - 8.

*Proof.* Choose s with T(s) - s > L - 2k + 2. By Lemma 20.1(i), (ii), T^{j+1}(s) >= T^j(s) + 2, so
T^k(s) >= T(s) + 2(k - 1) > s + L; apply Lemma 20.2. If L < 10, then Lambda >= 2 > L - 8 by Lemma 20.1(i). []

### 20.2 Three lower bounds for the longest lit arc

**Lemma 20.5 (EDGE2).** If Gamma contains a segment sigma = [p, q] as a sub-arc, then Lambda >= ||q - p||_S + 2.

*Proof.* ||q - p||_S <= 2, and L >= 6 by Lemma 19.7, so L > ||q - p||_S + 2. Hence the
point X of Gamma at S-arclength 2 beyond q (moving away from p) is defined, and the open arc A = (p, X), of S-length
||q - p||_S + 2, does not wrap around Gamma. Let J be a closed sub-arc of A. If J misses (p, q], then J lies in (q, X),
of S-length < 2, and is lit by (A1). Otherwise J = [y, z] with y in (p, q]. A point x of the open segment (p, q) has
N_x contained in N_q (a supporting plane at x contains the segment, hence q). So N^1(J) is contained in N^1([q, z])
if z lies beyond q, and in N^1_q if z is in sigma. The arc [q, z] has S-length < 2 and is lit by (A1), so 0 is not in
conv N^1([q, z]) (Lemma 18.1(e)); hence 0 is not in conv N^1(J), and J is lit. So every closed sub-arc of A is lit,
and Lambda >= L_S(A) = ||q - p||_S + 2. []

(In Theorem 20.8(b) below only L >= 10 matters, and there the arc A obviously does not wrap; Golab's theorem enters
Lemma 20.5 only through Lemma 19.7 in the general statement.)

**Lemma 20.6 (SMALL-M).** Let Gamma be a closed polygon with m vertices, none of whose edges has S-length 2. Then
Lambda >= max_i (e_{i-1} + e_i + e_{i+1}) >= 3L/m, where e_i = ||p_{i+1} - p_i||_S. Hence every polygonal Gamma with
m <= 9 vertices and L < 12 has Lambda > L - 8.

*Proof.* Since e_i < 2, p_i and p_{i+1} are not antipodal, so {p_i, p_{i+1}} is lit (Lemma 18.1). Every closed sub-arc of
the open arc (p_{i-1}, p_{i+2}) contains only vertices among p_i, p_{i+1}, so it is lit (Lemma 20.3), and the open arc
has S-length e_{i-1} + e_i + e_{i+1}. Summing over i gives 3L, so the maximum is at least 3L/m. For the last claim: if
some edge has S-length 2, Lemma 20.5 gives Lambda >= 4 > L - 8. Otherwise, for m <= 3 the bound gives Lambda >= L, and
for 4 <= m <= 9, 3L/m > L - 8 if and only if L (m - 3) < 8m, which holds since L (m - 3) < 12 (m - 3) <= 8m when
m <= 9. []

**Lemma 20.7 (unique normals).** Suppose every point of Gamma_w has a unique outer unit normal. Then Lambda >= L/2;
in fact Gamma_w is covered by four lit closed arcs.

*Proof.* For a direction c let G(c) be the set of points of bd K lit by c. G(c) is open in bd K (if p + t c is in
int K, so is p' + t c for p' near p), G(c) and G(-c) are disjoint (Part I, Lemma 2.4), and bd K \ Gamma_c is contained
in G(c) u G(-c) (Lemma 18.3). Every subset of G(c) is lit (by c).
Let u be a unit vector orthogonal to w such that F_{pi K}(v) and F_{pi K}(-v) are single points, where v is a unit
vector orthogonal to u and w (all but countably many u qualify, as pi K has countably many boundary segments). By
(A2)(ii) and Lemma 18.5(i), F_K(v) and F_K(-v) are then single points x, y. A point p of Gamma_w has its unique normal
ray in w-perp; p is in Gamma_u if and only if that ray is also in u-perp, i.e. the normal is +-v, i.e. p is x or y. So
Gamma_w \ {x, y} is the union of two open arcs J_1, J_2 with L(J_1) + L(J_2) = L, each contained in Gamma_w \ Gamma_u,
hence (being connected) in G(u) or in G(-u). Every subset of J_1 or J_2 is lit, so Lambda >= L/2. For the cover, take
closed arcs around x and around y of S-length < 2 (lit by (A1)) and the two closed arcs of J_1, J_2 between them. []

### 20.3 The Certificate Theorem

**Theorem 20.8 (Certificate Theorem).** Let K be a convex body in R^3 that is not a parallelepiped. Then I(K) <= 7 if
some segment-free direction w, with L = L_S(Gamma_w), satisfies one of:
(a) L < 10;
(b) L < 12, and Gamma_w contains a segment of S-length > L - 10;
(c) L < 12, and Gamma_w is a closed polygon with at most 9 vertices;
(d) L < 12, and every point of Gamma_w has a unique outer normal.

*Proof.* In each case we show that Gamma_w is covered by five lit closed arcs; with +-w (Lemma 18.3) that is seven
directions. (a) Cut Gamma_w into five arcs of S-length L/5 < 2 (S-length is continuous along the curve); each is lit by
(A1). In (b)-(d) we may assume 10 <= L < 12, by (a). (b) If the segment has S-length l > L - 10, Lemma 20.5 gives
Lambda >= 2 + l > L - 8.
(c) Lemma 20.6. (d) Lemma 20.7 gives four arcs directly (also Lambda >= L/2 > L - 8). In (b) and (c), Corollary 20.4 with
k = 5 gives five lit arcs. []

*Dependencies.* (A1), (A2), Lemma 18.1 and Part I, Lemmas 2.4-2.6; (A3) and (A4) are not used in the proof. By (A4)
every convex body that is not a parallelepiped has a segment-free w with L < 12, so Theorem 20.8 reduces the equality
case to finding, among the directions with L < 12, one where (a)-(d) or the weaker condition Lambda > L - 8 holds
(Section 24). For (c) the body need not be a polytope; only Gamma_w must be polygonal.

*Remark 20.9 (what a counterexample to the equality case must look like).* If K is not a parallelepiped and I(K) = 8,
then at every segment-free w with L < 12: L >= 10; no segment of Gamma_w has S-length > L - 10; some point of Gamma_w
has more than one normal; if Gamma_w is a polygon, it has at least ten vertices; and Lambda <= L - 8.

---------------------------------------------------------------------------------------------------

## 21. The cuboctahedron theorem

In this section Q = [-1, 1]^3 (any parallelepiped, after an affine map). For a sign vector s in {+-1}^3, O_s = {n :
s_a n_a >= 0, a = 1, 2, 3} is the closed octant and v_s = s the vertex of Q with sign vector s. For an open octant
(sign vector) sigma, the *Petrie hexagon* of sigma consists of the six vertices of Q other than v_sigma and v_{-sigma}
and the six edges of Q joining them (the edges not incident to v_sigma or v_{-sigma}); the other six edges are
*non-Petrie* for sigma. For a vertex v of Q and an axis k, sigma(v, k) is the sign vector of v with its k-th entry
changed; it is the unique octant whose Petrie hexagon passes through v without using the edge ell(v, k) of Q at v
parallel to e_k (the other two edges at v are Petrie edges for sigma(v, k)).

### 21.1 Contact frames

A *contact frame* of K in Q is a choice of points c_e in K, one on each edge e of Q, such that the four points on the
edges parallel to e_a have the same a-th coordinate t_a, with t_a in (-1, 1), for a = 1, 2, 3. The twelve edge midpoints
form the contact frame with t = 0. Below, {a, b, c} always denotes {1, 2, 3} in some order. A point c_e on an edge
parallel to e_a has c_a = t_a and (c_b, c_c) = (s_b, s_c) with s_b, s_c in {+-1}. For a real u put

  |u|_{t,a} = max((1 - t_a) u, -(1 + t_a) u),

which is >= 0, with equality if and only if u = 0 (as 1 +- t_a > 0). The *relative open orthant* of a sign vector s is
{x : s_a (x_a - t_a) > 0, a = 1, 2, 3}.

**Lemma 21.1 (normal cones in a contact frame).** Let K be a convex body in Q with a contact frame (c_e), t = (t_1,
t_2, t_3).
(a) If p in bd K lies in the relative open orthant of s, then N_p is contained in O_s.
(b) If p in bd K has p_a = t_a for some a, then p is one of the c_e, or N_p = R_+ s_b e_b for some b != a and
s_b = p_b in {+-1}.
(c) For a frame point c on an edge parallel to e_a, with (c_b, c_c) = (s_b, s_c):
  N_c is contained in M(c) := {n : (1 - s_b t_b) s_b n_b >= |n_a|_{t,a} and (1 - s_c t_c) s_c n_c >= |n_a|_{t,a}},
and N_c contains N_c(Q) = cone(s_b e_b, s_c e_c). In particular every n in M(c) has s_b n_b >= 0 and s_c n_c >= 0, and if
s_b n_b = 0 or s_c n_c = 0 then n_a = 0.
(d) e_a is in N_p if and only if p_a = 1, and -e_a is in N_p if and only if p_a = -1.

*Proof.* (a) Let n be in N_p with s_1 n_1 < 0; by the symmetry x_1 -> -x_1 (which maps t_1 to -t_1) say s_1 = +1, so
p_1 > t_1 and n_1 < 0. The frame point m = (t_1, sign n_2, sign n_3) (either sign where n_b = 0) is in K, so
n.p >= n.m = n_1 t_1 + |n_2| + |n_3| >= n_1 t_1 + n_2 p_2 + n_3 p_3 (as |p_b| <= 1), i.e. n_1 (p_1 - t_1) >= 0, a
contradiction. The same for the other coordinates.
(b) Say a = 1. K n {x_1 = t_1} contains the four frame points (t_1, +-1, +-1), hence the square Q n {x_1 = t_1}, and K
contains frame points on both sides of this plane (for instance (+-1, t_2, 1)), so the relative interior of the square
lies in int K. Hence p is on the boundary of the square; say p_2 = 1 (the other cases are symmetric), p = (t_1, 1, z).
If |z| = 1, p is a frame point. Otherwise compare with the frame points (t_1, 1, +-1): n_3 z >= |n_3|, so n_3 = 0; and
with (+-1, 1, t_3): n_1 t_1 + n_2 >= |n_1| + n_2, so n_1 t_1 >= |n_1| and n_1 = 0. Comparing with (t_1, -1, 1) gives
n_2 >= 0. So N_p = R_+ e_2.
(c) Compare c with the frame points on the two edges parallel to e_c in the facet x_b = s_b; they are the points with
b-coordinate s_b, c-coordinate t_c and a-coordinate +-1. n.c >= n.(those points) reads
n_a t_a + s_c n_c >= +-n_a + n_c t_c, i.e. n_c (s_c - t_c) >= max(n_a (1 - t_a), -n_a (1 + t_a)) = |n_a|_{t,a}, and
n_c (s_c - t_c) = (1 - s_c t_c) s_c n_c. Exchanging b and c gives the other inequality. N_c(Q) is contained in N_c
because c is in K and K is in Q (for n in N_c(Q), n.c = h_Q(n) >= h_K(n)). The sign statements follow from
1 - s t > 0 and |.|_{t,a} >= 0 with equality only at 0.
(d) K is in Q and meets the facets x_a = +-1 (at frame points), so h_K(+-e_a) = 1. []

**Theorem 21.2 (contact frames, conditional).** Let K be a convex body in Q = [-1, 1]^3 with a contact frame (c_e). Let
v be a vertex of Q not in K, k an axis, ell = ell(v, k), and A_k(v) the endpoint nearest to v of the segment K n ell
(which contains the frame point on ell and not v). Suppose that there is a segment-free direction w in the open octant
sigma(v, k) such that none of the six frame points on the non-Petrie edges of sigma(v, k), and not A_k(v), lies on
Gamma_w. Then Gamma_w is covered by five lit closed arcs, and I(K) <= 7.

*Proof.* The symmetries of Q map contact frames to contact frames (with t transformed by the same signed permutation)
and act transitively on pairs (vertex, axis). So we may take v = v_0 = (1, 1, -1) and k = 3; then sigma(v, k) =
(+, +, +), all w_a > 0, and ell = {x_1 = x_2 = 1}. Label the Petrie hexagon and its frame points:

  v_0 = (1,1,-1), v_1 = (-1,1,-1), v_2 = (-1,1,1), v_3 = (-1,-1,1), v_4 = (1,-1,1), v_5 = (1,-1,-1);
  c_0 = (t_1,1,-1), c_1 = (-1,1,t_3), c_2 = (-1,t_2,1), c_3 = (t_1,-1,1), c_4 = (1,-1,t_3), c_5 = (1,t_2,-1),

so c_i is the frame point on the edge [v_i, v_{i+1}] (indices mod 6). Let sigma_i be the sign vector of v_i and
O_i = O_{sigma_i}. The six other frame points (on the edges at +-(1,1,1)) are the non-Petrie ones; by hypothesis they
are not on Gamma = Gamma_w. Write F(e_a) = K n {x_a = 1}, the set of points of K with e_a in their normal cone
(Lemma 21.1(d)).
*Step 1 (the shape of Gamma).* By (A2)(iii) Gamma is a simple closed curve.
* Points of bd K in the relative open orthants of +-(1,1,1) are not on Gamma: their normal cones lie in +-O_{(1,1,1)}
  (Lemma 21.1(a)), where n.w has a strict sign for n != 0.
* The Petrie frame points c_0, ..., c_5 are on Gamma: N_{c_0} contains cone(e_2, -e_3) (Lemma 21.1(c)), which contains
  (0, w_3, -w_2), orthogonal to w. In general c_i has two coordinates s_b, s_c in {+-1}, of opposite signs, and
  N_{c_i} contains w_c s_b e_b + w_b s_c e_c, which is non-zero and orthogonal to w.
* A point of Gamma on a plane x_a = t_a is one of the c_i: by Lemma 21.1(b) it is a frame point (not a non-Petrie one,
  by hypothesis) or has normal cone R_+ (+-e_b), and +-e_b.w = +-w_b != 0.
So Gamma minus {c_0, ..., c_5} is the union of six open arcs; each avoids the planes x_a = t_a, so it lies in one
relative open orthant, which is not that of +-(1,1,1), hence is that of some sigma_i. The closed relative orthant of
sigma_i contains exactly two of the c_j, namely c_{i-1} and c_i (a frame point lies in it if and only if its two
coordinates +-1 agree with sigma_i, i.e. it lies on an edge at v_i, and the third edge at v_i is non-Petrie). So each
of the six open arcs joins c_{i-1} to c_i for some i and lies in the relative orthant of sigma_i. Six arcs joining
consecutive points of the 6-cycle c_0 ... c_5 and forming one closed curve through all six points are the six edges of
that cycle. Hence Gamma minus {c_0, ..., c_5} consists of the open arcs J_i^o = (c_{i-1}, c_i), J_i^o in the relative
open orthant of sigma_i; put J_i = [c_{i-1}, c_i].
*Step 2 (six lit arcs).* Fix i. Let a be the coordinate in which v_i and v_{i+1} differ, a' the coordinate in which
v_{i-1} and v_i differ, and g the third coordinate; write sigma = sigma_i. N^1(J_i) is contained in M(c_{i-1}) u O_i u
M(c_i) (Lemma 21.1(a), (c)). By Lemma 21.1(c), every vector of M(c_i) has sigma_{a'} n_{a'} >= 0 and sigma_g n_g >= 0,
and n_a = 0 when sigma_g n_g = 0; every vector of M(c_{i-1}) has sigma_a n_a >= 0, sigma_g n_g >= 0, and n_{a'} = 0 when
sigma_g n_g = 0; every vector of O_i has all sigma_j n_j >= 0. Suppose a positive combination of vectors of N^1(J_i)
vanishes. All have sigma_g n_g >= 0, so all have n_g = 0; then those from M(c_i) have n_a = 0 and those from
M(c_{i-1}) have n_{a'} = 0, so all of them lie in the pointed cone {n_g = 0, sigma_a n_a >= 0, sigma_{a'} n_{a'} >= 0}, and
a positive combination of non-zero vectors of a pointed cone is not zero. So 0 is not in conv N^1(J_i), and J_i is lit
(Lemma 18.1).
*Step 3 (the split point q).* Let phi(p) = w_1 (p_2 - 1) - w_2 (p_1 - 1). It is constant on lines parallel to w, so it
factors through pi = pi_w as a non-constant affine function on w-perp. The non-Petrie frame point m = (1, 1, t_3) on ell
has phi(m) = 0, is in K and is not on Gamma, so pi(m) is in the relative interior of pi K (otherwise the fibre over
pi(m) would be a single point of Gamma by (A2)(ii)). Hence the line {phi = 0} meets the relative boundary of pi K, and
so Gamma (A2)(iii), in exactly two points. Since phi(c_5) = w_1 (t_2 - 1) < 0 < w_2 (1 - t_1) = phi(c_0), each of the
two arcs of Gamma between c_5 and c_0 contains one of them: J_0 contains exactly one point q with phi(q) = 0, phi < 0 on
[c_5, q) and phi > 0 on (q, c_0]; in particular q is in J_0^o.
* On F(e_1), phi = w_1 (p_2 - 1) <= 0, with equality if and only if p_2 = 1; on F(e_2), phi = -w_2 (p_1 - 1) >= 0, with
  equality if and only if p_1 = 1. So [c_5, q) misses F(e_2), (q, c_0] misses F(e_1), and if q is in F(e_1) u F(e_2),
  then q is on ell.
* Gamma n ell is empty or {A_k(v)}: write A = A_k(v) = (1, 1, z_A) with -1 < z_A <= t_3. Points (1, 1, z) of K with
  z > t_3 lie in the relative open orthant of (+,+,+), so not on Gamma; the point z = t_3 is the non-Petrie frame point m;
  a point with z_A < z < t_3 lies in the relative interior of the segment K n ell, so its normal cone lies in e_3-perp
  (a supporting plane at an interior point of a segment contains the segment) and in O_0 = O_{(+,+,-)} (Lemma 21.1(a)),
  so n.w = n_1 w_1 + n_2 w_2 > 0 for n != 0 in it.
Since A_k(v) is not on Gamma by hypothesis, q is in neither F(e_1) nor F(e_2).
*Step 4 (two lit arcs through the missing vertex).* Let A' = [c_4, q] = J_5 u [c_5, q] and B' = [q, c_1] =
[q, c_0] u J_1. The normals of A' lie in M(c_4) u O_5 u M(c_5) u (the normal cones of the points of (c_5, q], which lie
in the relative open orthant of sigma_0, hence in O_0 = O_{(+,+,-)}, and never contain e_2). By Lemma 21.1(c):
M(c_4) (edge parallel to e_3, signs (+, -) in coordinates 1, 2) has n_1 >= 0, n_2 <= 0, and n_3 = 0 when n_1 = 0;
O_5 = O_{(+,-,-)}; M(c_5) (edge parallel to e_2, signs (+, -) in coordinates 1, 3) has n_1 >= 0, n_3 <= 0, and n_2 = 0
when n_1 = 0. Suppose a positive combination of unit normals of A' vanishes. All have n_1 >= 0, so all have n_1 = 0.
Then all have n_3 <= 0 (M(c_4): n_3 = 0; O_5, O_0: n_3 <= 0; M(c_5): n_3 <= 0), so all have n_3 = 0. What remains are
multiples of -e_2 (from M(c_4) and O_5; M(c_5) contributes only 0) and of +e_2 (from O_0). A vanishing combination
therefore needs e_2 in the normal cone of a point of (c_5, q], which is excluded. So A' is lit. Symmetrically for B':
O_0, M(c_0) (edge parallel to e_1, signs (+, -) in coordinates 2, 3: n_2 >= 0, n_3 <= 0, n_1 = 0 when n_2 = 0),
O_1 = O_{(-,+,-)} and M(c_1) (edge parallel to e_3, signs (-, +) in coordinates 1, 2: n_1 <= 0, n_2 >= 0, n_3 = 0 when
n_2 = 0) all have n_2 >= 0; a vanishing combination has all n_2 = 0, then all n_3 <= 0 and hence n_3 = 0, and what
remains are multiples of -e_1 (O_1, M(c_1)) and +e_1 (O_0, from points of [q, c_0)); e_1 in the normal cone of a point
of [q, c_0) is excluded. So B' is lit.
*Step 5.* A' u B' u J_2 u J_3 u J_4 = [c_4, q] u [q, c_1] u [c_1, c_4] = Gamma, five lit closed arcs (the split point q
belongs to both A' and B'). With +-w (Lemma 18.3), I(K) <= 7. []

Remark 21.4 below discusses the hypothesis on w. The proof shows more precisely that the six arcs J_i are lit for every
direction satisfying the frame hypothesis, and that the arc through the missing vertex v_0 is split at the single
point q where Gamma crosses the plane through ell parallel to w: the corner regions of v_5, v_0, v_1 are covered by two
arcs instead of three. The only obstruction is the single point A_k(v).

**Theorem 21.3 (cuboctahedron theorem).** Let Q be a parallelepiped and K a convex body with C(Q) contained in K and K
contained in Q, where C(Q) is the convex hull of the twelve edge midpoints of Q. Then I(K) <= 7, or K = Q. More
precisely, if a vertex v of Q is not in K, then for each axis k there is a non-empty open set of directions in the
octant sigma(v, k) (in the coordinates of Theorem 21.2, containing every (1, 1, eta) with 0 < eta < kappa, kappa as
below) such that for every segment-free w in it Gamma_w is covered by five lit closed arcs.

*Proof.* After an affine map Q = [-1, 1]^3, and C(Q) = {x in Q : |x_1| + |x_2| + |x_3| <= 2} contains 0 in its
interior. If K != Q, some vertex v of Q is not in K (K is convex and contained in Q). The twelve midpoints form a
contact frame with t = 0. Take v = v_0 = (1, 1, -1), k = 3 as in the proof of Theorem 21.2, and w = (w_1, w_2, w_3) with
all w_a > 0 and

  (ADM)  w_a < w_b + w_c  for {a, b, c} = {1, 2, 3}.

*The non-Petrie midpoints are not on Gamma_w.* For m = (1, 1, 0), Lemma 21.1(c) with t = 0 gives N_m in
M(m) = {n_1 >= |n_3|, n_2 >= |n_3|}, and for n != 0 in M(m), n.w >= |n_3| (w_1 + w_2) + n_3 w_3 >= |n_3|(w_1 + w_2 - w_3),
which is > 0 if n_3 != 0 (ADM), while n.w > 0 if n_3 = 0. The other five non-Petrie midpoints are treated in the same
way (for (-1, -1, 0) with the opposite sign; for those on edges parallel to e_1 or e_2 with the corresponding
inequality of ADM).
*A_3 := A_k(v) can be kept off Gamma_w.* K n ell contains the midpoint (1, 1, 0) and not v_0, so A_3 = (1, 1, -1 + a_3)
with 0 < a_3 <= 1. If a_3 = 1, A_3 is the midpoint, which is not on Gamma_w under ADM. Otherwise A_3 lies in the open
orthant (+, +, -), so N_{A_3} is contained in O_0 (Lemma 21.1(a)). Moreover -e_3 is not in N_{A_3}: otherwise
h_K(-e_3) = 1 - a_3 < 1, but K contains (1, 0, -1). Hence kappa := min {n_1 + n_2 : n in N^1_{A_3}} > 0 (on
O_0 n S^2, n_1 = n_2 = 0 forces n = -e_3; N^1_{A_3} is compact). For w = (1, 1, eta) with 0 < eta < kappa, every unit
n in N_{A_3} has n.w >= kappa - eta > 0, so A_3 is not on Gamma_w. This condition is open in w (compactness of
N^1_{A_3}), ADM holds at (1, 1, eta) for 0 < eta < 2 and is open, and all w_a > 0 is open.
*Conclusion.* The intersection U of these open sets is non-empty, and by (A3) it contains a segment-free w. Theorem 21.2
applies to w and gives five lit closed arcs; with +-w, I(K) <= 7. []

*Dependencies.* For general convex bodies, Theorem 21.3 uses [AHZ26] Lemma 4.1 ((A2): (i) for the directions +-w,
(ii) and (iii) in Steps 1 and 3 of Theorem 21.2) and Theorem 4.4 ((A3): a segment-free direction in the open set U).
It does not use Lemma 3.4 ((A1)), Theorem 6.5 ((A4)) or any S-length. Only for polytopes is it elementary: then (A2)
holds by Lemma 18.4 and the remark after it, and the directions parallel to a facet form finitely many great circles,
so U contains segment-free directions.

*Remark 21.4 (the frame hypothesis for t != 0).* In Theorem 21.2 with a general contact frame, the non-Petrie frame
points are off Gamma_w whenever, for each a and {b, c} = {1, 2, 3} \ {a},

  w_a < (1 + t_a)(w_b/(1 - t_b) + w_c/(1 - t_c))   and   w_a < (1 - t_a)(w_b/(1 + t_b) + w_c/(1 + t_c)).

(For the point (1, 1, t_3): if n is in M(c) with n_3 < 0, then n.w >= |n_3| ((1 + t_3)(w_1/(1 - t_1) + w_2/(1 - t_2))
- w_3) > 0, and n_3 >= 0, n != 0 gives n.w > 0 directly; the point (-1, -1, t_3) gives the second inequality with the
opposite sign; the others are the same with the coordinates permuted.) If |t_1 + t_2 + t_3| < 1, this region is
non-empty: w_a = 1 - t_a^2 satisfies all six inequalities (the first reduces to t_1 + t_2 + t_3 > -1, the second to
t_1 + t_2 + t_3 < 1). We do not claim the converse. At w_3 = 0 the four inequalities with a = 1, 2 have no common
solution unless t_1 + t_2 = 0, and by continuity the region then avoids a neighbourhood of the face diagonal
(w_3 -> 0) where the A_k(v)-condition was secured for t = 0; so for t != 0 the two conditions of Theorem 21.2 can
conflict, and Theorem 21.2 is stated conditionally.

**Example 21.5 (bulged near-cubes).** Let N > 0, 0 < h < N and M >= 1 be an integer. On the facet x = N of Q_N =
[-N, N]^3 take the polyline

  (N, N - h (j/M)^2, (1 - h/N) j N/M),   j = -M, ..., M,

running along the side y = N of that facet, and let BSQ(N, h, M) be the convex hull of all images of these points under
the 48 symmetries of Q_N. Its j = 0 points are the twelve edge midpoints of Q_N (images of (N, N, 0)), so
C(Q_N) is contained in BSQ(N, h, M), which is contained in Q_N. Every generating point has a coordinate of absolute
value at most N - h, so no vertex of Q_N (an extreme point of Q_N) is in BSQ(N, h, M); in particular
BSQ(N, h, M) != Q_N. By Theorem 21.3, **I(BSQ(N, h, M)) <= 7 for all such N, h, M.** The same argument applies to the
convex body obtained in the limit M -> infinity (the convex hull of the parabolic arcs), which contains the midpoints,
lies in Q_N and misses its vertices.

These bodies are not covered by Theorem 20.8 for the parameters computed: in BSQ no edge of Q_N is a segment of the body,
the longest boundary segments have S-length of order 1/M, and the facets meeting at a corner of Q_N are cut. The
following is computational evidence (author-side, exact rational arithmetic over every cell of the arrangement of
facet-normal great circles), not proof: for (N, h, M) = (60, 1, 2), (60, 3, 2), (60, 6, 2), (60, 2, 3), (60, 6, 3), no
segment-free w satisfies (a) or (b) of Theorem 20.8 (minimum over w of L - (longest segment) between 10.350 and 11.308),
every shadow polygon has more than 9 vertices (so (c) fails), and (d) is void for polytopes (a vertex of P on Gamma_w
has a three-dimensional normal cone). The minimum of L over w was 12 - 12h/N in every case. For (60, 12, 2), condition
(a) holds. The independent referee checked Theorem 21.3 on BSQ(12, 1, 2), (60, 1, 2), (60, 6, 2), (60, 2, 3),
(60, 12, 2) (Section 25) and found I(BSQ(12, 1, 2)) = 4.

---------------------------------------------------------------------------------------------------

## 22. Three neighbours of a vertex: Theorem TRI7

This section uses the methods of Part II (explicit directions and Lemma BACK), not shadow boundaries; it is placed here
because it was obtained and refereed together with the rest of this part. It is a polytope result: it uses a margin over
the finitely many vertices, Part I, Lemma 2.7(i), and Theorem 9.1 (FOUR) of Part II, all of which are polytope
arguments.

**Theorem 22.1 (TRI7).** Let K be a convex polytope and P a parallelepiped with K contained in P, such that the three
vertices of P adjacent to some vertex a_0 of P lie in K. Then I(K) <= 7, or K = P.

P need not be a minimal parallelepiped, and a_0 may or may not be in K. P is automatically circumscribed (see the
proof).

*Proof.* Lighting is affine invariant, so take P = Q = [0, 1]^3 (in the bit-string notation of Part II), a_0 = 001,
whose neighbours are 000, 011, 101; let a_7 = 110 be the vertex opposite a_0. K touches all six facets of Q: x = 0 and
y = 0 and z = 0 at 000, x = 1 at 101, y = 1 at 011, z = 1 at 011.
*Case 110 in K.* The set C of vertices of Q in K contains the four corners 000, 011, 101, 110, one class of the
bipartition of the edge graph of Q. An orbit-5 set (two opposite parallel edges, such as {000, 001, 110, 111}) contains
two corners of each class, so C is not of orbit-5 type (if |C| = 4, C is the tetrahedral set; if |C| >= 5, C has more
than four elements). |C| >= 4 and K touches all six facets, so Part II, Theorem 9.1 (FOUR) applies with its side
condition satisfied and gives I(K) <= 7 or K = Q.
*Case 110 not in K.* Put h(x, y, z) = x + y - z and F = conv(000, 011, 101). A point of the plane {h = 0} has the form
(b, a, a + b) = a (011) + b (101) + (1 - a - b)(000); it is in Q if and only if a, b >= 0 and a + b <= 1, so
Q n {h = 0} = F, and it is in relint F if and only if a > 0, b > 0, a + b < 1. Since F is contained in K, also
K n {h = 0} = F. On Q, h <= 2, with h = 2 only at 110; so h < 2 on K.
(i) *Vertices u = (x, y, z) of K with h(u) < 0* are lit by u_0 = (1, 1, -1). The ray u + s u_0 meets {h = 0} at
s = -h(u)/3 > 0, in p = ((2x - y + z)/3, (2y - x + z)/3, (x + y + 2z)/3). From z > x + y >= 0: z - y > x >= 0 gives
p_x > 0, z - x > y >= 0 gives p_y > 0, and p_x + p_y = p_z = (x + y + 2z)/3 < z <= 1. So p is in relint F, and u_0
lights u by Part II, Lemma 11.4(a) (BACK; u is off the plane of F).
(ii) *Vertices of K with h = 0* are vertices of F, i.e. among 000, 011, 101. For each such vertex c the direction g - c,
with g a fixed interior point of K, lights c (Part II, Lemma 11.3(c)). Three directions.
(iii) *Vertices u = (x, y, z) of K with h = h(u) > 0.* For d = (-a, -b, c) with a + b + c = 1, h(d) = -1, so the ray
u + s d meets {h = 0} at s = h, in (x - a h, y - b h, z + c h). Put r = x/h, t = y/h, w = (1 - z)/h. By the description
of relint F and Lemma 11.4(a):

  (*)  d(a, b, c) := (-a, -b, c) lights u if r > a, t > b and w > c.

On Q n {h > 0} minus 110 we have r, t, w >= 0, and

  r + t = 1 + z/h,   r + w = 1 + (1 - y)/h,   t + w = 1 + (1 - x)/h,   r + t + w = 1 + 1/h > 3/2.

(F1) Any two of r, t, w have sum >= 1, with equality if and only if z = 0, y = 1, x = 1 respectively.
(F2) In each equality case the third number equals 1/h > 1/2.
Let g_m > 0 be smaller than every non-zero number among |r - 1/2|, |t - 1/2|, |w - 1/2| over the finitely many vertices
of K with h > 0, and let eps > 0 with eps + eps^2 < g_m. Put

  D3 = d(1/2 + eps + eps^2, 1/2 - eps, -eps^2),
  D2 = d(-eps^2, 1/2 + eps + eps^2, 1/2 - eps),
  D1 = d(1/2 - eps, -eps^2, 1/2 + eps + eps^2)

(each with coordinate sum a + b + c = 1). The condition of (*) on the coordinate -eps^2 holds automatically
(r, t, w >= 0). By the choice of eps, r > 1/2 + eps + eps^2 if and only if r > 1/2, and r > 1/2 - eps if and only if
r >= 1/2, and the same for t and w. Hence
* D3 lights u if r > 1/2 and t >= 1/2; D2 lights u if t > 1/2 and w >= 1/2; D1 lights u if w > 1/2 and r >= 1/2.
If none of r, t, w is <= 1/2, D3 lights u. If exactly one is: r <= 1/2 -> D2; t <= 1/2 -> D1; w <= 1/2 -> D3. If two
are, by (F1) both equal 1/2 and by (F2) the third is > 1/2: {r, t} -> D1; {t, w} -> D3; {r, w} -> D2. All three
cannot be <= 1/2, since r + t + w > 3/2.
So u_0, D1, D2, D3 and the three directions of (ii) light every vertex of K, and by Part I, Lemma 2.7(i), I(K) <= 7. []

*Remarks.* (1) At eps = 0 the four directions u_0, D1, D2, D3 are (1, 1, -1), (-1, 0, 1)/2, (0, -1, 1)/2,
(-1, -1, 0)/2, i.e. a_7 - a_0 and (a_k - a_7)/2 for the three neighbours a_k of a_0; they sum to 0. The cyclic tilt by
eps assigns each of the three seams (the facet diagonals of Q from 110, where two of r, t, w equal 1/2) to one
direction; without it the seams are not covered (Section 25 records the control computation).
(2) Theorem 22.1 contains, for polytopes, Part II, Theorem 13.2 (CLAW7: 100, 010, 001 are the neighbours of 000) and
Theorem 13.4 (ORB4-7: 001, 010, 111 are the neighbours of 011), with one proof, and adds the corner set {000, 011, 101}
(three vertices of one class), one of the eight orbits with at most three corners left open in Part II (Table 10.2):
**every polytope whose circumscribed parallelepiped has exactly the corner set {000, 011, 101} has I(K) <= 7.**

---------------------------------------------------------------------------------------------------

## 23. Polytopes with at most ten vertices

For a polytope P with n vertices, C = C(P) is the co-lightability graph (Part I, Definition 2.3). By Part I, Lemma 2.11,
I(P) <= n - sum (|S_i| - 1) for any disjoint lit vertex sets S_i (a lit set of j vertices saves j - 1 directions), and
nu(P) = alpha(C), the independence number of C (Part I, Lemma 2.7(ii) and Proposition 7.4). Every lit vertex set is a
clique of C.

**Proposition 23.1 (the equality case for at most nine vertices).** Every polytope in R^3 with at most nine vertices and
I(P) = 8 is a parallelepiped.

*Proof.* For n <= 8 this is Part I, Theorem 6.1. Let n = 9 and I(P) = 8. Then the savings are at most 1: C has no two
disjoint edges and no lit triple. A graph with no two disjoint edges is empty, a star or a triangle. If C is empty, the
nine vertices are pairwise antipodal, against Part I, Theorem 3.1 (Danzer-Grunbaum). If C is a star, the eight vertices
other than its centre are pairwise antipodal; if C is a triangle, the six vertices off it and one vertex of it are
pairwise antipodal. In both cases nu(P) >= 7, and Part I, Theorem 4.5 (CORE) gives I(P) = 8 only for a parallelepiped,
which has 8 vertices, not 9. []

*Dependencies.* Part I, Theorem 6.1 (with Appendix B, which uses Theorem 3.2 and Theorem B.1), Theorem 4.5 (with
Lemmas 4.1-4.4 and Theorem 3.3), Theorem 3.1, Lemmas 2.7 and 2.11 and Proposition 7.4. Proposition 23.1 inherits
every dependency of Theorems 6.1 and 4.5. It does not use [AHZ26].

**Proposition 23.2 (ten vertices: two patterns).** Let P have 10 vertices, I(P) = 8 and nu(P) <= 6. Then C is either
(K5) a 5-clique plus 5 isolated vertices, with no lit triple inside the clique; or
(DHT10) two disjoint triangles plus 4 isolated vertices, neither triangle lit.
Conversely, each pattern forces I(P) = 8 and nu(P) = 6.

*Proof.* The savings are at most 2, so the matching number mu(C) is at most 2, and alpha(C) = nu(P) <= 6. By the
Tutte-Berge formula, mu(C) = min over U of (10 + |U| - odd(C - U))/2, where odd counts the odd components; so some U has
odd(C - U) >= 6 + |U|. Picking one vertex in each component of C - U gives an independent set, so
6 >= alpha(C) >= (number of components of C - U) >= 6 + |U|. Hence U is empty and C has exactly six components, all odd,
each with independence number 1, i.e. each a clique. Six odd numbers summing to 10 are 5 + 1 + 1 + 1 + 1 + 1 or
3 + 3 + 1 + 1 + 1 + 1. A lit triple in the 5-clique, together with the disjoint edge formed by the remaining two clique
vertices, saves 3 directions; a lit triangle together with an edge of the other triangle saves 3. Either gives
I(P) <= 7. Conversely, in either pattern with the stated triples unlit, the lit sets are single vertices and edges of
the cliques (a lit set is a clique of C, and a lit set of four or five vertices would contain a lit triple), so a cover
needs 3 + 5 = 8 sets, resp. 2 + 2 + 4 = 8 sets, and alpha(C) = 6. []

**Theorem 23.3 (the K5 pattern does not occur).** No polytope has the pattern (K5).

*Proof.* Let S be the 5-clique and T the 5 isolated vertices: every T-T and T-S pair is antipodal, every S-S pair
co-lightable. This is the setting of Part I, Appendix B.3 with |S| = 5 instead of 3, and Lemmas B.4-B.6 apply: their
proofs use only that T u {x} is pairwise antipodal for every x in S (Theorem 3.2, Lemmas A.1-A.3) and the following
fact (Pr) in place of the one stated there.
(Pr) Not all ten vertices lie on two parallel planes: otherwise P is a prismatoid with I(P) = 8, hence a parallelepiped
by Theorem B.1(3), which has 8 vertices.
So (Lemma B.4) every S-vertex lies on the plane of some layering of T, not all on one plane, and T = T_al for some real
al, with the layerings and symmetries of Lemma B.5 and the location Lemma B.6. Also (P0) of Appendix B.3 holds: vertices
on two different parallel supporting planes are antipodal. We follow the cases of Theorem B.7.
*Case SP: al in {0, -1}.* By the square-pyramid form after Lemma B.6 (and phi for al = -1), every S-vertex has height
H = +-1, the planes H = +-1 support P, and those at H = -1 lie on the cross of two lines. An S-vertex at H = 1 and one at
H = -1 would be antipodal (P0), but S-pairs are co-lightable; so all five have the same height. All at H = 1 puts all
vertices on the planes H = 0 and H = 1, against (Pr). All at H = -1 puts five vertices of P on two lines, so three on
one line, but no three vertices of a polytope are collinear. Contradiction.
*Case E: al > 1 or al < -2.* Only the layerings L1 and L2 exist (Lemma B.5), and Lemma B.6(a) and its sig- and phi-images
leave no position for an S-vertex.
*Case I: 0 < al <= 1 or -2 <= al < -1.* By phi assume 0 < al <= 1. If al < 1, only L1 and L2 exist, and Lemma B.6(b)
with sig confines S to the three points (1, 0, 1), (al - 1, 1, 1), (1, 1, 0). If al = 1, the three layerings and Lemma
B.6(b) confine S to {(1, 0, 1), (0, 1, 1), (1, 1, 0)}. In both cases |S| <= 3 < 5.
*Case II: -1 < al < 0.* Only L1 and L2 exist, so each S-vertex lies on z = 1 or on y = 1; by sig assume that the set S_z
of S-vertices on z = 1 has k >= 3 elements. All vertices have z <= 1: T-vertices have z in {0, 1}, and S-vertices on
y = 1 have z in [0, 1] by Lemma B.6(c) via sig. So F = P n {z = 1} is a face with vertex set {q, p} u S_z
(q = (0, 0, 1), p = (al, 1, 1)). By Lemma B.6(c), the (x, y)-parts of the points of S_z lie in Delta1 u Delta2, where
ka(x, y) = x - al y is positive on Delta1 (its vertex values are 1, 1, 1 + al + al^2) and negative on Delta2 = d - Delta1,
while ka vanishes on the line qp; so F is a convex polygon with k + 2 >= 5 vertices. The pair (q, p) and every pair
(x, s) with x in {q, p}, s in S_z are antipodal in P, hence in F (Lemma A.2), so for adjacent such pairs the angles of F
sum to at most pi (Lemma A.3). The chord qp splits the other vertices of F into two chains.
* If one chain is empty, F has cyclic order q, s_1, ..., s_k, p. Then angle(q) + angle(s_1) <= pi,
  angle(s_k) + angle(p) <= pi, and the k - 2 >= 1 angles at s_2, ..., s_{k-1} are < pi, so the angle sum is < k pi; but
  it equals (k + 2 - 2) pi = k pi.
* Otherwise let the chains have c_1, c_2 >= 1 points (c_1 + c_2 = k), with end points x_1, y_1 (the neighbours of q and
  p in the first chain) and x_2, y_2 (the neighbours of p and q in the second). Adding
  angle(q) + angle(x_1) <= pi, angle(q) + angle(y_2) <= pi, angle(p) + angle(y_1) <= pi, angle(p) + angle(x_2) <= pi,
  and using angle(q) + angle(p) = k pi - Sigma, where Sigma is the sum of the angles at S_z, gives
  2 Sigma - (x_1 + y_1 + x_2 + y_2) >= (2k - 4) pi (angles written by their vertices). A chain with c points contributes
  to the left side twice the sum of its angles minus its two end angles; this is 0 = (2c - 2) pi if c = 1, and if
  c >= 2 it equals (end angles) + 2 (inner angles) < 2 pi + 2 (c - 2) pi = (2c - 2) pi. Since k >= 3, one chain has
  c >= 2, so the left side is < (2k - 4) pi. Contradiction.
All cases are contradictory. []

The only place where the proof of Theorem B.7 used the unlit triple (Case SP) is replaced here by the count |S| = 5.

**Corollary 23.4 (ten vertices).** If a polytope P with 10 vertices has I(P) = 8, then its co-lightability graph is
the pattern DHT10: two disjoint triangles A, B and four isolated vertices T, with neither triangle lit.

*Proof.* P is not a parallelepiped, so nu(P) <= 6 by Part I, Theorem 4.5; Proposition 23.2 and Theorem 23.3. []

**Open: DHT10.** In this pattern T is antipodal to everything, every A-B pair is antipodal, and A and B are each
pairwise co-lightable but not lit. Every T u {a, b} (a in A, b in B) is then a 6-point antipodal set, hence lies on two
parallel planes with three points on each (Part I, Theorem 3.2); there are nine such sets. Excluding the pattern is a
finite case analysis of the kind in Appendix B of Part I, which has not been done. If it is excluded, the equality case
holds for all polytopes with at most ten vertices. (Every bound here is "I(P) = 8 implies parallelepiped"; I(P) <= 8
itself is [AHZ26, Theorem 1.1], or trivial for n <= 8.)

---------------------------------------------------------------------------------------------------

## 24. Open problems and evidence

### 24.1 The sharp inequality SL-12 and the equality case

**Conjecture 24.1 (SL-12).** Let K be a convex body in R^3 and w a segment-free direction with
10 <= L_S(Gamma_w) < 12. Then Gamma_w has a lit closed arc of S-length > L_S(Gamma_w) - 8; equivalently
Lambda(w) > L(w) - 8.

**Theorem 24.2 (SL-12 implies the equality case).** Assume Conjecture 24.1. Then every convex body K in R^3 that is not
a parallelepiped has I(K) <= 7. With [AHZ26, Theorem 1.1] and Part I, Theorem 4.7, this is the full equality case:
I(K) = 8 if and only if K is a parallelepiped.

*Proof.* By (A4) there is a segment-free w with L = L_S(Gamma_w) < 12. If L < 10, Theorem 20.8(a) applies. If
10 <= L < 12, Conjecture 24.1 gives Lambda > L - 8, and Corollary 20.4 with k = 5 covers Gamma_w by five lit closed
arcs; with +-w (Lemma 18.3), I(K) <= 7. A parallelepiped has I = 8 (Part I, Section 1.1). []

Only one long lit arc is needed: Corollary 20.4 turns it into a cover. The constant is sharp in the sense that for the
cube L = 12 and Lambda = 4 = L - 8 for every generic w; in the planar analogue (Section 19.1) the corresponding
statement, a lit arc of length >= p/2, is a theorem. By Remark 20.9 the conjecture is needed only at directions where
L >= 10, no segment of Gamma_w is longer than L - 10, some normal is non-unique, and (for polygons) Gamma_w has at least
ten vertices.

**Conjecture 24.3 (pointwise form).** For every convex polytope K and every segment-free w, Gamma_w is covered by
floor(L_S(Gamma_w)/2) lit closed arcs.

For L < 12 this gives at most five arcs, so with (A4) Conjecture 24.3 would give I(K) <= 7 for every polytope that is
not a parallelepiped. (Passing to general convex bodies would need the convex-body version of the statement, since I
is only upper semicontinuous; Part I, Section 7.3.) By Corollary 20.4 with k = floor(L/2), a sufficient condition at
w is Lambda > 2 + (L - 2 floor(L/2)).

**Note added (26 November 2026).** Conjecture 24.3 is false. There is a convex polytope with nine vertices and a
segment-free direction w whose shadow boundary has S-length L = 7.417... (so floor(L/2) = 3) and cannot be covered by
fewer than four lit closed arcs. That polytope has illumination number 4, so it is not a counterexample to the equality
case, and it does not bear on Conjecture 24.1, which concerns 10 <= L < 12; it shows only that the pointwise form
cannot be used. The example was found after this part was written and has been confirmed by two independent exact
computations; it will be given with exact data in a later part. The evidence reported in Section 24.2 stands as a
record of the bodies tested there.

**Conjecture 24.4 (missing corner).** Let K be a convex body in R^3, Q a minimal-volume parallelepiped containing K
(Part II, Lemma 14.1), and v a vertex of Q not in K. Then for some axis k there is a segment-free w in the open octant
sigma(v, k) (Section 21) such that Gamma_w is covered by five lit closed arcs.

Every convex body that is not a parallelepiped misses a vertex of each parallelepiped containing it (if K contains the
eight vertices of Q and lies in Q, then K = Q), so Conjecture 24.4 implies I(K) <= 7 for every such body, with Lemma
18.3. Theorem 21.3 proves it for bodies containing the twelve edge midpoints of Q (for every axis k, without
minimality), and Theorem 21.2 reduces it to a hypothesis on one direction for other contact frames.

### 24.2 Evidence

The following computations are evidence, not proof. They were run on the author side, in exact rational arithmetic,
over polytopes, computing for each body every distinct shadow polygon (one for each cell of the arrangement of the great
circles orthogonal to the facet normals), its exact S-length (Lemma 19.6), and the exact lit-arc data of Lemma 20.3.
They were not rerun by the referee, except where Section 25 says so.

* *SL-12.* 491 polytopes of structured families (bipyramids, pyramids, prisms, antiprisms, frusta and twisted prisms
  over 3- to 8-gons; cubes with 1-8 corners cut; edge chamfers; conv X_s; jittered octahedra, prisms and cubes; 150
  near-cubes, 150 lattice polytopes, 100 prismatoids), 19,816 distinct shadow polygons, 7,623 of them with
  10 <= L < 12: SL-12 held on all, with min (Lambda - L + 8)/(12 - L) = 1. A second set of 653 bodies (27,526 cells, of
  which 11,505 with 10 <= L < 12; 1,849 of these without an edge of S-length 2, and 145 with no edge longer than L - 10,
  all on cubes with 4-8 corners cut, 9-15 shadow vertices): SL-12 held on all, minimum margin Lambda - (L - 8) = 1/15
  (L = 359/30, Lambda = 121/30). Near-cubes (side 60, corners cut at depth 1-3, pushed or jittered vertices, small caps,
  conv X_s with small cuts or caps): 117 bodies, 2,936 cells with L < 12 (1,663 with 11.5 < L < 12): SL-12 held on all,
  with Lambda = 4 exactly on many cells with L between 11.83 and 11.97, so the inequality has no slack as L -> 12.
  Adversarial searches (exact evaluations of all cells per body): 59 climbs / 7,013 evaluations minimising the covering
  margin; 135 / 10,750 minimising 3 Lambda - L on cells with L < 12; 116 / 9,247 minimising Lambda on cells with
  L >= 10 (minimum Lambda = 4 exactly); 80 / 6,355 minimising Lambda - min(4, L/2) (minimum 0, never negative); 68 /
  4,719 from near-cube starts (minimum SL-12 margin 0.0308 at L = 11.987). No violation of SL-12 was found. Every cell
  with L >= 7 had Lambda >= 4.
* *Certificates.* On 666 bodies (the families above and the 13 bodies with the largest min_w L found in searches over
  the corner orbits of a circumscribed box), every body with a cell with L < 12 was certified by Theorem 20.8(a) (544
  bodies) or (b) (119 bodies); 3 bodies (cubes) have no such cell. An adversarial search (178 climbs, 10,637
  evaluations) against (a)-(b) found no uncertified non-parallelepiped; minimum margin 1/20. Example 21.5 shows that
  (a)-(d) do not suffice in general.
* *Pointwise form.* On the 19,816 shadow polygons above, Gamma_w was covered by floor(L/2) lit arcs in every case (0
  violations; the bound was attained on 4,668), and likewise by floor(L/2) lit sets. The stronger statement
  "Lambda >= min(4, L/2)" held on every cell. The statement "Lambda >= L/3" held on every cell with L < 12 and failed on
  247 cells, all with L >= 14.
* *Helly-type obstructions.* 81 minimal non-lit vertex runs of S-length < 12/5 contain no antipodal pair (shortest
  S-length exactly 2); an explicit example is a run of three pairwise co-lightable vertices of a near-cube with
  S-length 185/91 that is not lit. So arguments using antipodal pairs alone cannot prove SL-12.
* *Missing corner.* 4,139 bodies: 1,370 random polytopes containing the twelve edge midpoints of their box, 1,521
  polytopes with an exactly minimal box in the eight corner orbits with at most three corners (Part II, Table 10.2), 13
  named bodies, and 1,235 near-cubes and bodies touching all twelve, none, or independently placed points of the box
  edges. For every missing corner of every body, some axis k and some w in sigma(v, k) gave a cover of Gamma_w by five
  lit arcs (in one case of the 1,521 one axis needed six arcs and another axis at the same corner gave five). On the
  1,370 bodies of the cuboctahedral class every pair (corner, axis) worked, as Theorem 21.3 predicts.
* *Shadow bound.* On 976 bodies, min_w tau(Gamma_w) was never more than 5 when nu <= 6, and 2 + min_w tau(Gamma_w)
  equalled I(K) whenever I(K) >= 6, except for the triangular prism (I = 6, every Gamma_w has five pairwise antipodal
  vertices); 1,056 adversarial climbs (76,328 evaluations) maximising min_w tau under nu <= 6 never reached 6. In every
  case the optimal number of lit arcs equalled tau, i.e. the "+1" of Lemma 18.6 was never needed at the optimum.
* *DHT10.* 643 climbs (98,557 exact evaluations of ten-vertex polytopes in [0, 12]^3) never realised the pattern DHT10,
  even with lit triangles. Weak evidence: a climb in a small grid.

---------------------------------------------------------------------------------------------------

## 25. Verification and use of AI

### 25.1 How the results were produced and checked

The statements and proofs of this part were produced with AI assistance (Claude, Anthropic), under the direction of the
author, who chose the problem and is responsible for the text. They were checked by one independent AI referee pass:
a separate AI session that re-derived every proof step by hand and wrote its own exact-arithmetic code (pure Python,
integers and fractions), without importing the authors' scripts; an illumination routine written for an earlier referee
pass of Part I was used only as a black box for convex hulls and lexicographic lighting tests. The referee read the
arXiv HTML of [AHZ26] for the statements only.

The referee found no error and no counterexample. It made four statement-level remarks, all applied here:
1. In the contact-frame theorem (Theorem 21.2) the six arcs J_i are not in general lit by -sigma_i when t != 0; the
   sign-pattern argument is written out (Step 2 of the proof).
2. For the region of Remark 21.4 only the direction "non-empty if |t_1 + t_2 + t_3| < 1" was verified; only that
   direction is stated.
3. The cuboctahedron theorem (Theorem 21.3) uses [AHZ26] Lemma 4.1 and Theorem 4.4 for convex bodies; it is elementary
   only for polytopes. This is stated after its proof.
4. The nine-vertex result (Proposition 23.1) depends on Part I, Theorems 6.1 and 4.5; the dependencies are listed.

### 25.2 The referee's computations (exact)

These computations are evidence, not proof.

| results | computation | counts and outcome |
|---|---|---|
| Lemma 18.1 | 21,153 polytopes (cut cubes, tiny cuts, pyramids, moved corners, bevels, lattice polytopes, prisms, sphere approximations), all vertex pairs and 84,612 random vertex subsets | "a pair is not lit iff its S-distance is 2": 0 failures; S-distance <= 2: 0 failures; four-point criterion (Lemma 18.1(f)): 0 failures |
| Lemmas 20.1-20.3, Corollary 20.4, Lemmas 20.5-20.6, Theorem 20.8 | the same 21,153 bodies and 325,555 random shadow polygons (cells) | (A1) on runs (a non-lit run has S-length >= 2), EDGE2, SMALL-M, Lemma 20.2 and its converse, Corollary 20.4 for every k: 0 failures each; certificates (a), (b), (c) imply at most five lit arcs on 111,936 / 312,444 / 237,355 cells: 0 failures; exact I on all 21,085 certified bodies: none certified with I = 8; all 64 bodies with I = 8 are parallelepipeds; minimum of Lambda - (L - 8) over cells with L < 12: 1/6000 > 0. Certificate (d) cannot be tested on polytopes (it is void there) |
| Theorems 21.2, 21.3 | 27,916 random rational polytopes containing the 12 edge midpoints of [-1, 1]^3, with 0-7 corners of the cube; extra points near missing corners (plane cuts up to the full half-edge, tiny cuts of depth 1/50 to 1/1000, ridges, points on the planes x_a = 0), on facets and edges (including symmetric pairs that make midpoints non-extreme), and inside | exact I on 27,906 bodies (the other 10 are the cube): I = 4: 9,433; 5: 6,019; 6: 5,577; 7: 6,877; 8: 0; unchanged under a random rational shear of each body. The proof's construction at every missing corner and every axis, 372,945 (corner, axis) frames: the full cover structure (shadow vertices classified by orthant and Petrie midpoint, each lit by every arc of the cover containing it, the other vertices lit by +-w) and the seven directions lighting every vertex: 0 failures. Controls: the main-diagonal direction fails on 39,564 frames; dropping the arc B' fails on every frame |
| Example 21.5 | BSQ(12,1,2), (60,1,2), (60,6,2), (60,2,3), (60,12,2) | all 24 (corner, axis) frames pass both tests; I(BSQ(12,1,2)) = 4 |
| Theorem 22.1 | 72,364 polytopes, half of them inside random sheared parallelepipeds, 10,333 in the FOUR case; points near 110, on and just off the three seams, on facets and edges, in the region h < 0, and in the plane h = 0 | exact decision "I <= 7" on 71,802 bodies: 0 violations; exact I on a subsample: 4: 2,641; 5: 5,759; 6: 4,443; 7: 1,517; the seven directions of the proof on 61,469 bodies: 0 failures. Controls: untilted directions D1-D3 fail on 56,330 bodies; dropping u_0 fails on 40,724 |
| Proposition 23.1, Corollary 23.4 | 119,635 nine-vertex polytopes; 73,677 ten-vertex polytopes | nine vertices: 97,449 with nu <= 6, all with I <= 5; the others have nu = 7 and I = 7; no nine-vertex body with I = 8. Ten vertices: no body with I = 8 |

The referee re-derived by hand every step of Lemmas 18.1-18.6, Lemmas 20.1-20.7, Theorem 20.8, Theorems 21.2 and 21.3
(including the equality cases in Step 2, the inclusion of the split point q in both arcs A' and B', and the openness
of the conditions on w), Theorem 22.1 (all seven sub-cases of the assignment of D1, D2, D3, and the use of Part II,
Theorem 9.1 with its side condition) and Propositions 23.1-23.2. For Theorem 23.3 it checked the case logic (Cases E,
I, SP, II and the angle count); the lemmas of Part I, Appendix B used there were refereed with Part I. The referee
noted that Theorem 21.2 for t != 0 was re-derived with general t, and that the polytope case of Theorem 21.3 admits
explicit seven directions; that observation is not used here.

### 25.3 What has not been done

No human expert has read the proofs; there is no formal verification. The computations check finitely many bodies and
support, but do not replace, the proofs; the author-side computations of Section 24.2 were not independently rerun.
The background facts used without proof are those listed in Part I, Section 8, together with: Caratheodory's and Helly's
theorems, the Tutte-Berge formula, Golab's theorem on the self-perimeter of planar convex bodies [Gol32] (used only in
Section 19 and, through Lemma 19.7, in Lemma 20.5 in its general form), the monotone correspondence between boundary
points and normals of a planar convex body, the facet structure of Minkowski sums of polytopes (Lemma 19.6), and
continuity of arclength along a rectifiable curve. The statements of [AHZ26] listed in Section 17.2 are used as black
boxes; their proofs were not checked here.

**Gaps.** While preparing this text no step was found that needs more than what is written; none is known to the
author.

---------------------------------------------------------------------------------------------------

## References

[AHZ26] D. Aiger, S. Har-Peled, G. Zuzic, Hadwiger's covering conjecture in three dimensions, arXiv:2611.32334
(submitted 24 November 2026), math.MG. Statements used: Definitions 2.7-2.10, Lemma 3.4, Lemma 4.1, Theorem 4.4,
Theorems 5.2, 5.3 and 6.5 with Section 6.1, Theorem 1.1.

[Gol32] S. Golab, Quelques problemes metriques de la geometrie de Minkowski, Trav. Acad. Mines Cracovie 6 (1932),
1-79. (to be verified: title accents, journal, pages; and a reference for the equality cases of the self-perimeter
bounds)

Part I: The equality case of Hadwiger's covering problem in R^3 for bodies with seven antipodal points (this draft),
with its references.

Part II: Polytopes with at least four vertices of a circumscribed parallelepiped (this draft).
