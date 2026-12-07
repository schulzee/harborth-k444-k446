# Independent Second CNF Encoder Soundness Audit for Unconditional $\operatorname{cr}(K_{4, 4, 5}) = 92$ and $\operatorname{cr}(K_{4, 4, 6}) = 124$

**Date:** 2026-12-07  
**Provenance / Review Notice:** AI-authored research artifact; not yet human-peer-reviewed.  
**Target:** Independent soundness verification of the SAT/LRAT CNF encodings backing $\operatorname{cr}(K_{4, 4, 5}) = 92$ (`verify_k445_exact_classical_92_unconditional_lrat.py` + `verify_k445_f6_lrat.py`) and $\operatorname{cr}(K_{4, 4, 6}) = 124$ (`verify_k446_exact_classical_124_unconditional_lrat.py`), providing an independent second-encoder cross-check against `run_cegar_cadical_harborth.py`.  
**Epistemic Status:** `COMPUTED` (`50 / 50 = 100.000%` exact SAT/UNSAT agreement, **`0` disagreements**, **`40 / 40`** independent-encoder UNSAT proofs [3 Phase-1D: `117,085 KiB` + 37 Phase-2: `2,238,962 KiB` = `2.14 GiB`] independently verified by `lrat-check` using exact-line banner matching, `2,356,047 KiB` = `2.25 GiB` total verified LRAT data) — **`[unref]`**.  
**Verification Artifact:** `verifiers/verify_cleanroom_second_encoder_k445_k446.py` (pure Python 3 stdlib + `cadical` + `lrat-check`; AST hygiene: `asserts=[]`, `floats=[]`, `float_calls=[]`, `true_div=[]`; `CADICAL_BIN`/`LRAT_CHECK_BIN` + ancestor `tools/bin/lrat-check` auto-discovery).

---

## 1. Architectural Independence & Harness Scope

1. **Verifiable encoder isolation:** The independent encoder (`CleanCNF`, `CleanRoomK44Encoder`, and Phase 1) shares **zero code** and **zero imports** with `run_cegar_cadical_harborth.py`. All axioms are implemented directly from the mathematical specifications in `PROOF_K446_EXACT_CLASSICAL_124_UNCONDITIONAL_LRAT.md` and `PROOF_K445_EXACT_CLASSICAL_92_UNCONDITIONAL_LRAT.md`. Only the **Phase 2 head-to-head comparison harness** intentionally imports `verify_k445_exact_classical_92_unconditional_lrat.py` and `verify_k445_f6_lrat.py` (which transitively load `run_cegar_cadical_harborth.py`) strictly to compare `SAT`/`UNSAT` verdicts side-by-side on identical canonical orbit queries.
2. **Independent internal representations:**
   - **Cyclic orders:** Strict total linear order $<_v$ on $N(v) \setminus \{\min N(v)\}$ (`lt[(v, x, y)]` + 3-element transitivity) with exact 3-XOR Tseitin orientation identity $\operatorname{ori}_v(p, q, r) = \operatorname{lt}_v(p, q) \oplus \operatorname{lt}_v(q, r) \oplus \operatorname{lt}_v(p, r)$.
   - **Crossing parity equations:** All $K_{2, 1, 1}$ mixed parity equations, all pure $K_{2, 3}$/$K_{3, 2}$ parity equations across all 3 part-pairs, **both** symmetric directions of every $K_{2, 2, 1}$ witness-octahedron parity equation across all 3 axes, and all pure $K_{3, 3}$ odd-parity equations.
   - **Lemma J1 (`s2-j1`):** Direct 4-clause guarded pure-crossing equalities ($p_{AB} = p_{CA} = p_{CB}$ whenever all 12 mixed $K_{2, 1, 1}$ variables are $0$) on every $K_{2, 2, 2}$ subgraph.
   - **Cardinality & symmetry breaking:** Independent triangular Sinz (2005) sequential counter (`add_at_most_k`) and independent prefix-equality lexicographic ordering (`add_lex_le`, strictly restricted to equal-weight apices and never involving $c_{k - 1}$ when $\deg_C(c_{k - 1})$ is bounded).
   - **Exact LRAT verification check:** Every `lrat-check` run requires exit code `0`, exact stripped line `"c VERIFIED"` or `"s VERIFIED"`, and absence of `"NOT VERIFIED"` (explicitly self-tested against spoof input `"c VERIFIED_FAKE"`).

---

## 2. Phase 1: Self-Contained Geometric Witness & Calibration Verification (`13.00 s`)

