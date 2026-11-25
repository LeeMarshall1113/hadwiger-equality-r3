# Referee scripts: what each one checks, how to run it, what it prints

These are copies of the exact-arithmetic checkers written by the independent AI referee passes (Section 8 of
NOTE.md). Each subfolder is one referee pass with its own library; no subfolder imports code from another, and none
imports the author's scripts. All are pure Python 3
(standard library only: `fractions`, `itertools`, `random`, ...), single-threaded, and write only to standard output.
Run each script from its own folder, e.g. `cd referee_cons; python c0_selftest.py`.

Changes made in the copies (no logic changed):
* `referee_ht8/*.py`: the absolute `sys.path.insert(0, r'C:\...\referee_ht8')` line was replaced by the script's own
  folder.
* Every script that checked a machine-specific "gaming" flag file now reads the path from the environment variable
  `GAMING_FLAG_PATH` (unset = flag absent). When the flag file exists, the scripts shorten their time limits.

One self-test of the original set, which cross-checked a referee library against the author's own library, is not
included because it needs that library.

The original logs are not copied. "Expected" below quotes those logs or, where
marked "sanity run 2026-11-25", a short run of the copied script made while preparing this release. Most long
scripts take a time limit in seconds and a seed; with other limits and seeds the counts differ, but every failure
counter must be 0.

## Sanity runs made for this release (2026-11-25, one at a time, each under 1 second)

| command | result |
|---|---|
| `referee_cons/c0_selftest.py` | cube I = 8, X_0 7, X_1/2 7, triangular prism 6, tetrahedron 4, octahedron 6; all "antipodal set: True" as expected |
| `referee_esc/sanity.py` | cube 8, X_0 7, X_1/2 7, tetra 4, octa 6, triprism 6, sqpyr 5, prisms over 5- and 7-gons 6 |
| `referee_six/r0_selftest.py` | hand-checked configurations (cube, octahedron, X_0, X_1/2, squares, prisms) all as expected |
| `referee_core/rc0_sanity.py` | tetra (4,4), octa (6,6), cube (8,8), square pyramid (5,5), triangular prism (6,6), cube minus vertex (7,7), X_1/2 (7,7), triangular bipyramid (5,5); last line `negative control: bodies 400 lam=1 fails 0 lam=1/2 (> dist) fails 0` (this small control did not trigger; the large control in `rc1_exact.py` did, see below) |
| `referee_ht8/s1_lemmaR.py layer` | layerings of T_al exactly as in Lemma B.5: `['pq','pr']` for generic al, plus `ps` at al = -2, `qt, rt` at al = -1, `qs, rs` at al = 0, `pt` at al = 1 |

## referee_cons (consolidated referee; supports Lemma 2.10, Prop. A.18, Lemma B.6, Thm 5.4, Lemma 7.3, Prop. 7.5)

Library: `rc_lib.py` (exact hull, lighting by strict feasibility over facet normals, I and tau by exact set cover).

| script | checks | run | expected final line |
|---|---|---|---|
| `c0_selftest.py` | library on known bodies | `python c0_selftest.py` | `octa I = 6 expected None antipodal set: True` (seconds) |
| `c1_d4.py` | Prop. A.18 (degree <= 4) and degree step of Thm 3.1 | `python c1_d4.py 660` | `grid {0..3}^3 random: 78859 distinct antipodal 6-sets, max-degree histogram {3: 16209, 4: 62650}, violations 0, time 600s` (about 11 min) |
| `c2_levi.py` | Lemma 2.10 | `python c2_levi.py 300` | `instances 684098 FAIL 0 time 240s` |
| `c3_lemmaZ.py` | Lemma B.6 | `python c3_lemmaZ.py 660 6` (and `660 12`) | per-case lines ending `outside Lemma 4.5 region: 0`, then `time 6s` (`time 46s` for 12). "Lemma 4.5" is the old name of Lemma B.6 |
| `c4_kesc_td.py` | Thm 5.4 (k-ESC) and Thm 5.3; Lemma 7.3 | `python c4_kesc_td.py 660 kesc 1`; `python c4_kesc_td.py 480 td 7` | kesc: count tables with no failure line (172,810 instances, bound never exceeded); td: `TD: polytopes 21921, (P,v) pairs 175221, failures 0, ...` |
| `c5_prism.py` | odd prisms (Prop. 7.5 and open problem 6) | `python c5_prism.py` | `m=9 R=100000  I(prism)=6  I(prism minus a top vertex)=5  (0s)` |

## referee_core (CORE referee; supports Lemma 4.1, Lemmas 4.3-4.4, Theorem 4.5)

| script | checks | run | expected |
|---|---|---|---|
| `rc1_exact.py` | random K = conv(X_s u R) in Q: exact I, antipodality of the 21 pairs, the proof's seven directions; untilted control | `python rc1_exact.py 1 SECONDS` | last lines `untilted_fail 112638` and `bad 0` for the logged run (seed 1); `bad` must be 0, `untilted_fail` should be positive |
| `rc0_sanity.py` | library on known bodies; small negative control | `python rc0_sanity.py` | see sanity table |
| `rc2_smooth.py` | floating-point test on curved bodies | `python rc2_smooth.py SEED SECONDS` | **never run** (written by the referee, not executed); not cited as evidence |

