# Part IV. An explicit neighbourhood of the cube

Lee Marshall

Draft v0.4, 25 November 2026. AI-assisted; checked by an independent AI referee pass with its own exact computations;
not yet read by a human expert. A working draft: it will be revised.

This part continues Part I ("The equality case of Hadwiger's covering problem in R^3 for bodies with seven antipodal
points"), Part II ("Polytopes with at least four vertices of a circumscribed parallelepiped") and Part III ("Shadow
boundaries: certificates for seven directions"). Results of those parts are cited by their numbers there (Part I,
Lemma 2.4; Part III, Conjecture 24.1; ...) and are not re-proved. Sections and statements of this part carry the prefix
IV (Section IV.8, Lemma IV.8.2, ...), so that no number clashes with an earlier part. Notation is plain text as in
Parts I-III.

---------------------------------------------------------------------------------------------------

## IV.1 The theorem and its context

### IV.1.1 Statement

Throughout, Q = [-1, 1]^3, |x|_1 = |x_1| + |x_2| + |x_3|, |x|_inf = max_c |x_c|, and for a real number y we write
y^+ = max(y, 0), y^- = max(-y, 0). For a convex body K and x in bd K, N(x) = N_x(K) is the normal cone (Part I,
Section 2.1). A direction d lights x in bd K if and only if d.n < 0 for every n in N(x) \ {0} (Part I, Lemma 2.4); we
use this criterion without further mention. d_BM is the Banach-Mazur distance for not necessarily symmetric bodies
(Section IV.2).

*Edges and local coordinates.* Let l be an edge of Q. A symmetry of Q (a signed permutation of the coordinates) maps l
to the edge with ends v = (1, 1, 1) and v' = (1, 1, -1); the coordinates obtained in this way are the *local
coordinates* of l. In them the axis of l is the third coordinate, and the six vertices of Q not on l are: the four
*neighbours* (-1, 1, 1), (1, -1, 1) of v and (-1, 1, -1), (1, -1, -1) of v', and the two *far corners* (-1, -1, 1),
(-1, -1, -1).

**Definition IV.1.1 (the seven directions).** Let theta = 1/10 and delta > 0. In the local coordinates of an edge l:
* the two *far directions* (1, 1, -1) and (1, 1, 1) (that is, -w for the two far corners w);
* the four *tilted directions* (theta, -1, -1), (-1, theta, -1), (theta, -1, 1), (-1, theta, 1) (that is, -w for a
  neighbour w, with the coordinate in which w differs from its neighbour on l multiplied by theta);
* one *merged direction* from the class
    C(l, delta) = {(-alpha, -beta, c) : max(alpha, beta) = 1, min(alpha, beta) >= 1/10, |c| <= 9 delta}
  (positive multiples of a vector are the same direction).
The first six are the *side directions* of l.

**Theorem IV.1.2.** Let K be a convex body in R^3 with d_BM(K, cube) <= 1 + 1/500 that is not a parallelepiped. Then
I(K) <= 7. Explicitly: after an affine map, (1 - delta) Q is contained in K and K is contained in Q for some
delta <= 1/250 (Lemma IV.3.1), and then there are an edge l of Q and a direction p in C(l, delta) such that the six
side directions of l together with p illuminate K.

*Remark.* The merged direction p can be taken of the form (-1, -1, c), |c| <= 9 delta, in the cases of Sections IV.6
and IV.8. In the case of Section IV.9 (the eight fat points span a parallelepiped different from K) the proof produces
a direction of C(l, delta) with min(alpha, beta)/max(alpha, beta) >= 0.96 that need not have alpha = beta.

The constant 1/500 is not optimised. The step that limits it is Lemma IV.5.3, which needs (314/3) delta <= 0.42; at
delta = 1/250 the left side is 0.4187 (Section IV.10). The proof uses no polytope or smoothness assumption: it works
pointwise on bd K.

### IV.1.2 Relation to Livshyts and Tikhomirov

Livshyts and Tikhomirov [LT17, Theorem 1] proved: for every n >= 3 there is delta(n) > 0 such that every convex body B
in R^n with 1 != d_BM(B, cube) <= 1 + delta(n) can be illuminated by 2^n - 1 directions. Their Banach-Mazur distance
for non-symmetric bodies allows separate translations in the two inclusions, as ours does (Section IV.2), and the
hypothesis d_BM != 1 excludes exactly the parallelotopes. They state that delta(n) is not explicit, since their
argument uses continuity arguments.

* What [LT17] covers and Theorem IV.1.2 does not: every dimension n >= 4. In R^3, if delta(3) > 1/500, also the bodies
  with 1 + 1/500 < d_BM <= 1 + delta(3).
* What Theorem IV.1.2 adds: in R^3, an explicit admissible value delta(3) = 1/500, and explicit directions (six fixed
  directions determined by the normalising cube and an edge, and one direction from an explicit class).
* Neither implies the other. Theorem IV.1.2 is the case n = 3 of [LT17, Theorem 1] with the value delta(3) = 1/500; it
  says nothing for n >= 4. Conversely, since delta(3) of [LT17] is not explicit, [LT17] does not imply the statement
  for the neighbourhood 1 + 1/500, and it gives no directions.

The proof below follows the scheme of [LT17] for n = 3 in outline (six slightly tilted corner directions and one merged
direction), but every step is an explicit inequality; the step that replaces a compactness argument is the stability
statement of Section IV.8.

### IV.1.3 Relation to Parts I-III and to the equality case

By Part I, Theorem 4.7, together with the bound I(K) <= 8 of Aiger, Har-Peled and Zuzic [AHZ26], the equality case of
the illumination conjecture in R^3 (I(K) = 8 only for parallelepipeds) is equivalent to EQ7. Theorem IV.1.2 gives
I(K) <= 7 directly for every non-parallelepiped within Banach-Mazur distance 1 + 1/500 of the cube. With [AHZ26], the
equality case is therefore now proved for all convex bodies within 1 + 1/500 of the cube, in addition to the classes of
Parts I-III (bodies with seven pairwise antipodal points, Part I; the polytopes of Part II, Theorem 9.1; the bodies
certified in Part III).

Theorem IV.1.2 needs no incidence hypothesis (antipodal points, vertices or edge points of a circumscribed
parallelepiped), whereas the theorems of Parts I-III require such incidences exactly. We do not determine which bodies
of the neighbourhood were already covered by Parts I-III. The classes are not nested in the other direction: a
polytope within distance 1 + 1/500 of the cube has at least eight vertices (in the position of Lemma IV.3.1, a vertex
x maximising u.x over K for u in {+-1}^3 has u.x >= 3(1 - delta), hence u_c x_c >= 1 - 3 delta > 0 for every c, so
different u give different vertices), so the seven-vertex bodies conv(X_s) of Part I lie outside the neighbourhood.

---------------------------------------------------------------------------------------------------

## IV.2 The Banach-Mazur distance for non-symmetric bodies, and Lemma D

**Definition IV.2.1.** For a convex body K in R^n and the cube Q_n = [-1, 1]^n,

  d_BM(K, cube) = inf { lambda >= 1 : TQ_n + a is contained in K and K is contained in lambda TQ_n + b,
                        for some invertible affine map T and vectors a, b }.

The infimum is attained by a standard compactness argument; this is not used below. The two translations are
independent. A convention that requires a common centre (a = b, or a homothety about a fixed point) gives a number at
least as large, since every same-centre sandwich is a sandwich in the sense above; so Theorem IV.1.2 also holds under
such conventions. The definition of [LT17] (B contained in T(cube) + x, contained in lambda B + y) is equivalent to
Definition IV.2.1 after dividing by lambda. We write d(K) = d_BM(K, cube).

