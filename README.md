# Equality case of Hadwiger's covering problem in R^3: bodies with seven antipodal points

**Status: AI-assisted; not yet read by a human expert; not peer reviewed.** Draft v0.4.1, 26 November 2026 (v0.4.1 adds a note to Part III: Conjecture 24.3 there is false). A working draft: it will be revised.

`NOTE.md` is a self-contained note. It builds on the theorem of Aiger, Har-Peled and Zuzic (arXiv:2611.32334) that
every convex body K in R^3 has illumination number I(K) <= 8, and studies the open equality case: is I(K) = 8 only for
parallelepipeds?

## What is proved

* **Theorem CORE (Theorem 4.5).** If K contains seven pairwise antipodal points, then I(K) = 7, unless K is a
  parallelepiped, where I(K) = 8. Equivalently: every convex body sandwiched between conv(X_s) and the cube
  (affinely) has I = 7 unless it is the cube.
* **Reduction (Theorem 4.7).** Given I <= 8, the equality case is equivalent to EQ7: every convex body with at most
  six pairwise antipodal points has I <= 7.
* **Theorem ESC (Theorem 5.3).** A sandwiched body plus one point outside the cube has I <= 6 (I <= 5 outside one
  residual configuration). A several-point version (Theorem 5.4, k-ESC) is included with a one-referee-pass label.
* **Theorem 8 (Theorem 6.1).** A polytope with at most eight vertices and I >= 7 has I pairwise antipodal vertices.
* **Reductions (Section 7).** For polytopes, HARD7 (I >= 7 implies seven antipodal points) is equivalent to a
  vertex-deletion statement GD7; HARD7 for polytopes plus an approximation statement AP_7 gives HARD7 for all bodies.
* Self-contained proofs of the known classification of 6-, 7- and 8-point antipodal sets in R^3 (Danzer-Grunbaum
  1962; Schurmann-Swanepoel 2006) are in Appendix A, credited as known.

## Part II (added in v0.2)

`PART2.md` proves **Theorem FOUR**: let K be a convex 3-polytope and P a parallelepiped containing K and touching it on
all six facets, with at least four vertices of P in K. Under one side condition (needed only when those vertices are
exactly two opposite parallel edges of P: K must contain full-length chords in the other two edge directions, which
holds whenever P has minimal volume), I(K) <= 7 unless K = P. For five or more vertices this holds for all convex
bodies. With the bound I <= 8 of arXiv:2611.32334, the equality case therefore holds for every polytope whose
minimal-volume circumscribed parallelepiped has at least four of its vertices in the polytope. The side condition
cannot be dropped (an explicit example is given).

## Part III (added in v0.3)

`PART3.md` works with shadow boundaries, building on the lemmas of arXiv:2611.32334. It proves: a criterion for a set
of boundary points to be illuminated by one direction (every four of its points are; two points fail exactly when
antipodal); the bound I(K) <= 2 + (number of illuminated arcs covering a shadow boundary); a cutting rule and a
**certificate theorem** giving I(K) <= 7 when some shadow boundary is short, or contains a long segment, or has few
vertices, or has unique normals; the **cuboctahedron theorem** (a convex body lying in a parallelepiped Q and
containing the twelve edge midpoints of Q has I <= 7 unless it is Q); a theorem for polytopes containing three
vertices of a parallelepiped adjacent to a common vertex; and the equality case for polytopes with at most nine
vertices. It states the remaining problem as one inequality about illuminated arcs of shadow boundaries, with the
computational evidence for it.

## Part IV (added in v0.4)

`PART4.md` proves an explicit near-cube theorem: every convex body in R^3 whose Banach-Mazur distance to the cube is
at most 1 + 1/500, and which is not a parallelepiped, is illuminated by seven explicit directions. This is an explicit
three-dimensional case of the theorem of Livshyts and Tikhomirov (arXiv:1710.05070), who proved the statement in every
dimension for a non-explicit neighbourhood of the cube. The constant 1/500 is not optimised. With the bound I <= 8 of
arXiv:2611.32334, the equality case therefore also holds for all bodies in this neighbourhood.

## What is not proved

* EQ7, and hence the equality case itself.
* HARD7, GD7, AP_7, DROP2 (open problems, Section 7.4).
* EQ7 for polytopes whose circumscribed parallelepipeds all have at most three vertices in the polytope, and for
  general convex bodies beyond the cases covered below.
* No formal (Lean) verification of anything in the note.

## How to check

* Read `NOTE.md`: Sections 2 and 4 contain everything needed for Theorem CORE except the seven-point
  classification (Theorem 3.3), whose proof is in Appendix A.
* Run the referee checkers in `scripts/` (pure Python 3, standard library). `scripts/RUN.md` says which script
  supports which result, the command, and the expected output line. Quick self-tests (seconds each):
  `referee_cons/c0_selftest.py`, `referee_esc/sanity.py`, `referee_six/r0_selftest.py`,
  `referee_core/rc0_sanity.py`, `referee_ht8/s1_lemmaR.py layer`.

| result in NOTE.md | script(s) |
|---|---|
| Section 3, Appendix A | `referee_six/r1_enum.py`, `r2_identities.py`, `r3_octa.py`; `referee_cons/c1_d4.py`; `referee_ht8/s6_ss06.py` |
| Lemma 2.10 | `referee_cons/c2_levi.py` |
| Lemma 4.1, Lemmas 4.3-4.4, Theorem 4.5 | `referee_core/rc1_exact.py` |
| Lemmas 5.1-5.2, Theorem 5.3 | `referee_esc/esc_test.py`, `esc_adv.py`; `referee_cons/c4_kesc_td.py` |
| Theorem 5.4, Lemma 7.3 | `referee_cons/c4_kesc_td.py` |
| Appendix B, Theorem 6.1 | `referee_ht8/s1_lemmaR.py`, `s2_space.py`, `s3_endtoend.py`, `s4_random_cases.py`, `s5_grid.py`; `referee_cons/c3_lemmaZ.py` |
| Proposition 7.5, open problem 6 | `referee_cons/c5_prism.py` |

The author-side computations quoted as evidence in Section 7.5 of the note are not included in `scripts/`.

## Files

* `NOTE.md` - the note (draft v0.1; a few bibliographic details are marked "to be verified").
* `PART2.md` - Part II (draft v0.2).
* `PART3.md` - Part III (draft v0.3).
* `PART4.md` - Part IV (draft v0.4).
* `README.md` - this file.
* `scripts/` - copies of the referees' exact checkers, with `RUN.md`.

## Licence and citation

Text: CC BY 4.0 (`LICENSE-CC-BY-4.0.md`). Code: MIT (`LICENSE`). Author: Lee Marshall. Produced with AI assistance (Claude, Anthropic); see Section 8 of the note. If you find an error, please open an issue.