Under `OMP_NUM_THREADS=1 python3 -B -O -W error`, `CleanRoomK44Encoder` passed all four self-tests without importing any external verifier module:
- **Phase 1A (Exact Geometric Witnesses):** Independently verified the 13-point $K_{4, 4, 5}$ witness (`1,112` disjoint edge pairs, exact `92` crossings, $X_{AB} = 4, w = [0, 0, 0, 0, 0], \operatorname{Cr}_5 = 48$) and 14-point $K_{4, 4, 6}$ witness (`1,488` disjoint edge pairs, exact `124` crossings, $X_{AB} = 4, w = [0, 0, 0, 0, 0, 0], \operatorname{Cr}_6 = 72$).
- **Phase 1B (Direct Truth-Assignment Check of Every Base Axiom + LRAT Spoof Test):** Evaluated **100.000%** of all base axiom clauses (transitivity, $K_{2, 1, 1}$, $K_{2, 3}$, two-way $K_{2, 2, 1}$, $K_{3, 3}$-odd, pinned core, and `s2-j1`) directly under the exact geometric truth assignment extracted from the matching $k$-apex witness across $k = 1..6$ (`2,778` to `45,448` clauses, `0` falsified clauses!), plus confirmed `lrat_output_verified` rejects `"c VERIFIED_FAKE"` and `"c NOT VERIFIED"`.
- **Phase 1C (Positive SAT Calibration):** `5 / 5` true witness subdrawings ($k = 1, 2, 3, 4, 5$, including exact $\deg_5(c_4)$ cap at $k = 5$) returned **`SAT`** (`13 ms, 43 ms, 96 ms, 199 ms, 5,577 ms`).
- **Phase 1D (Base-Core SAT Guards + Negative UNSAT `lrat-check` Calibration):** Using the exact matching $k$-apex witness `w_by_k[k]` (enforced by `require(winfo["k"] == self.k)`), **before** every negative calibration we first solved the pinned base core WITHOUT the negative bound and verified **`SAT`** (`5 ms, 6 ms, 10 ms`), and THEN verified **`UNSAT` + exact `lrat-check VERIFIED`** on all `3 / 3` negative bounds:
  - $k = 1$: $w_0 \ge 1$ on $X_{AB} = 4$ core → **`UNSAT`** (`252 KB`, `26 ms`);
  - $k = 2$: Lemma 2.4 ($c_{01} = 0, M_0 + M_1 \le 15$) on $X_{AB} = 4$ core → **`UNSAT`** (`2,038 KB`, `132 ms`);
  - $k = 3$: $w = (0, 0, 0), \operatorname{Cr}_3 \le 8$ (strictly below $\operatorname{cr}(K_{3, 8}) = 12$) on $X_{AB} = 4$ core → **`UNSAT`** (`114,795 KB`, `6,683 ms`).

---

## 3. Phase 2: 50-Query Stratified Head-to-Head Comparison vs Original Encoder (`594.2 s`)

Phase 2 fetches canonical $(r_A, r_B, x)$ orbit tuples and compares our independent encoder against the primary black-box builders (`build_k144_enc`..`build_k445_enc`) across **50 stratified queries** spanning **all 5 graph sizes** (`K_{1,4,4}`..`K_{4,4,5}`) and **all 7 crossing layers** (`w_1 = 4..10`), mixing tight `SAT` and `UNSAT` phase-transition boundaries and independently verifying every independent-encoder `UNSAT` proof with `lrat-check`:

| Graph Size | Queries | `SAT` (Both Agree) | `UNSAT` (Both Agree, Independent `lrat-check VERIFIED`) | Disagreements | Layers Covered (`w_1`) | Sharp Boundaries / Special Features Tested |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| $K_{1, 4, 4}$ | `12` | `5` | `7` | **`0`** | `4, 5, 6, 7, 8, 9, 10` | $w_{\max}(0..5)$, critical $w_{\max}(5) = 4 < 5$, $F = 6$ Tier 0 |
| $K_{2, 4, 4}$ | `12` | `4` | `8` | **`0`** | `5, 6, 7, 8, 9, 10` | `F2_CaseB1` queries, $F = 6$ Tier 1 `(2, 2) <= 6` + `SAT` at `10` |
| $K_{3, 4, 4}$ | `16` | `2` | `14` | **`0`** | `5, 6, 7, 8, 9, 10` | Sharp `15 UNSAT / 16 SAT` (`Q26/Q27`), `18 UNSAT / 20 SAT` (`Q32/Q33`), Cor 2.5 `(2,2,-1)<=15`, $F = 6$ Tier 2 |
| $K_{4, 4, 4}$ | `7` | `1` | `6` | **`0`** | `5, 6` | Critical $F = 1$ `(1,1,1,0)<=35` (orbs `0,1,2`) + `38 SAT`, `F2_CaseC/B2` |
| $K_{4, 4, 5}$ | `3` | `1` | `2` | **`0`** | `5` | Flagship `F = 1` `(1,1,1,0,-1)`, `deg_5(c_4) <= 12`, `c_{ij} >= 1` (`Q48/Q49` UNSAT `1.49 GB` + `269 MB` LRAT VERIFIED!) + `SAT` at `cr <= 54, deg4 <= 16` (`Q50`) |
| **TOTAL** | **`50`** | **`13`** | **`37`** | **`0`** | **`4..10`** | **`50 / 50 = 100.000%` Exact Agreement; `37 / 37` Independent LRATs `VERIFIED` (`2,238,962 KiB` / `2.14 GiB`); indep `186.7 s` vs orig `406.8 s`** |

---

## 4. Verdict

- **ZERO disagreements (`50 / 50` exact match across `13 SAT` + `37 UNSAT`, with all `40/40` independent UNSATs [3 Phase-1D + 37 Phase-2] `lrat-check VERIFIED`, `2,356,047 KiB` [`2.25 GiB`] total LRAT data; total bare runtime `607.3 s`)** across every graph size ($K_{1,4,4}$ through $K_{4,4,5}$), every crossing layer ($w_1 = 4..10$), sharp `SAT`/`UNSAT` phase transitions, `s2-j1`, `c_{ij} >= 1`, and `deg_5(c_4) <= 12` constraints.
- **No encoding bug found** in `run_cegar_cadical_harborth.py` or the `K_{4,4,5}` / `K_{4,4,6}` query builders; this provides strong independent second-encoder corroboration of the SAT/LRAT encoding soundness underlying both unconditional theorems $\operatorname{cr}(K_{4, 4, 5}) = 92$ and $\operatorname{cr}(K_{4, 4, 6}) = 124$.