**Lemma IV.2.2 (Lemma D).** Let K be a convex body in R^n and d = d(K - K). Then d(K - K) <= d(K). If d < 2, then
also d(K) <= d/(2 - d). More precisely, if lambda in [1, 2) is such that K - K admits a sandwich
TQ_n + a in K - K in lambda TQ_n + b, then, with eta = lambda - 1 and theta = eta/(1 + eta):
(i) after an invertible affine map, K is contained in [0, 1]^n;
(ii) (corollary) in this position K contains, for every vertex v of [0, 1]^n, a point p_v with |p_v - v|_inf <= theta;
(iii) [theta, 1 - theta]^n is contained in K, so d(K) <= 1/(1 - 2 theta) = (1 + eta)/(1 - eta) = lambda/(2 - lambda).

*Proof.* *Lower bound.* Let lambda be such that TQ_n + a is contained in K and K in lambda TQ_n + b. Then
K - K contains (TQ_n + a) - (TQ_n + a) = TQ_n - TQ_n = 2 L Q_n (L the linear part of T, Q_n symmetric), and is contained
in (lambda TQ_n + b) - (lambda TQ_n + b) = 2 lambda L Q_n. So d(K - K) <= lambda; take the infimum over lambda.

*Centring.* Let C = K - K, a centrally symmetric body, and let TQ_n + a be contained in C, C in lambda TQ_n + b. Write
TQ_n = L Q_n + t; absorbing t into a and b we may assume T = L is linear. Since C = -C and Q_n = -Q_n, also
LQ_n - a is contained in C and C in lambda LQ_n - b. By convexity, LQ_n = (1/2)(LQ_n + a) + (1/2)(LQ_n - a) is
contained in C. If x is in C, then x - b and x + b are in lambda LQ_n, hence so is their mean x. So
LQ_n is contained in C, which is contained in lambda LQ_n.

*(i).* Apply the linear map (lambda L)^{-1}: then (1/lambda) Q_n is contained in K - K, which is contained in Q_n. The
width of K in the direction e_i is h_K(e_i) + h_K(-e_i) = h_{K-K}(e_i) <= 1. Translate K so that min_K x_i = 0 for
every i; then K is contained in [0, 1]^n.

*(ii).* Let v be a vertex of [0, 1]^n and s = 2v - 1 in {+-1}^n. The point s/lambda lies in (1/lambda) Q_n, hence in
K - K: s/lambda = x - y with x, y in K. If s_i = 1, then x_i = y_i + 1/lambda >= 1/lambda = 1 - theta. If s_i = -1,
then x_i = y_i - 1/lambda <= 1 - 1/lambda = theta. So p_v = x satisfies |p_v - v|_inf <= theta.

*(iii).* For u in R^n let v be the vertex of [0, 1]^n with v_i = 1 where u_i > 0 and v_i = 0 otherwise. Then
h_K(u) >= u.p_v >= u.v - theta |u|_1 = sum_{u_i > 0} u_i (1 - theta) + sum_{u_i < 0} u_i theta
= h_{[theta, 1-theta]^n}(u). So [theta, 1 - theta]^n is contained in K, which is contained in [0, 1]^n; the two cubes
are homothetic with ratio 1/(1 - 2 theta), and 1 - 2 theta = (1 - eta)/(1 + eta) > 0 as eta < 1. Taking the infimum
over admissible lambda, and using the continuity of lambda/(2 - lambda), gives d(K) <= d/(2 - d). []

*Remark.* If K - K is a parallelotope, the argument applies with lambda = 1, so theta = 0 and K contains all vertices
of the box [0, 1]^n: K is that box. Only Lemma IV.2.2 is used from this section.

---------------------------------------------------------------------------------------------------

## IV.3 Normalisation

**Lemma IV.3.1 (normalisation).** If d(K) <= 1 + 1/500 for a convex body K in R^3, then after an invertible affine map
(1 - delta) Q is contained in K and K is contained in Q, with delta <= 1/250.

*Proof.* By Lemma IV.2.2, d(K - K) <= 1 + 1/500 < 1 + 1/499, so K - K admits a sandwich with some lambda <= 1 + 1/499.
Lemma IV.2.2(i), (iii) put K, after an affine map, between [theta, 1 - theta]^3 and [0, 1]^3 with
theta = eta/(1 + eta), eta = lambda - 1 <= 1/499. The map x -> 2x - (1, 1, 1) takes these to (1 - 2 theta) Q and Q.
Put delta = 2 theta = 2 eta/(1 + eta); this is increasing in eta, and at eta = 1/499 it equals 1/250. []

**From now on** (1 - delta) Q is contained in K, K is contained in Q, 0 < delta <= 1/250 and theta = 1/10. (If
delta = 0, then K = Q.) The symmetries of Q preserve these hypotheses and the whole construction, and are used freely.

**Lemma IV.3.2 (localisation of normals).** Let x be in bd K and n in N(x). Then
  sum_c |n_c| (1 - sgn(n_c) x_c) <= delta |n|_1,
and each term of the sum is >= 0. Consequently, for w_c in {+-1}: if w_c x_c >= -1/2, then w_c n_c >= -2 delta |n|_1;
if w_c x_c >= 1/2, then w_c n_c >= -(2/3) delta |n|_1.

*Proof.* n.x = h_K(n) >= h_{(1-delta)Q}(n) = (1 - delta)|n|_1, so |n|_1 - n.x = sum_c |n_c|(1 - sgn(n_c) x_c) <=
delta |n|_1, and each term is >= 0 because |x_c| <= 1. If w_c n_c < 0, then sgn(n_c) = -w_c and the c-th term is
|n_c|(1 + w_c x_c); it is <= delta |n|_1, and 1 + w_c x_c >= 1/2 (resp. >= 3/2) gives |n_c| <= 2 delta |n|_1 (resp.
<= (2/3) delta |n|_1). []

**Lemma IV.3.3 (extended orthants).** For a vertex w of Q let E_w = {x : w_c x_c >= -1/2 for c = 1, 2, 3}. Then -w
lights every point of bd K n E_w.

*Proof.* Let x be in bd K n E_w, n in N(x) \ {0}, and m_c = w_c n_c. By Lemma IV.3.2 each m_c >= -2 delta |n|_1, so
sum_c m_c^- <= 6 delta |n|_1 and (-w).n = -sum_c m_c = -(sum_c |m_c| - 2 sum_c m_c^-) <= -(1 - 12 delta)|n|_1 < 0. []

---------------------------------------------------------------------------------------------------

## IV.4 The seven directions and the class of merged directions

Fix an edge l of Q and work in its local coordinates (Section IV.1.1). Put R_l = {x : x_1 > 1/2, x_2 > 1/2}.

**Lemma IV.4.1 (the side directions).** The six side directions of l light every point of bd K outside R_l.

*Proof.* *Tilted directions.* Let w be a neighbour of v or v', D_w its tilted direction, and i the coordinate in which
D_w is multiplied by theta. Let x be in bd K n E_w and n in N(x) \ {0}; put m_c = w_c n_c. As in Lemma IV.3.3,
sum_c m_c >= (1 - 12 delta)|n|_1, and sum_{c != i} m_c >= -4 delta |n|_1 (two terms, each >= -2 delta |n|_1). Since
D_w.n = -sum_{c != i} m_c - theta m_i,
  -D_w.n = theta sum_c m_c + (1 - theta) sum_{c != i} m_c >= (theta (1 - 12 delta) - 4 delta (1 - theta)) |n|_1 > 0
(at delta = 1/250: 0.0952 - 0.0144 = 0.0808; the bracket decreases with delta). So D_w lights x. For a far corner w,
-w lights bd K n E_w by Lemma IV.3.3.
*Covering.* Let x be in bd K and sigma = sgn x_3 (sigma = 1 if x_3 = 0), so sigma x_3 >= 0.
* If x_1 <= 1/2 and x_2 <= 1/2: x is in E_w for the far corner w = (-1, -1, sigma).
* If x_1 <= 1/2 < x_2: x is in E_w for w = (-1, 1, sigma), a neighbour of v or v' differing from it in coordinate 1.
* If x_2 <= 1/2 < x_1: x is in E_w for w = (1, -1, sigma), a neighbour differing in coordinate 2.
The remaining points have x_1 > 1/2 and x_2 > 1/2. []

