# External Published Ground-Truth Calibration of the Good-Drawing Rotation-System + `s2-j1` CNF Model

- **Date:** 2026-12-07
- **Provenance & Disclosure:** AI-generated and AI-verified calibration artifact; **zero human peer review yet**. Independent human verification is encouraged.
- **Verifier Script:** `verifiers/verify_cnf_model_external_ground_truth_calibration.py`
- **Command:** `OMP_NUM_THREADS=1 python3 -B -O -W error verifiers/verify_cnf_model_external_ground_truth_calibration.py`
- **Hygiene:** `AST: asserts=0, fconsts=0, fnames=0, fdivs=0` (pure stdlib + `cadical` 3.1.0+ + `lrat-check`).

---

## 1. Purpose & Methodology

Cross-checking two independent CNF encoders against each other confirms implementation agreement, but does not independently calibrate the underlying **good-drawing-to-CNF mathematical axioms** (cyclic-order transitivity, opposite-rotation crossing parity, full octahedron witness-equality, and Jordan-curve Lemma J1 `s2-j1`, zero `atlas6`) against known literature ground truth.

Here we apply the **exact same CNF axioms** used in `run_cegar_cadical_harborth.py`, `verify_k445_exact_classical_92_unconditional_lrat.py`, and `verify_k446_exact_classical_124_unconditional_lrat.py` to **17 independent published classical crossing numbers** outside our $K_{4,4,k}$ proofs (7 bipartite, 10 tripartite):
1. **Upper tightness (`SAT` at $k = \operatorname{cr}(G)$):** CaDiCaL (`--modelalllits=true`) must return `SAT` (`rc == 10`), the decoded assignment is checked against **100% of CNF clauses**, and the decoded crossing count must equal $\operatorname{cr}(G)$ exactly. *(An `UNSAT` here would have exposed an over-constraining soundness bug in the CNF model.)*
2. **Lower exactness (`UNSAT` + `lrat-check` at $k = \operatorname{cr}(G) - 1$):** CaDiCaL (`--lrat=true --binary=false`) must return `UNSAT` (`rc == 20`), independently certified by `lrat-check` (`rc == 0`, exact line `"c VERIFIED"` or `"s VERIFIED"`, `"NOT VERIFIED"` absent from **both** `stdout` and `stderr`, backed by inline 6/6 parser self-tests rejecting `"c VERIFIED_FAKE"` and `stderr` `"NOT VERIFIED"`).
3. **Zero orbit shortcuts:** 15 of 17 graphs are solved **100% unpinned** (zero symmetry breaking); $K_{1,4,4}$ and $K_{2,4,4}$ use provably lossless **single-part** `add_lex_le` on part `2` only (mirroring the single-part lex rule in `verify_k445`/`verify_k446`, where the other two parts remain fixed; both `SAT` and `UNSAT` are verified on the identical base drawing-to-CNF axiom formula, differing only in the cardinality bound `<= cr(G)` vs `<= cr(G) - 1`). *(Note: during calibration development, simultaneously lex-ordering multiple parts caused a false `UNSAT` on $K_{2,4,4}$ at `cr = 20`, immediately caught by the `SAT@cr(G)` check and confirming why single-part lex is strictly required.)*

---

## 2. Exact Calibration Results (`17/17 PASS`, `110.0–124.7 s`, `1,285,867 KiB` [`1.23 GiB`] LRAT)