## referee_esc (ESC referee; supports Lemmas 5.1-5.2, Theorem 5.3)

Library: `rlib.py`. Usage `python esc_test.py SEED SECONDS [LAM] [EXACT_FRACTION]`; `esc_adv.py` takes the same
arguments plus a fifth `adv` for the adversarial mode.

| script | run (as logged) | expected |
|---|---|---|
| `esc_test.py` | `python esc_test.py 11 600` | first line `seed 11 lam 1/2 instances 134114 exact I computed 134114 time 600.0`; ends `failures: 0` |
| `esc_adv.py` | `python esc_adv.py 21 600 1/2 1.0 adv` (fifth argument as read from the code; not recorded in the log) | first line `seed 21 lam 1/2 instances 62125 ... time 600.0`; ends `failures: 0` |
| `esc_test.py` control | `python esc_test.py 2 40 1 0` (lam = 1, no tilt; the log shows 0 exact I computations) | first line `seed 2 lam 1 instances 36343 exact I computed 0 time 40.0`; must report failures (it lists unlit configurations), showing the tilt is needed |
| `sanity.py` | `python sanity.py` | see sanity table |

Counts depend on machine speed, since the runs are time-limited; the failure counters must be 0 on any machine.

## referee_six (six-point referee; supports Appendix A)

Library: `rs_lib.py`.

| script | checks | run | expected |
|---|---|---|---|
| `r0_selftest.py` | library on hand-checked sets | `python r0_selftest.py` | see sanity table |
| `r1_enum.py` | exhaustive enumeration of antipodal subsets of {0..n-1}^3 up to symmetry: Theorems 3.1-3.3, Lemmas A.7-A.10, octahedra | `python r1_enum.py 3 60`; `python r1_enum.py 4 700` | n = 3: `bad 0`, `time 1.0`; n = 4: labelled sizes `6: 579492, 7: 142144, 8: 10792`, `'6_3p3': 12737`, `'7_Xs': 3087`, `bad 0`, `time 111.1`. n = 5 is partial (time-limited) |
| `r2_identities.py` | symbolic identities of Lemma A.15 and the solve in A.12 | `python r2_identities.py` | all lines `True` |
| `r3_octa.py` | Lemma A.14 closed forms vs direct tests on random octahedra | `python r3_octa.py 1 570` | `F_mismatch 0`, `anti_NOT3p3 0`. It also prints `anti_violates_AB 4` and `bad 4`: these four sets are not simplicial (c, c' on a common side plane), so the hypotheses of A.12 do not hold and there is no conflict (explained in the referee report) |
| `r4_adversarial.py`, `r4b_hard.py` | floating-point adversarial search for a 6-point antipodal set far from every 3 + 3 split | `python r4_adversarial.py 1 SECONDS` | heuristic only; no exact claim rests on it |

## referee_ht8 (HT8 referee; supports Appendix B)

Library: `rlib.py`.

| script | checks | run | expected final line |
|---|---|---|---|
| `s1_lemmaR.py` | Lemma B.5 (`layer`), Lemma B.6 on the layering planes (`plane`) | `python s1_lemmaR.py plane` | `TOTAL tested 825210 antipodal 3110 violations 0` (about 2 min) |
| `s2_space.py` | Lemma B.6 and B.4(i) in space | `python s2_space.py` | `TOTAL tested 511249 antipodal 1348 violations 0` |
| `s3_endtoend.py` | Theorem B.7 end to end over T_al | `python s3_endtoend.py` | `HT8 antipodality pattern (exactly the 3 S-pairs co-lightable): 3640 {'triple lit, prismatoid': 3640}` |
| `s4_random_cases.py` | random cases II and SP of Theorem B.7 | `python s4_random_cases.py 1` | `SP samples 137613 [...]`, `time 690`; no I = 7 with nu = 6 |
| `s5_grid.py` | exhaustive 8-subsets of grids | `python s5_grid.py 2 2 2` | `8-sets with co-light graph exactly a triangle (HT8 antipodality pattern): 35 {'prismatoid': 35}`, `time 178` |
| `s6_ss06.py` | Theorem 3.2 on a grid | `python s6_ss06.py 3 2 2` | `full-dimensional 6-point antipodal sets: 33590 not 3+3: 0 time 92` |

Lemma and theorem names inside the scripts and logs are those of the working notes ("Lemma R", "Lemma 4.5", "AR-CORE",
"HT8-PROOF"); NOTE.md renumbers them. Correspondence: working-note Lemma Z / Lemma R of HT8-PROOF / "Lemma 4.5" = Lemma
B.6; Lemma T = Lemma B.4; C7, C6, CORE = Lemmas 4.3, 4.4, Theorem 4.5; Lemma R of AR-CORE = Lemma 4.1; ESC = Theorem 5.3;
k-ESC = Theorem 5.4; TD = Lemma 7.3; Lemma O = Lemma A.17; D4 = Proposition A.18; S6 = Theorem 3.2; DG3 = Theorem 3.1.