Let U_l be the set of points of bd K lit by none of the six side directions. By Lemma IV.4.1, U_l is contained in
R_l.

**Lemma IV.4.2 (normals at unlit points).** Every x in U_l has n^(1), n^(2) in N(x) \ {0} with
n^(i)_i >= (1 - 2 theta)|n^(i)|_1 for i = 1, 2.

*Proof.* Take i = 1; the case i = 2 follows by exchanging the coordinates 1 and 2, which maps l, R_l and the set of side
directions to themselves.
*Case x_3 >= -1/2.* x is not lit by (theta, -1, -1), so some m in N(x) \ {0} has theta m_1 - m_2 - m_3 >= 0, i.e.
m_2 + m_3 <= theta m_1. As x is in R_l, Lemma IV.3.2 gives m_1, m_2 >= -(2/3) delta |m|_1, and m_3 >= -2 delta |m|_1.
Hence
  |m_2| + |m_3| = (m_2 + m_3) + 2(m_2^- + m_3^-) <= theta m_1 + (16/3) delta |m|_1.
If m_1 <= 0, this gives |m_2| + |m_3| <= (16/3) delta |m|_1, and |m_1| = m_1^- <= (2/3) delta |m|_1, so
|m|_1 <= 6 delta |m|_1 < |m|_1, impossible. So m_1 > 0, |m_2| + |m_3| <= (theta + (16/3) delta)|m|_1, and
  m_1 = |m|_1 - |m_2| - |m_3| >= (1 - theta - (16/3) delta)|m|_1 >= (1 - 2 theta)|m|_1,
as (16/3) delta <= 0.0214 <= theta. Put n^(1) = m.
*Case x_3 < -1/2.* x is not lit by (theta, -1, 1), so some m has m_2 - m_3 <= theta m_1. Now -x_3 > 1/2, so
-m_3 >= -(2/3) delta |m|_1 by Lemma IV.3.2, and the same computation with -m_3 in place of m_3 gives
|m_2| + |m_3| <= theta m_1 + (8/3) delta |m|_1, and then m_1 >= (1 - 2 theta)|m|_1 as before. []

---------------------------------------------------------------------------------------------------

## IV.5 Fat points

**Definition IV.5.1.** Let v be a vertex of Q and 0 <= psi < 1. A point x in bd K is *psi-fat at v* if N(x) contains
non-zero vectors n^(1), n^(2), n^(3) with v_c n^(c)_c >= (1 - psi)|n^(c)|_1 for c = 1, 2, 3. (So the normal cone at x
contains, for each axis, a vector within psi, in the relative l1 sense, of the axis direction pointing out of Q at v.)
A psi-fat point is psi'-fat for every psi' >= psi.

**Lemma IV.5.2 (fat points).** (a) *Uniqueness.* For every psi < 1/2 and every vertex v there is at most one psi-fat
point at v. (This part holds for every convex body.)
(b) *Location.* If x is 0.45-fat at v, then |x - v|_inf <= delta/0.55 <= 2 delta, and every n in N(x) satisfies
v_c n_c >= -0.51 delta |n|_1 for c = 1, 2, 3.

*Proof.* By a symmetry, v = (1, 1, 1).
(a) Let x != y be psi-fat at v and u = y - x != 0. Let n = n^(c) be a vector at x as in Definition IV.5.1. Since y is
in K, n.u = n.y - h_K(n) <= 0. Also sum_{j != c} |n_j| = |n|_1 - |n_c| <= |n|_1 - n_c <= psi |n|_1, so
  n_c u_c <= -sum_{j != c} n_j u_j <= psi |n|_1 |u|_inf.
As n_c >= (1 - psi)|n|_1 > 0: if u_c > 0, then (1 - psi)|n|_1 u_c <= n_c u_c, so u_c <= (psi/(1 - psi))|u|_inf; if
u_c <= 0 this holds trivially. The vectors at y, applied to -u = x - y, give -u_c <= (psi/(1 - psi))|u|_inf. So
|u_c| <= (psi/(1 - psi))|u|_inf for all c, i.e. |u|_inf <= (psi/(1 - psi))|u|_inf < |u|_inf, since psi < 1/2. A
contradiction.
(b) Apply Lemma IV.3.2 to n = n^(c): the c-th term gives n_c (1 - x_c) <= delta |n|_1 with n_c >= 0.55 |n|_1, so
1 - x_c <= delta/0.55. As x is in Q, 0 <= 1 - x_c <= delta/0.55 for every c. Now let n be in N(x) with n_c < 0. The
c-th term of Lemma IV.3.2 is |n_c|(1 + x_c) <= delta |n|_1 with 1 + x_c >= 2 - delta/0.55, so
|n_c| <= (delta/(2 - delta/0.55))|n|_1 <= 0.502 delta |n|_1 <= 0.51 delta |n|_1. []

**Notation.** q_v denotes the unique 0.45-fat point at v, when it exists.

**Lemma IV.5.3 (the merged direction lights all but two points).** Let p be in C(l, delta). Every x in U_l that p does
not light is 0.42-fat at v or at v'. Hence x = q_v or x = q_v'.

*Proof.* Write p = (-alpha, -beta, c). Since p does not light x, some n in N(x) \ {0} has p.n >= 0, i.e.
alpha n_1 + beta n_2 <= c n_3 <= |c| |n|_1. As x is in R_l, Lemma IV.3.2 gives n_1, n_2 >= -(2/3) delta |n|_1, so
n_1^- + n_2^- <= (4/3) delta |n|_1, and, since 1/10 <= alpha, beta <= 1,
  alpha n_1 + beta n_2 >= (1/10)(n_1^+ + n_2^+) - (n_1^- + n_2^-) >= (1/10)(n_1^+ + n_2^+) - (4/3) delta |n|_1.
Hence n_1^+ + n_2^+ <= 10 (|c| + (4/3) delta)|n|_1, and with |c| <= 9 delta,
  |n_1| + |n_2| <= (10 (9 + 4/3) + 4/3) delta |n|_1 = (314/3) delta |n|_1 <= 0.42 |n|_1
(at delta = 1/250, (314/3) delta = 0.4187). So |n_3| >= 0.58 |n|_1. By Lemma IV.4.2, N(x) also contains n^(1), n^(2)
with n^(i)_i >= 0.8 |n^(i)|_1 >= 0.58 |n^(i)|_1. If n_3 > 0, then n^(1), n^(2), n^(3) = n show that x is 0.42-fat at
v = (1, 1, 1); if n_3 < 0, then v'_3 n_3 = -n_3 >= 0.58 |n|_1 and x is 0.42-fat at v' = (1, 1, -1). A 0.42-fat point
is 0.45-fat, so x = q_v or x = q_v' by Lemma IV.5.2(a). []

---------------------------------------------------------------------------------------------------

## IV.6 A corner without a fat point

**Lemma IV.6.1.** If some vertex of Q has no 0.45-fat point, then I(K) <= 7.

*Proof.* Let v be such a vertex and l an edge of Q at v. Choose the local coordinates of l so that v = (1, 1, 1) (a
reflection x_3 -> -x_3 exchanges the two ends of l). By Lemma IV.4.1 the six side directions light bd K \ U_l, so it
suffices to find p in C(l, delta) lighting U_l.
*If q_v' does not exist either,* take any p in C(l, delta): by Lemma IV.5.3, every point of U_l unlit by p is q_v or
q_v', and neither exists.
*If q_v' exists,* take p = (-1, -1, c) with c = 9 delta; p is in C(l, delta). Let n be in N(q_v') \ {0}. By Lemma
IV.5.2(b) at v' = (1, 1, -1): n_1^-, n_2^- <= 0.51 delta |n|_1 and n_3^+ <= 0.51 delta |n|_1. Hence
  -n_1 - n_2 = -(|n_1| + |n_2|) + 2(n_1^- + n_2^-) <= -(|n_1| + |n_2|) + 2.04 delta |n|_1,
  c n_3 = -c |n_3| + 2c n_3^+ <= -c |n_3| + 1.02 c delta |n|_1,
