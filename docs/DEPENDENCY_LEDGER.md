# Master Dependency Ledger: Complete Transitive Proof DAG for `harborth-k444-k446`

> **AI-Provenance & Review Status:** Generated and audited by AI agents; **zero human peer review yet**. Independent human verification is encouraged.

---

## 1. Complete Acyclic Dependency DAG for Unconditional Classical $\operatorname{cr}(K_{4,4,4})=60$, $\operatorname{cr}(K_{4,4,5})=92$, and $\operatorname{cr}(K_{4,4,6})=124$

Every arrow below is strictly acyclic (`[SS]` `arXiv:2611.21516` = **unused**, `atlas6.json` = **unused** across the entire repository, and the Zarankiewicz Conjecture beyond Kleitman's 1970 theorem $\min(a,b) \le 6$ = **unused**).

```text
Kleitman (1970) [min(a,b)<=6] + Tutte (1970) + Mantel (1907) + Elementary Spherical Topology (C_4, K_{2,3}, J1, C_8 lune)
   ├──> Lemma 2a & Thm 1 (pure hand, 0 LRAT): Good-drawing weighted blow-up & k-crossing star-pair slot-flux smoothing
   │       ├──> #45 (pure hand, 0 LRAT): 2x2 sector-excess copositivity minors on K_{4,4,4}
   │       ├──> #47 (84 pure s2-j1 LRAT): X_BC-free Phi_free_j1[0..12] on K_{2,4,4}
   │       └──> #79 (C_8 slot scan + 104 pure s2-j1 LRAT): W_slot(0..2)=0 [replaces atlas6], cr(K_{1,4,4})>=12, Phi_j1[0..6]
   │               └──> Phi_free[0..12] = min(Phi_free_j1, W_slot) = [0,0,0,1,2,3,4,5,7,10,11,13,16]
   └──> #61 (28 pure abstract-octa/s2-j1 LRAT + #45 + Phi_free): cr(K_{4,4,4})=60, min_cr_S[0..16], 3*W^2<=64*E
           ├──> #107 (4,774 pure s2-j1 LRAT + 1,866 dual LP certs): cr(K_{4,4,6}) = 124 = H(4,4,6)
           └──> #111 (2,285 delta + 1,823 F=6 LRAT + 1,374 dual LP certs, atop #107 base): cr(K_{4,4,5}) = 92 = H(4,4,5)
```

| Stage / Node | Theorem / Output Consumed Downstream | Bundled Proof Document | Verifier Script | LRAT Proofs (`lrat-check`) | External Assumptions Remaining |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **Base Literature** | $Z(3,3)=1, Z(4,4)=4, Z(4,5)=8, Z(3,8)=12, Z(4,8)=24, Z(4,9)=32, Z(5,8)=48, Z(6,8)=72$; $\operatorname{cr}(K_{3,3})\equiv 1\pmod 2$; Mantel (1907) | Published literature + inline topology in `docs/DRAWING_TO_CNF_REDUCTION_PROOF.md` & `docs/SOUNDNESS_DOSSIER.md` | — | `0` | Published classical theorems (Kleitman 1970, Tutte 1970, Mantel 1907). |
| **Lemma 2a & Thm 1 (Upstream)** | Good-drawing weighted vertex-cloning blow-up (Thm 1) & orientation-preserving $k$-crossing star-pair slot-flux smoothing (Lemma 2a, used by `#45`, `#47`, `#79` Sec 3A) | `docs/upstream/PROOF_KLMN_KCROSSING_DELETION_AMPLIFICATION_PURE.md` | Pure hand proof (zero unbundled doc deps) | `0` | Elementary spherical topology only. |
| **`#45` (Upstream)** | Thm 2 & Cor 2.1: $2\times 2$ sector-excess copositivity minors ($W_A^{(C)} \le 2\sqrt{E_{AC} F_{BC}}$, $F_{BC}=0$ closure) | `docs/upstream/PROOF_MULTI_APEX_TWIN_CLONING_SEMICIRCLE_CAP_AND_SLOT_FLUX_PURE.md` | `verifiers/verify_multi_apex_twin_cloning_semicircle_cap_and_slot_flux.py` | `0` | Kleitman (1970) only. |
| **`#47` (Upstream)** | Thm 1: pure `s2-j1` $X_{BC}$-free curve `Phi_free_j1[0..12] = [0,0,1,1,2,3,4,5,7,10,11,13,16]` on $K_{2,4,4}$ | `docs/upstream/RESEARCH_K244_K266_ALL_E_SEMICIRCLE_CAP_AND_SHARED_FACE_THEOREM.md` | `verifiers/verify_upstream_zero_atlas6_lrat.py` (Sec 2) | `84 / 84` | Spherical topology (`s2-j1`) + `cadical`/`lrat-check`. Zero `atlas6`. |
| **`#79` (Upstream)** | Sec 3A $C_8$ slot scan (`Phi_free(2)=0`, replacing legacy `atlas6`); Sec 1D $\operatorname{cr}(K_{1,4,4})\ge 12$ ($w_i \le F$); Sec 2C(i)+3B `Phi_j1[0..6]` | `docs/upstream/PROOF_WALL_E2_SMALL_ORDER_SHARED_BC_S2J1_AND_K446_120_LRAT.md` | `verifiers/verify_upstream_zero_atlas6_lrat.py` (Secs 1 & 3) | `104 / 104` | Kleitman $Z(4,4)=4$ + `s2-j1` + `C_8` slot topology + `cadical`/`lrat-check`. Zero `atlas6`. |
| **`#61` (Upstream)** | Unconditional $\operatorname{cr}(K_{4,4,4})=60$, `min_cr_S[0..16] = [24,25,25,25,26,27,30,30,32,32,32,33,35,35,36,36,36]`, continuation $24+\max(17,\lceil 3W^2/64\rceil)$ | `docs/upstream/PROOF_K444_FULL_HARBORTH_60_AND_ALL_E_SEMICIRCLE_CAP_LRAT.md` | `verifiers/verify_upstream_zero_atlas6_lrat.py` (Sec 4) | `28 / 28` | Kleitman (1970) + `#45` + `#47` + `#79` + `cadical`/`lrat-check`. Zero `atlas6`. |
| **`#107` ($K_{4,4,6}$)** | Unconditional $\operatorname{cr}(K_{4,4,6})=124=H(4,4,6)$ + base `w_1=4..9` `K_{3,4,4}` bounds across all `945` orbits (`1,866` integer dual LP certs) | `docs/upstream/PROOF_K446_EXACT_CLASSICAL_124_UNCONDITIONAL_LRAT.md` | `verifiers/verify_k446_exact_classical_124_unconditional_lrat.py` | `4,774 / 4,774` | Kleitman (1970) + `#61` + `#47/#79` + `cadical`/`lrat-check`. Zero `atlas6`, zero `[SS]`. |
| **`#111` ($K_{4,4,5}$)** | Unconditional $\operatorname{cr}(K_{4,4,5})=92=H(4,4,5)$ across all $F \ge 0$ (`1,032 + 342 = 1,374` integer dual LP certs; self-contained Reversed-Pair Peeling) | `docs/upstream/PROOF_K445_EXACT_CLASSICAL_92_UNCONDITIONAL_LRAT.md` | `verifiers/verify_k445_exact_classical_92_unconditional_lrat.py` + `verifiers/verify_k445_f6_lrat.py` | `2,285 + 1,823` | Kleitman (1970) + `#61` + `#47/#79` + `#107` + `cadical`/`lrat-check`. Zero `atlas6`, zero `[SS]`. |
| **Combined Main Proof Chain** | Exact classical $\operatorname{cr}(K_{4,4,4})=60$, $\operatorname{cr}(K_{4,4,5})=92$, $\operatorname{cr}(K_{4,4,6})=124$ | Unified repository (`paper/` + `docs/`) | All LRAT, constant, calibration, & runner scripts `AST`-clean (`0` floats, `0` `/`, `0` `assert`); `#45` helper uses 2 exact `Fraction` `/` ops (`0` floats) | **`9,098 / 9,098`** | **Kleitman (1970) + Tutte (1970) + Mantel (1907) + `cadical`/`lrat-check` only.** Zero human peer review yet. |

---

## 2. Bit-for-Bit Constant Synchronization & Independent Soundness Cross-Checks

1. **Bit-for-Bit Embedded Constant & AST Continuation Sync (`verifiers/verify_upstream_constants_match.py`):** Recomputes every upstream table (`W_slot`, `Phi_free`, `Phi_j1[0..6]`, `min_cr_S[0..16]`, `cr(K_{4,4,4}) = 60`) directly from `verify_upstream_zero_atlas6_lrat.py` and checks all **13** embedded literal table copies plus all **6** $W \ge 17$ continuation blocks (`24 + max(17, ceil(3*W^2/64))`) via read-only Python AST extraction across all four downstream scripts.
2. **Line-by-Line Mathematical Soundness Proof & Clause Dossier (`docs/DRAWING_TO_CNF_REDUCTION_PROOF.md`, `docs/SOUNDNESS_DOSSIER.md`):** Maps every good spherical drawing to a satisfying CNF assignment across all 11 clause families (`F1`–`F11`) and every symmetry-breaking rule.
3. **Independent Second CNF Encoder (`verifiers/verify_cleanroom_second_encoder_k445_k446.py`, `docs/REPORT_CLEANROOM_SECOND_ENCODER.md`):** Zero shared code with `run_cegar_cadical_harborth.py`; achieves `50/50` exact SAT/UNSAT agreement (`0` disagreements) and `40/40` exact-line `lrat-check` UNSAT proofs (`2,356,047 KiB` = `2.25 GiB`: `117,085 KiB` Phase-1D + `2,238,962 KiB` = `2.14 GiB` Phase-2).
4. **External Published Ground-Truth Calibration (`verifiers/verify_cnf_model_external_ground_truth_calibration.py`, `docs/REPORT_EXTERNAL_GROUND_TRUTH.md`):** Verifies the exact good-drawing rotation-system + `s2-j1` CNF model against **17/17** published classical crossing numbers outside our proofs (7 bipartite up to unpinned $K_{5,5} = 16$; 10 tripartite up to $K_{2,4,4} = 20$ and unpinned $K_{3,3,3} = 15$), checking both exact decoded `SAT@cr(G)` models and `lrat-check VERIFIED` `UNSAT@cr(G)-1` proofs (`1,285,867 KiB` = `1.23 GiB`).
5. **Independent Adversarial Audits (`verifiers/audit_independent_k445_adversarial.py`, `verifiers/audit_independent_k446_adversarial.py`):** Independent 3D integer spherical geodesic pinned-geometry SAT soundness tests, independent `Fraction` re-verification of all dual LP certificates, and adversarial fault-injection negative controls.

*(Transitive doc closure note: `docs/upstream/PROOF_KLMN_KCROSSING_DELETION_AMPLIFICATION_PURE.md` cites zero other internal manuscripts, closing 100% of mathematical proof dependencies cited in `docs/upstream/`. The single mention of `RESEARCH_ROUTE2_DEPENDENCY_AUDIT_WALL_E.md` in `#79` is background framing context only, not a mathematical dependency, and referee-log filenames cited in upstream status headers are internal audit records rather than mathematical premises.)*