| # | Graph | Published $\operatorname{cr}(G)$ | Literature Reference | Symmetry Mode | `SAT@cr(G)` (decoded `model_cr`, time) | `UNSAT@cr(G)-1` (`lrat-check VERIFIED`, LRAT size, time) |
|---:|---|---:|---|---|---|---|
| 1 | $K_{3,3}$ | `1` | Kleitman (1970) / Turán | unpinned | `SAT`, `model_cr==1` (`4 ms`) | `VERIFIED` (`0 KB`, `8 ms`) |
| 2 | $K_{3,4}$ | `2` | Kleitman (1970) | unpinned | `SAT`, `model_cr==2` (`4 ms`) | `VERIFIED` (`2 KB`, `8 ms`) |
| 3 | $K_{3,5}$ | `4` | Kleitman (1970) | unpinned | `SAT`, `model_cr==4` (`5 ms`) | `VERIFIED` (`74 KB`, `12 ms`) |
| 4 | $K_{3,6}$ | `6` | Kleitman (1970) | unpinned | `SAT`, `model_cr==6` (`5 ms`) | `VERIFIED` (`1,788 KB`, `123 ms`) |
| 5 | $K_{4,4}$ | `4` | Kleitman (1970) | unpinned | `SAT`, `model_cr==4` (`8 ms`) | `VERIFIED` (`18 KB`, `11 ms`) |
| 6 | $K_{4,5}$ | `8` | Kleitman (1970) | unpinned | `SAT`, `model_cr==8` (`8 ms`) | `VERIFIED` (`1,400 KB`, `99 ms`) |
| 7 | $K_{5,5}$ | `16` | Kleitman (1970) | unpinned | `SAT`, `model_cr==16` (`16 ms`) | `VERIFIED` (`98,854 KB`, `7,868 ms`) |
| 8 | $K_{1,3,3}$ | `3` | Asano (1986) | unpinned | `SAT`, `model_cr==3` (`4 ms`) | `VERIFIED` (`31 KB`, `11 ms`) |
| 9 | $K_{1,3,4}$ | `6` | Asano (1986) | unpinned | `SAT`, `model_cr==6` (`7 ms`) | `VERIFIED` (`1,033 KB`, `74 ms`) |
| 10 | $K_{1,3,5}$ | `10` | Asano (1986) | unpinned | `SAT`, `model_cr==10` (`52 ms`) | `VERIFIED` (`127,227 KB`, `10,492 ms`) |
| 11 | $K_{1,4,4}$ | `12` | Huang–Zhao (2008) / Ho (2009) | single-lex-p2 | `SAT`, `model_cr==12` (`222 ms`) | `VERIFIED` (`248,147 KB`, `23,927 ms`) |
| 12 | $K_{2,2,3}$ | `2` | Kleitman (1970) via $K_{4,3} \subset K_{2,2,3}$ | unpinned | `SAT`, `model_cr==2` (`5 ms`) | `VERIFIED` (`12 KB`, `10 ms`) |
| 13 | $K_{2,2,4}$ | `4` | Kleitman (1970) via $K_{4,4} \subset K_{2,2,4}$ | unpinned | `SAT`, `model_cr==4` (`19 ms`) | `VERIFIED` (`382 KB`, `35 ms`) |
| 14 | $K_{2,3,3}$ | `7` | Asano (1986) | unpinned | `SAT`, `model_cr==7` (`37 ms`) | `VERIFIED` (`7,842 KB`, `573 ms`) |
| 15 | $K_{2,3,4}$ | `12` | Asano (1986) | unpinned | `SAT`, `model_cr==12` (`293 ms`) | `VERIFIED` (`113,717 KB`, `9,792 ms`) |
| 16 | $K_{2,4,4}$ | `20` | Ho (2013) | single-lex-p2 | `SAT`, `model_cr==20` (`1,651 ms`) | `VERIFIED` (`500,782 KB`, `50,228 ms`) |
| 17 | $K_{3,3,3}$ | `15` | Ouyang (2025, *Bull. Malays. Math. Sci. Soc.* 48, Art. 84) | unpinned | `SAT`, `model_cr==15` (`391 ms`) | `VERIFIED` (`184,549 KB`, `18,707 ms`) |

*(Note: For $K_{2,2,n}$, $Z(4, n) = H(2, 2, n)$ so $K_{4, n} \subset K_{2, 2, n}$ immediately yields $\operatorname{cr}(K_{2,2,n}) = Z(4, n)$ from Kleitman 1970 [also listed in Clancy–Haythorpe–Newcombe, arXiv:1901.05155 v5]. For $K_{2,3,3}$ and $K_{2,3,4}$, Asano's exact formula $\operatorname{cr}(K_{2,3,n}) = 4z(n) + n$ gives `7` and `12`, matching Harborth's $H(2,3,3)=7$ and $H(2,3,4)=12$.)*

---

## 3. Conclusion

Across **all 17/17 independent published classical benchmarks** (through unpinned $K_{5,5}=16$, $K_{2,4,4}=20$, and the 2025 published $K_{3,3,3}=15$), our good-drawing rotation-system + `s2-j1` CNF model matches published crossing numbers with **zero discrepancies**: `17/17` verified exact-crossing SAT models at $\operatorname{cr}(G)$ and `17/17` `lrat-check VERIFIED` UNSAT proofs at $\operatorname{cr}(G) - 1$ (`1,285,867 KB` LRAT, `124.7 s` total on 1 core).