and, as c <= 1,
  p.n <= -c |n|_1 + (2.04 + 1.02 c) delta |n|_1 = delta |n|_1 (-9 + 2.04 + 9.18 delta) < 0
(at delta = 1/250 the bracket is -6.92). So p lights q_v'. By Lemma IV.5.3 every point of U_l unlit by p is q_v or
q_v'; q_v does not exist and q_v' is lit. So p lights U_l, and the six side directions with p illuminate K. []

---------------------------------------------------------------------------------------------------

## IV.7 The polytope of fat points, and the transfer from P to K

From now until Section IV.10, assume that q_u exists for all eight vertices u of Q, and let P = conv{q_u}. By Lemma
IV.5.2(b), |q_u - u|_inf <= 2 delta. The first lemma uses only this inequality.

**Lemma IV.7.1.** Let q_u (u in {+-1}^3) be points with |q_u - u|_inf <= 2 delta, delta <= 1/250, and
P = conv{q_u}. Then:
(i) (1 - 2 delta) Q is contained in P; in particular P is a 3-polytope;
(ii) each q_u is a vertex of P, and the q_u are distinct;
(iii) no three of the q_u are collinear.

*Proof.* (i) For n in R^3 let u have u_c = sgn n_c (either sign if n_c = 0). Then h_P(n) >= n.q_u >= n.u - 2 delta
|n|_1 = (1 - 2 delta)|n|_1 = h_{(1-2 delta)Q}(n).
(ii) u.q_u >= 3 - 6 delta, while for w != u, u.q_w <= u.w + 6 delta <= 1 + 6 delta < 3 - 6 delta. So q_u is the unique
maximiser of u.x over the q's, hence a vertex of P, and the q's are distinct.
(iii) For distinct a, b, c in {+-1}^3, the vectors b - a and c - a have entries in {0, +-2}, so every entry of
(b - a) x (c - a) is a 2 x 2 determinant lying in 4Z, and one entry is non-zero because no three vertices of a cube are
collinear. For vectors x, y in R^2, |det(x, y)| <= 2 |x|_inf |y|_inf. Replacing b - a and c - a by q_b - q_a and
q_c - q_a changes each vector by at most 4 delta in every coordinate, and changes each 2 x 2 determinant by at most
2(4 delta)(2) + 2(2)(4 delta) + 2(4 delta)^2 = 32 delta + 32 delta^2 <= 0.129 < 4. So the cross product of
q_b - q_a and q_c - q_a has a non-zero entry. []

**Lemma IV.7.2 (transfer).** Suppose that for some edge l a direction p in C(l, delta) lights q_v and q_v' as boundary
points of P, i.e. p.n < 0 for every n in (N_P(q_v) u N_P(q_v')) \ {0}. Then I(K) <= 7.

*Proof.* For q in P n bd K, N_K(q) is contained in N_P(q): if n is in N_K(q), then n.q = h_K(n) >= h_P(n) >= n.q, so
n.q = h_P(n). The q_u are in bd K (Definition IV.5.1) and in P. So p.n < 0 for every non-zero n in N_K(q_v) or
N_K(q_v'), i.e. p lights q_v and q_v' in K. By Lemma IV.5.3 every point of U_l unlit by p is q_v or q_v', so p lights
U_l, and with Lemma IV.4.1 the seven directions illuminate K. []

---------------------------------------------------------------------------------------------------

## IV.8 The stability step

This section proves the following explicit stability form, for eight points, of the Danzer-Grunbaum characterisation
of parallelepipeds by antipodality [DG62] (Part I, Theorem 3.1).

**Proposition IV.8.1.** Let q_u (u in {+-1}^3) satisfy |q_u - u|_inf <= 2 delta with delta <= 1/250, and let
P = conv{q_u}. If P is not a parallelepiped, then for some edge l = [v, v'] of Q and some c with
|c| < 4 delta/(1 - 4 delta) <= 4.07 delta, the direction p = (-1, -1, c) (local coordinates of l) satisfies p.n < 0 for
every n in (N_P(q_v) u N_P(q_v')) \ {0}. In particular p is in C(l, delta).

Throughout this section the hypotheses of Proposition IV.8.1 hold, and P is a 3-polytope with vertex set {q_u} (Lemma
IV.7.1). For a coordinate k and sigma in {+-1}, the *face set* Phi(k, sigma) = {q_u : u_k = sigma} consists of the four
points belonging to the face {x_k = sigma} of Q. The hypotheses are invariant under the symmetries g of Q, with the
relabelling q'_u = g(q_{g^{-1} u}); we use this freely.

### IV.8.1 The combinatorics of P

**Lemma IV.8.2 (facets come from faces).** Every facet of P has all its vertices in one face set Phi(k, sigma).

*Proof.* *Step 1.* Let a, b, c be distinct vertices of Q that do not lie on a common facet of Q. Put
D(x) = det(b - a, c - a, x - a) and D'(x) = det(q_b - q_a, q_c - q_a, x - q_a). Then:
* Q has vertices w_+ and w_- with D(w_+) > 0 > D(w_-). Otherwise all vertices of Q lie on one closed side of the plane
  H_0 through a, b, c (which is a plane: a, b, c are not collinear), so H_0 supports Q, and H_0 n Q is a face of Q
  containing three non-collinear vertices, i.e. a facet containing a, b, c; a contradiction.
* D(w) is an integer multiple of 8 for every vertex w, since b - a, c - a, w - a have entries in {0, +-2}. Hence
  D(w_+) >= 8 and D(w_-) <= -8.
* |D'(q_w) - D(w)| <= 1.006 for every vertex w. Indeed, D'(q_w) = det(X + dX, Y + dY, Z + dZ) with X = b - a,
  Y = c - a, Z = w - a and |dX|_inf, |dY|_inf, |dZ|_inf <= 4 delta. With Euclidean norms |X|, |Y|, |Z| <= 2 sqrt3 =: r
  and |dX|, |dY|, |dZ| <= 4 sqrt3 delta, the multilinear expansion of the determinant and Hadamard's inequality
  |det(x, y, z)| <= |x||y||z| give
    |D'(q_w) - D(w)| <= (r + 4 sqrt3 delta)^3 - r^3 = 24 sqrt3 ((1 + 2 delta)^3 - 1) <= 1.0057
  for delta <= 1/250.
So D'(q_{w+}) >= 8 - 1.006 > 0 > -8 + 1.006 >= D'(q_{w-}): the plane through q_a, q_b, q_c (a plane, since D' is not
identically zero) has points of P strictly on both sides, and is not a supporting plane of P.
*Step 2.* Let F be a facet of P with plane H. Its vertices are q's (Lemma IV.7.1(ii)), at least three of them, and no
three are collinear (Lemma IV.7.1(iii)). By Step 1, every three vertices q_a, q_b, q_c of F have a, b, c on a common
facet of Q. Fix three of them, lying on the face Phi = Phi(k, sigma) (the common facet of three vertices of a cube is
unique, since two facets share at most two vertices). Let q_d be any further vertex of F. The triples {a, b, d},
{a, c, d}, {b, c, d} each lie in a facet of Q. If d were not in Phi, each of these facets would differ from the
facet of Phi and share with it two of a, b, c; two facets of Q sharing two vertices meet in an edge, so a-b, a-c and
b-c would all be edges of Q, a triangle in the edge graph of the cube, which is bipartite. So d is in Phi. []

**Lemma IV.8.3 (top facets).** Write the points of the face set Phi(3, +1) as T_s = q_(s, +1) = (X_s, z_s),
s in {+-1}^2, X_s in R^2, and the points of Phi(3, -1) as B_s = q_(s, -1). Call a facet of P a *top facet* if its
vertices lie in Phi(3, +1).
(a) *Normals.* The plane through any three of the T_s has a normal (a, 1) with a in R^2,
  |a_1|, |a_2| <= 2 delta/(1 - 4 delta) <= 2.033 delta  and  |a_1| + |a_2| <= 4 delta/(1 - 4 delta) <= 4.066 delta,
and all four B_s lie strictly on the side (a, 1).x < h of this plane {(a, 1).x = h}.
(b) *Structure.* There is a number Delta such that: if Delta = 0, the four T_s are coplanar and conv{T_s} is the only
top facet; if Delta > 0, the top facets are the two triangles Delta_1 = conv{T_++, T_+-, T_--} and
Delta_2 = conv{T_++, T_-+, T_--} (a fold along the diagonal T_++ T_--); if Delta < 0, they are
conv{T_++, T_+-, T_-+} and conv{T_+-, T_--, T_-+} (a fold along T_+- T_-+). In the folded cases the omitted point of
each triangle lies strictly below its plane, i.e. strictly on the side (a, 1).x < h.
(c) The same holds for every face set, with the coordinates permuted and signs changed: a facet with vertices in
Phi(k, sigma) has an outer normal n with sigma n_k > 0 and |n_j| <= (2 delta/(1 - 4 delta)) |n_k| for j != k.

*Proof.* (a) Among any three of the four points s, there is one, s, whose two neighbours s', s'' in the square
{+-1}^2 are the other two; say s' differs from s in coordinate 2 and s'' in coordinate 1. Let n = (n_1, n_2, n_3) != 0
be orthogonal to U = T_s - T_s'' and W = T_s - T_s'. U is within 4 delta (in every coordinate) of (+-2, 0, 0) and W of
(0, +-2, 0). Write A = |n_1|, B = |n_2|, C = |n_3|, m = 2 - 4 delta and e = 4 delta. From n.U = 0, m A <= e(B + C); from
n.W = 0, m B <= e(A + C). Substituting the second into the first,
  A (1 - e^2/m^2) <= (e C/m)(1 + e/m),  so  A <= e C/(m - e) = 4 delta C/(2 - 8 delta) = (2 delta/(1 - 4 delta)) C,
and the same for B. If C = 0 then A = B = 0, which is impossible, so C > 0 and the bounds on a = (n_1, n_2)/n_3 follow
once we show n_3 can be taken positive, i.e. that the B's lie on the side where (n/n_3).x is smaller. Put n = (a, 1)
(dividing by n_3) and h = (a, 1).T_s, the common value of (a, 1).T at the three points T on the plane. Then
  h >= -|a|_1 (1 + 2 delta) + (1 - 2 delta),   (a, 1).B_u <= |a|_1 (1 + 2 delta) + (-1 + 2 delta),
since |X|_inf <= 1 + 2 delta and z >= 1 - 2 delta for top points, z <= -1 + 2 delta for bottom points. So
h - (a, 1).B_u >= 2 - 4 delta - 2(1 + 2 delta) |a|_1 >= 2 - 0.016 - 2(1.008)(0.01627) > 1.95 > 0.
(b) *An affine dependence.* The segments [X_++, X_--] and [X_+-, X_-+] cross. Indeed, put
phi(X) = det(X_-- - X_++, X - X_++); for the exact square, phi((1, -1)) = 4 and phi((-1, 1)) = -4, and the
perturbation bound of Lemma IV.7.1(iii) (vectors with entries of size <= 2 moved by <= 4 delta) changes these values
by at most 32 delta + 32 delta^2 < 4; so the line through X_++, X_-- strictly separates X_+- and X_-+, and in the same
way the line through X_+-, X_-+ strictly separates X_++ and X_--. Then the line through X_+-, X_-+ meets the segment
[X_++, X_--] in a point Y of its relative interior, the line through X_++, X_-- meets [X_+-, X_-+] in a point Y' of its
relative interior, and Y = Y' since the two lines are distinct and not parallel. Writing
Y = (1 - mu) X_++ + mu X_-- = (1 - nu) X_+- + nu X_-+ with mu, nu in (0, 1) gives numbers lambda_s with
  sum_s lambda_s X_s = 0,  sum_s lambda_s = 0,  lambda_++, lambda_-- > 0 > lambda_+-, lambda_-+,
namely lambda_++ = 1 - mu, lambda_-- = mu, lambda_+- = -(1 - nu), lambda_-+ = -nu. Every affine function g on R^2
satisfies sum_s lambda_s g(X_s) = 0.
*Heights.* Put Delta = sum_s lambda_s z_s. For t in {+-1}^2 let g_t be the affine function whose graph z = g_t(X) is
the plane Pi_t through the three points T_s, s != t (by (a) this plane is a graph over the X-plane). Then
0 = sum_s lambda_s g_t(X_s) = Delta - lambda_t z_t + lambda_t g_t(X_t), so
  z_t - g_t(X_t) = Delta/lambda_t.
In the notation of (a), (a, 1).T_t - h = z_t - g_t(X_t); so T_t lies strictly below Pi_t if Delta/lambda_t < 0, on it
if Delta = 0, and strictly above if Delta/lambda_t > 0.
*Facets.* By Lemma IV.8.2 a top facet contains at least three of the T's, so its plane is one of the Pi_t. By (a) all
B's lie strictly below every Pi_t. So Pi_t is the plane of a facet exactly when T_t is on or below it, and then the
facet is the convex hull of the T's on Pi_t. If Delta = 0, all four T's lie on one plane, which is then the only top
facet plane, with facet conv{T_s}. If Delta > 0, T_t is strictly below Pi_t exactly for t = +- and t = -+ (where
lambda_t < 0) and strictly above for t = ++ and t = --; the top facets are the triangles omitting T_+- and omitting
T_-+, i.e. Delta_2 and Delta_1. If Delta < 0, the roles are exchanged.
(c) Apply (a) and (b) after a symmetry of Q taking the face {x_k = sigma} to {x_3 = 1}. []

**Notation.** Every top facet has an outer normal of the form (a, 1) (by (a), with the sign fixed by the bottom points),
and every bottom facet, by the reflection x_3 -> -x_3, one of the form (b, -1); a and b satisfy the bounds of (a). For s
in {+-1}^2 let G_T(s) be the set of the a of the top facets containing T_s, and G_B(s) the set of the b of the bottom
facets containing B_s. By Lemma IV.8.3(b), each has one or two elements.

### IV.8.2 The merge test at one edge

**Lemma IV.8.4.** Fix the axis 3 and s in {+-1}^2; let l be the edge of Q with ends v = (s, +1), v' = (s, -1). Put
  phi(s) = min_{a in G_T(s)} a.s + min_{b in G_B(s)} b.s.
If phi(s) > 0, then every c with -min_{G_B(s)} b.s < c < min_{G_T(s)} a.s satisfies |c| < 4 delta/(1 - 4 delta), and
the direction p = (-s_1, -s_2, c) (that is, (-1, -1, c) in the local coordinates (s_1 x_1, s_2 x_2, x_3) of l) has
p.n < 0 for every n in (N_P(T_s) u N_P(B_s)) \ {0}.

*Proof.* N_P(T_s) is the cone generated by the outer normals of the facets of P containing the vertex T_s, and p.n < 0
for every non-zero n in this cone if and only if p.n < 0 for each generator (a non-zero element of the cone is a
non-negative combination of generators with some positive coefficient). By Lemma IV.8.2 the facets at T_s = q_(s, 1)
have their vertices in Phi(1, s_1), Phi(2, s_2) or Phi(3, 1).
* A facet from Phi(1, s_1) has, by Lemma IV.8.3(c), a normal s_1 (1, b_2, b_3) with |b_2|, |b_3| <= 2.033 delta, and
  p.(s_1 (1, b_2, b_3)) = -1 - s_1 s_2 b_2 + s_1 c b_3 <= -1 + 2.033 delta (1 + |c|) < 0 for |c| <= 1. The same holds
  for facets from Phi(2, s_2). The facets at B_s from Phi(1, s_1), Phi(2, s_2) are treated identically.
* For a top facet at T_s: p.(a, 1) = -a.s + c < 0 if and only if c < a.s.
* For a bottom facet at B_s: p.(b, -1) = -b.s - c < 0 if and only if c > -b.s.
So p lights both vertices (in the sense stated) if and only if -min_{G_B(s)} b.s < c < min_{G_T(s)} a.s, and such c
exist if and only if phi(s) > 0. Both ends of the interval have absolute value at most |a|_1, |b|_1 <=
4 delta/(1 - 4 delta) (Lemma IV.8.3(a)), so |c| < 4.07 delta <= 9 delta, and in particular |c| <= 1. []

### IV.8.3 The sum identity

Put S_T = sum_s min_{a in G_T(s)} a.s and S_B = sum_s min_{b in G_B(s)} b.s, so that

  sum_s phi(s) = S_T + S_B.                                                        (IV.8.1)

**Lemma IV.8.5.** S_T >= 0, with equality if and only if the four T_s are coplanar. The same holds for S_B and the B_s.

*Proof.* *Planar top* (Delta = 0). There is one top facet, with normal (a, 1), and G_T(s) = {a} for every s; so
S_T = a.(sum_s s) = 0.
*Fold along T_++ T_-- (Delta > 0).* Let (a_1, 1) and (a_2, 1) be the normals of Delta_1 (which contains T_+-) and
Delta_2 (which contains T_-+), and D = a_2 - a_1. D != 0, since T_-+ lies on the plane of Delta_2 and strictly below
that of Delta_1 (Lemma IV.8.3(b)). By Lemma IV.8.3(b), G_T(++) = G_T(--) = {a_1, a_2}, G_T(+-) = {a_1} and
G_T(-+) = {a_2}. Write 1 = (1, 1) and x = D.1 = D_1 + D_2. Then
* s = ++ and s = -- contribute (a_1.1 + min(0, x)) + (-a_1.1 + min(0, -x)) = -|x|;
* s = +- and s = -+ contribute a_1.(1, -1) + a_2.(-1, 1) = D.(-1, 1) = D_2 - D_1.
So S_T = (D_2 - D_1) - |D_1 + D_2| = min(-2 D_1, 2 D_2), which is > 0 if and only if D_1 < 0 < D_2.
*Signs.* The plane of Delta_i is z = h_i - a_i.X (i = 1, 2).
* Both planes contain T_++ and T_--, so z_-- - z_++ = -a_i.(X_-- - X_++) for i = 1, 2, i.e. D.g = 0 with
  g = X_-- - X_++. Both coordinates of g lie in [-2 - 4 delta, -2 + 4 delta], so g != 0 and D = mu J g for some real mu,
  where J(y_1, y_2) = (-y_2, y_1). Thus D_1 = -mu g_2 and D_2 = mu g_1.
* T_+- lies on the plane of Delta_1 and strictly below that of Delta_2 (Lemma IV.8.3(b)): z_+- = h_1 - a_1.X_+- <
  h_2 - a_2.X_+-. Since also h_1 - a_1.X_++ = h_2 - a_2.X_++ = z_++, subtracting gives D.e < 0, where
  e = X_+- - X_++ has |e_1| <= 4 delta and e_2 in [-2 - 4 delta, -2 + 4 delta].
* (J g).e = -g_2 e_1 + g_1 e_2 >= (2 - 4 delta)^2 - (2 + 4 delta)(4 delta) = 4 - 24 delta >= 3.9 > 0 (g_1 e_2 is a
  product of two numbers <= -(2 - 4 delta)). Since D.e = mu (J g).e < 0, mu < 0.
* So D_1 = -mu g_2 < 0 and D_2 = mu g_1 > 0 (as g_1, g_2 < 0), and S_T > 0.
*Fold along T_+- T_-+ (Delta < 0).* Let R be the reflection x_1 -> -x_1, and consider the reflected configuration
q'_u = R q_(R u). It satisfies the hypotheses of Proposition IV.8.1, its top points are T'_s = R T_(Rs) (with
R(s_1, s_2) = (-s_1, s_2)), and its fold diagonal is R of {T_+-, T_-+}, which is {T'_--, T'_++}: a fold of the type just
treated. A top facet of the original with normal (a, 1) corresponds to one of the reflected configuration with normal
(Ra, 1), so G'_T(s) = R G_T(Rs), and (Ra).s = a.(Rs). Hence
  S'_T = sum_s min_{a in G_T(Rs)} a.(Rs) = sum_s min_{a in G_T(s)} a.s = S_T,
and S'_T > 0 by the previous case. (Directly: with D' the difference of the two normals, S_T = min(-2 D'_1, -2 D'_2).)
*Bottom.* The reflection x_3 -> -x_3 maps the configuration to one satisfying the hypotheses, maps the bottom points to
top points, and maps a bottom facet normal (b, -1) to the top facet normal (b, 1) with the same b. So S_B is the S_T of
the reflected configuration, and the claim for S_B follows. []

### IV.8.4 Proof of Proposition IV.8.1

Suppose that for no edge of Q the conclusion holds. Take the four edges parallel to e_3. By Lemma IV.8.4, phi(s) <= 0 for
every s, so S_T + S_B <= 0 by (IV.8.1). By Lemma IV.8.5, S_T = S_B = 0, and the top points and the bottom points are each
coplanar. Then G_T(s) = {a} and G_B(s) = {b} for all s, and phi(s) = W.s with W = a + b. Now sum_s W.s = 0 and every
term is <= 0, so W.s = 0 for every s; taking s = (1, 1) and (1, -1) gives W = 0, i.e. b = -a. So the top facet
conv Phi(3, 1) and the bottom facet conv Phi(3, -1) have normals (a, 1) and -(a, 1): they lie in parallel planes.

Applying this to the three axes (after symmetries of Q), each face set spans a quadrilateral facet, and opposite ones
are parallel. These six are all the facets of P: by Lemma IV.8.2 a facet has its vertices in some face set, so its
plane contains at least three of its four points and is the plane of that quadrilateral. Thus P is the intersection of
three slabs {x : |n_k.x - c_k| <= r_k}, k = 1, 2, 3, whose normals n_k are within 2.033 delta of e_k in each coordinate
(after scaling, Lemma IV.8.3(c)) and hence linearly independent. The map x -> ((n_k.x - c_k)/r_k)_k is an invertible
affine map taking P onto Q, so P is a parallelepiped. This contradicts the hypothesis. Hence some edge l admits the
direction p of Lemma IV.8.4, which is (-1, -1, c) in the local coordinates of l, |c| < 4.07 delta. (For edges parallel
to e_1 or e_2 apply Lemma IV.8.4 after a permutation of coordinates.) []

---------------------------------------------------------------------------------------------------

## IV.9 The case P a parallelepiped and K != P

**Lemma IV.9.1.** If P is a parallelepiped, there are z_0 in R^3 and an invertible linear map M with q_u = z_0 + M u
for all u in {+-1}^3. In particular P = z_0 + M Q, and for each axis k the vector q_u - q_{u'} is the same for all
pairs u, u' differing only in coordinate k with u_k = 1.

*Proof.* Write P = A(Q) with A affine and invertible. The facets of P are the images of the facets of Q, and by Lemma
IV.8.2 (each facet of a parallelepiped has four vertices) they are the six sets conv Phi(k, sigma). So the bijection
pi(u) = A^{-1}(q_u) of {+-1}^3 maps the six sets {u : u_k = sigma} onto the six sets {w : w_j = tau}. It maps the
complementary pair {u_k = 1}, {u_k = -1} to a complementary pair {w_j = eta}, {w_j = -eta}; so pi(u)_j = eta u_k, with
j = j(k) and eta = eta_k, and k -> j(k) is injective because the six image sets are distinct. So pi is a signed
permutation, a linear map, and q_u = A(pi(u)) is affine in u: q_u = z_0 + M u with M = (linear part of A) pi. []

**Lemma IV.9.2.** If P is a parallelepiped and K != P, then for some edge l of Q a direction p in C(l, delta) lights
q_v and q_v' in K. Hence I(K) <= 7.

*Proof.* Write q_u = z_0 + M u (Lemma IV.9.1); P = {z_0 + M y : y in Q}.
*Step 1.* As P is contained in K and K != P, some z in K is not in P; P is the intersection of the closed half-spaces of
its six facets, so z violates one of them. After a symmetry of Q, it is the facet F = conv Phi(3, 1) = {z_0 + M y :
y in Q, y_3 = 1}, with outer normal n_F and h = h_P(n_F): n_F.z > h. Let E = 2 M e_3 = q_(s, 1) - q_(s, -1) (the same
for all s). Then n_F.E > 0, since q_(s, -1) is a point of P not on F.
*Step 2.* For x in relint F there is gamma_0 > 0 such that x + gamma E is in int K for 0 < gamma < gamma_0. Indeed,
Pi = conv(F u {z}) is contained in K. For a point y near x + gamma E put
  t(y) = (n_F.y - h)/(n_F.z - h),   f(y) = (y - t(y) z)/(1 - t(y)).
These are continuous where t < 1, n_F.f(y) = h (so f(y) is in aff F), and y = (1 - t(y)) f(y) + t(y) z. At
y = x + gamma E, t = gamma n_F.E/(n_F.z - h) > 0, and f -> x as gamma -> 0. Choose gamma_0 such that, for
0 < gamma < gamma_0, t(x + gamma E) is in (0, 1) and f(x + gamma E) is in relint F. By continuity the same holds for all
y in a neighbourhood of x + gamma E, and every such y lies in Pi. So x + gamma E is in int Pi, contained in int K.
*Step 3.* Fix s in {+-1}^2 and let l be the edge of Q with ends v = (s, 1), v' = (s, -1). Put T = q_v, B = q_v' = T - E,
let c_F = z_0 + M e_3 be the centre of F and c_F' = c_F - E = z_0 - M e_3 the centre of the opposite facet F'. For
gamma > 0 put
  tau = (1/2)(c_F - T) + gamma E.
Then T + tau = (1/2)(T + c_F) + gamma E. The midpoint (1/2)(T + c_F) = z_0 + M(s/2, 1) is in relint F, so by Step 2,
T + tau is in int K for small gamma > 0. And B + tau = (1/2)(B + c_F') + gamma E, because
B + (1/2)(c_F - T) = (1/2)(2B + c_F - T) and 2B - T = B - E, c_F - E = c_F'. In the coordinates y,
B + tau = z_0 + M(s/2, -1 + 2 gamma), which lies in int P, contained in int K, for 0 < gamma < 1. So
T + 1 tau and B + 1 tau are in int K: tau lights T and B (Part I, Definition 2.1).
*Step 4: tau is in C(l, delta) for small gamma.* Work in the local coordinates of l, in which v = (1, 1, 1). By Lemma
IV.5.2(b) and K in Q, each top point q_(t, 1) lies within 2 delta of (t, 1) with third coordinate in [1 - 2 delta, 1].
So T_1, T_2 are in [1 - 2 delta, 1], (c_F)_1, (c_F)_2 (averages over the four top points of coordinates
+-1 + O(2 delta)) are in [-2 delta, 2 delta], and (c_F)_3, T_3 are in [1 - 2 delta, 1]. Hence the vector
tau_0 = (1/2)(c_F - T) satisfies
  (tau_0)_1, (tau_0)_2 in [-1/2 - 2 delta, -1/2 + 2 delta],   |(tau_0)_3| <= delta.
Scaling tau_0 so that max(alpha, beta) = 1 gives min(alpha, beta) >= (1 - 4 delta)/(1 + 4 delta) >= 0.968 > 1/10 and
|c| <= delta/(1/2 - 2 delta) = 2 delta/(1 - 4 delta) <= 2.033 delta < 9 delta. These inequalities are strict, and the
normalised coordinates of tau = tau_0 + gamma E depend continuously on gamma; so tau is in C(l, delta) for all small
gamma > 0. Choose gamma so small that Steps 3 and 4 both hold.
*Conclusion.* By Lemma IV.5.3, every point of U_l not lit by tau is q_v or q_v', and both are lit by tau. With Lemma
IV.4.1, the six side directions of l and tau illuminate K. []

(The direction tau depends on K through z and gamma; it is not in general of the form (-1, -1, c).)

---------------------------------------------------------------------------------------------------

## IV.10 Assembly, and the constants

*Proof of Theorem IV.1.2.* By Lemma IV.3.1, after an affine map (1 - delta) Q is contained in K and K in Q, with
delta <= 1/250 (and delta > 0, as K != Q). If some vertex of Q has no 0.45-fat point, Lemma IV.6.1 gives I(K) <= 7.
Otherwise all eight points q_u exist, |q_u - u|_inf <= 2 delta (Lemma IV.5.2(b)), and P = conv{q_u} is contained in K.
If P is not a parallelepiped, Proposition IV.8.1 gives an edge l and p = (-1, -1, c) in C(l, delta) lighting q_v and
q_v' as vertices of P, and Lemma IV.7.2 gives I(K) <= 7. If P is a parallelepiped, then K != P because K is not a
parallelepiped, and Lemma IV.9.2 gives I(K) <= 7. In each case the seven directions are the six side directions of an
edge l and one direction of C(l, delta). []

*The constants.* Every inequality used, evaluated at the extreme values delta = 1/250, theta = 1/10. Each left side is
monotone in delta in the direction that makes delta = 1/250 the worst case. (All values were checked in exact rational
arithmetic, except the one involving sqrt3, checked in floating point with a wide margin.)

| step | inequality | value at delta = 1/250 |
|---|---|---|
| Lemma IV.3.1 | d(K - K) < 1 + 1/499, and 2 eta/(1 + eta) <= 1/250 for eta <= 1/499 | equality at eta = 1/499 |
| Lemma IV.3.3 | 1 - 12 delta > 0 | 0.952 |
| Lemma IV.4.1 | theta (1 - 12 delta) - 4 delta (1 - theta) > 0 | 0.0952 - 0.0144 = 0.0808 |
| Lemma IV.4.2 | 6 delta < 1; (16/3) delta <= theta | 0.024; 0.0213 <= 0.1 |
| Lemma IV.5.2 | psi = 0.45 < 1/2; delta/0.55 <= 2 delta; 1/(2 - delta/0.55) <= 0.51 | 0.5018 |
| Lemma IV.5.3 (binding) | (314/3) delta <= 0.42 < 0.45; 1 - 2 theta = 0.8 >= 0.58 | 0.4187 |
| Lemma IV.6.1 | -9 + 2.04 + 9.18 delta < 0 (c = 9 delta <= 1) | -6.92 |
| Lemma IV.7.1 | 3 - 6 delta > 1 + 6 delta; 32 delta + 32 delta^2 < 4 | 2.976 > 1.024; 0.129 |
| Lemma IV.8.2 (written-out bound) | 24 sqrt3 ((1 + 2 delta)^3 - 1) < 8 | 1.0057 |
| Lemma IV.8.3(a) (written-out bound) | |a_i| <= 2 delta/(1 - 4 delta); |a|_1 <= 4 delta/(1 - 4 delta) | 2.0325 delta; 4.0650 delta |
| Lemma IV.8.3(a) | 2 - 4 delta - 2 (1 + 2 delta) |a|_1 > 0 | 1.951 |
| Lemma IV.8.4 | 1 - 2.033 delta (1 + |c|) > 0 for |c| <= 1; 4.07 delta <= 9 delta | 0.984 |
| Lemma IV.8.5 | 4 - 24 delta > 0 | 3.904 |
| Lemma IV.9.2 | (1 - 4 delta)/(1 + 4 delta) >= 1/10; 2 delta/(1 - 4 delta) <= 9 delta | 0.9685; 2.0325 delta |

The binding constraint is Lemma IV.5.3: its factor 314/3 = 10 (9 + 4/3) + 4/3 comes from the lower bound 1/10 on
min(alpha, beta) in the class C and from the range |c| <= 9 delta, which is needed by Lemma IV.6.1. All other
constraints hold with a large margin. The constant 1/500 has not been optimised.

---------------------------------------------------------------------------------------------------

## IV.11 Verification (evidence, not proof)

The following computations were made by the independent referee pass, with its own code in exact rational arithmetic.
They test **polytopes only**; the theorem concerns all convex bodies, and the non-polytope case rests on the proofs
alone. The parameter delta below is the normalised parameter of Section IV.3 (the theorem's range is delta <= 1/250).

*Exact illumination number.* The referee computed I(K) exactly for polytopes. Its routine agreed with an independent
exact routine on 10,065 of 10,065 random near-cube polytopes, and returned 8, 6 and 4 for the cube, the octahedron and
the tetrahedron.

*Survey.* 26,353 polytopes (a main run of 24,937 and a test run of 1,416) in 14 families: corner cuts, edge bevels,
roofs and bulges, eight-point jitter, height folds, tilted planar faces, exact parallelepipeds, parallelepipeds with one
point moved, parallelepipeds with an apex beyond a facet, diagonal pulls, rounded cubes (up to 96 points), pyramids on
the faces of (1 - t)Q, random near-corner points, and sheared-then-jittered parallelepipeds, with size parameter t
from 1/100000 to 1/10. For each body the referee checked exactly: Lemmas IV.4.1, IV.4.2, IV.5.2(a) (at psi = 0.49) and
IV.5.2(b); Lemma IV.5.3 at seven extreme directions of the class (including min(alpha, beta) = 1/10 and c = +-9 delta);
the direction of Lemma IV.6.1 on all three edges at a corner without fat point; in Section IV.8, the facet structure of
Lemma IV.8.2, the equivalence "S_T = 0 if and only if the top is planar", the implication "phi(s) > 0 gives a merge" in
P and in K, and |c| <= 4.1 delta; in Lemma IV.9.2, the explicit tau for every violated facet and every top vertex,
its membership in the class and its lighting of U_l; the merge by a class direction at all twelve edges; the exact
I(K); and the removal of each of the seven directions. Results of the main run, by delta:

| delta | bodies | parallelepipeds (all with I = 8 and no merging edge) | failures of a lemma or of the scheme |
|---|---|---|---|
| <= 1/500 | 11,841 | 712 | 0 |
| (1/500, 1/250] | 2,527 | 129 | 0 |
| (1/250, 1/100] | 3,114 | 376 | Lemma IV.5.3 only (12) |
| (1/100, 1/50] | 2,212 | 177 | Lemma IV.5.3 only (108) |
| (1/50, 1/20] | 2,222 | 186 | Lemma IV.5.3 (214); the normal bound of Lemma IV.5.2(b) (2) |
| > 1/20 | 3,021 | 495 | Lemmas IV.4.1, IV.4.2, IV.5.3, IV.8 in K, IV.9.2; the scheme fails on 14 non-parallelepipeds, whose exact I is still <= 7 |

* In the theorem's range (delta <= 1/250): 14,368 bodies, 0 failures. The cases of the proof occurred as follows:
  Proposition IV.8.1 7,657; Lemma IV.6.1 3,278; Lemma IV.9.2 2,592 (18,576 trials of tau, all successful); K = P a
  parallelepiped 841, all with I = 8.
* No non-parallelepiped had I = 8 in any bin.
* Removal control: whenever the exact I(K) was 7, none of the seven directions could be dropped.

*Adversarial climb.* 289 hill-climbs, 43,250 evaluated bodies, each the convex hull of eight points near the vertices
of a parallelepiped and at most one extra point, at radii from 1/100000 to 1/20, maximising the number of edges at which
no class direction merges. The largest number of failing edges for a non-parallelepiped was 9; 12 failing edges never
occurred for a non-parallelepiped. Lemma failures: 0.

*Where the scheme first fails.* Lemma IV.5.3 as written first fails between delta = 1/250 and delta = 1/100, close to
its proved range. The seven-direction scheme itself (some edge with a merging class direction) survived on every
non-parallelepiped up to delta = 1/20 and first failed above it. The proved constant is d_BM <= 1 + 1/500, i.e.
delta <= 1/250.

---------------------------------------------------------------------------------------------------

## IV.12 Open problems

1. **The best constant.** The largest delta_0 such that every non-parallelepiped with d_BM(K, cube) <= 1 + delta_0 in
   R^3 has I(K) <= 7 is not known. The proof gives 1/500 (normalised delta <= 1/250); in the computations of Section
   IV.11 the seven-direction scheme survived up to normalised delta = 1/20. Lemma IV.5.3 is the only binding step;
   restricting the class C to min(alpha, beta) >= 0.9 (the directions used in Sections IV.6, IV.8 and IV.9 can be
   chosen to satisfy this) would remove the factor 10 there, but the consequences for the other steps have not been
   worked out, and no larger constant is claimed.
2. **Higher dimensions with explicit constants.** For n >= 4 the theorem of [LT17] has a non-explicit delta(n). An
   explicit delta(n), or explicit directions, is open. The argument of Section IV.8 uses the structure of a folded
   quadrilateral (the four points of a face of the 3-cube) and does not extend verbatim.
3. **Bodies far from the cube.** For bodies outside the neighbourhood and outside the classes of Parts I-III, the
   equality case remains open. Part III, Conjecture 24.1 (SL-12) would settle it (Part III, Theorem 24.2); nothing is
   added to it here.

---------------------------------------------------------------------------------------------------

## IV.13 Checking and background

The statements and proofs were checked by one independent AI referee pass, which re-derived each step and wrote its own
exact-arithmetic code (Section IV.11); it found no error. Its remarks are applied here: two bounds previously left as
estimates are written out (Lemma IV.8.2: determinant perturbation <= 1.0057 < 8; Lemma IV.8.3(a): normal bound
2 delta/(1 - 4 delta) <= 2.033 delta); the binding step and the non-optimality of the constant are stated (Sections
IV.1.1, IV.10); the computations test polytopes only (Section IV.11). No human expert has read this part, and there is
no formal verification. Background facts used without proof: the normal cone of a polytope at a vertex is generated by
the normals of the facets containing it; a polytope is the intersection of the half-spaces of its facets; Hadamard's
inequality.

---------------------------------------------------------------------------------------------------

## References

[AHZ26] D. Aiger, S. Har-Peled, G. Zuzic, Hadwiger's covering conjecture in three dimensions, arXiv:2611.32334
(submitted 24 November 2026), math.MG. Used: Theorem 1.1 (I(K) <= 8), only in Section IV.1.3.

[DG62] L. Danzer, B. Grunbaum, Uber zwei Probleme bezuglich konvexer Korper von P. Erdos und von V. L. Klee, Math. Z.
79 (1962), 95-99. (to be verified: volume, pages, umlauts in title)

[LT17] G. Livshyts, K. Tikhomirov, Cube is a strict local maximizer for the illumination number, arXiv:1710.05070
(v1, submitted 13 October 2017), math.MG. The arXiv page lists no journal reference. (to be verified: journal version)

Part I: The equality case of Hadwiger's covering problem in R^3 for bodies with seven antipodal points (this draft).

Part II: Polytopes with at least four vertices of a circumscribed parallelepiped (this draft).

Part III: Shadow boundaries: certificates for seven directions (this draft).
