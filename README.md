# Unconditional Classical Crossing Numbers of $K_{4,4,4}$, $K_{4,4,5}$, and $K_{4,4,6}$ (`harborth-k444-k446`)

> **AI-Provenance & Review Status:** This manuscript, its supporting proof dossiers, and its accompanying verification suite were generated and audited by AI agents; **zero human peer review has taken place yet**. Independent human inspection of the mathematical proofs, CNF reduction soundness, and LRAT/LP verification scripts is strongly encouraged.

Self-contained verification suite, soundness documentation, and standalone LaTeX preprint ([`paper/paper_k444_k446.pdf`](paper/paper_k444_k446.pdf) / [`paper/paper_k444_k446.tex`](paper/paper_k444_k446.tex)) establishing the exact unconditional classical (topological) crossing numbers of $K_{4,4,4}$, $K_{4,4,5}$, and $K_{4,4,6}$, confirming Harborth's conjecture $H(l, m, n)$ on all three graphs:

$$
\operatorname{cr}(K_{4,4,4}) = 60 = H(4,4,4), \qquad
\operatorname{cr}(K_{4,4,5}) = 92 = H(4,4,5), \qquad
\operatorname{cr}(K_{4,4,6}) = 124 = H(4,4,6).
$$

---

## Main Verification Summary (`9,098 / 9,098` `lrat-check` Proofs + `3,240` Exact Integer Dual LP Certificates)

The entire proof chain from Kleitman (1970) ($\min(a,b) \le 6$), Tutte (1970), and Mantel (1907) to all three theorems is verified end-to-end inside this repository with **zero `atlas6.json` dependency**, **zero Schaefer–Štefankovič (`arXiv:2611.21516`) dependency**, and **zero unproved Zarankiewicz conjecture**:

| Layer / Result | Verifier Script | LRAT Proofs (`lrat-check`) | Exact Integer Dual LP Certs | Verified LRAT Volume (`KiB` / `GiB`) | Wall Time (`--jobs 2`) |
|---|---|---:|---:|---:|---:|
| `#45` Copositivity & Constant Sync (`13` tables + `6` AST blocks) | `verifiers/verify_upstream_constants_match.py` | `0` (pure integer/exact `Fraction`) | — | — | `< 1 s` |
| `#47`, `#79`, `#61` Upstream Zero-`atlas6` & **$\operatorname{cr}(K_{4,4,4}) = 60$** | `verifiers/verify_upstream_zero_atlas6_lrat.py` | `216 / 216` | $K_4$ Matching LP + $S_3$ closure | `6,376,383 KiB` (`6.08 GiB`) | `~4.8 min` |
| `#107` **$\operatorname{cr}(K_{4,4,6}) = 124$** (`945` $K_{4,4}$ orbits, all $F \ge 0$) | `verifiers/verify_k446_exact_classical_124_unconditional_lrat.py` | `4,774 / 4,774` | `1,866` | `30,018,910 KiB` (`28.63 GiB`) | `~35.9 min` |
| `#111` **$\operatorname{cr}(K_{4,4,5}) = 92$** ($F \in \{0..5\} \cup \{7..\infty\}$) | `verifiers/verify_k445_exact_classical_92_unconditional_lrat.py` | `2,285 / 2,285` | `1,032` | `21,113,709 KiB` (`20.14 GiB`) | `~14.1 min` |
| `#111` **$\operatorname{cr}(K_{4,4,5}) = 92$** ($F = 6$, `1,816` orbits) | `verifiers/verify_k445_f6_lrat.py` | `1,823 / 1,823` | `342` | `1,459,925 KiB` (`1.39 GiB`) | `~1.6 min` |
| **Combined Main Proof Chain** | `run_all_k444_k446.py --full --jobs 2` | **`9,098 / 9,098`** | **`3,240`** | **`58,968,927 KiB` (`56.24 GiB`)** | **`~56 min`** |

*(Unit note: every verifier script reports LRAT sizes as `os.path.getsize(...) // 1024`, i.e., binary kibibytes `KiB` where `1 GiB = 1,048,576 KiB`.)*

### Independent Soundness & Calibration Cross-Checks (Bundled)

Because `lrat-check` certifies CNF unsatisfiability rather than the soundness of the reduction from topological drawings to CNF clauses, this repository ships four independent soundness layers:

1. **Line-by-Line Mathematical Soundness Proof & Clause Dossier:** [`docs/DRAWING_TO_CNF_REDUCTION_PROOF.md`](docs/DRAWING_TO_CNF_REDUCTION_PROOF.md) and [`docs/SOUNDNESS_DOSSIER.md`](docs/SOUNDNESS_DOSSIER.md) prove clause-by-clause that every good drawing on $S^2$ admits a symmetry-normalized Boolean valuation satisfying 100% of every emitted branch CNF (`F1`–`F11`).
2. **External Published Ground-Truth Calibration (`17/17 PASS`, `~2 min`):** `verifiers/verify_cnf_model_external_ground_truth_calibration.py` ([`docs/REPORT_EXTERNAL_GROUND_TRUTH.md`](docs/REPORT_EXTERNAL_GROUND_TRUTH.md)) calibrates the exact rotation-system + `s2-j1` CNF axioms on **17 independent published classical crossing numbers** (7 bipartite up to unpinned $K_{5,5} = 16$; 10 tripartite up to $K_{2,4,4} = 20$ and unpinned $K_{3,3,3} = 15$), checking both exact decoded `SAT@cr(G)` models and `lrat-check VERIFIED` `UNSAT@cr(G)-1` proofs (`1,285,867 KiB` = `1.23 GiB`).
3. **Independent Second CNF Encoder (`50/50` exact agreement, `~10 min`):** `verifiers/verify_cleanroom_second_encoder_k445_k446.py` ([`docs/REPORT_CLEANROOM_SECOND_ENCODER.md`](docs/REPORT_CLEANROOM_SECOND_ENCODER.md)) re-implements the CNF axioms from scratch with zero shared code with `run_cegar_cadical_harborth.py`, confirming `50/50` exact `SAT`/`UNSAT` agreement (`0` disagreements) and `40/40` exact-line `lrat-check` UNSAT proofs (`2,356,047 KiB` = `2.25 GiB`: `117,085 KiB` Phase-1D + `2,238,962 KiB` = `2.14 GiB` Phase-2).
4. **Independent Adversarial Audits:** `verifiers/audit_independent_k445_adversarial.py` and `verifiers/audit_independent_k446_adversarial.py` perform independent 3D integer spherical geodesic pinned-geometry SAT tests, independent `Fraction` re-verification of all dual LP certificates, and adversarial fault-injection negative controls.

---

## Requirements & Quick Start

- **Python:** CPython **`>= 3.10`** (standard library only; zero third-party Python packages).
- **SAT Solver & Proof Checker:** [`cadical`](https://github.com/arminbiere/cadical) (`>= 3.1.0`, supporting `--lrat=true --binary=false`) and [`lrat-check`](https://github.com/marijnheule/drat-trim) available on `PATH` (or pointed to explicitly via `CADICAL_BIN=/path/to/cadical` and `LRAT_CHECK_BIN=/path/to/lrat-check`).
- **Arithmetic & AST Hygiene:** All 10 strict scripts (`run_all_k444_k446.py` plus all 9 LRAT, constant-sync, clean-room, calibration, and audit verifiers) contain **`0` `assert` statements, `0` floating-point literals/calls, and `0` true-division `/` operators** (verified automatically by `run_all_k444_k446.py`). `verifiers/verify_multi_apex_twin_cloning_semicircle_cap_and_slot_flux.py` uses exact `fractions.Fraction` arithmetic (`0` floats, `0` `assert`). Every verifier runs cleanly under `OMP_NUM_THREADS=1 python3 -B -O -W error`.

### 1. Fast Structural, Constant-Sync, & Dual-LP Check (`< 15 s`)

```bash
OMP_NUM_THREADS=1 python3 -B -O -W error run_all_k444_k446.py --fast --check-sha256
```

*(Verifies `SHA256SUMS`, AST hygiene, `#45`, all 13/13 embedded upstream table copies + 6/6 AST continuation blocks, $C_8$ slot topology, 3D integer geodesic witnesses for `cr = 60, 92, 124`, orbit enumerations, and all `3,240` exact integer dual LP certificates. Explicitly prints a `FAST PARTIAL CHECK` banner because positive SAT calibrations and all `9,098` LRAT proofs execute in `--full` mode.)*

### 2. Full Unconditional End-to-End Verification (`9,098 / 9,098` `lrat-check` + Positive SAT Calibrations, `~56 min` on 2 cores)

```bash
OMP_NUM_THREADS=1 python3 -B -O -W error run_all_k444_k446.py --full --jobs 2 --check-sha256
```

### 3. Optional Independent Cross-Checks

Add `--with-calibration` (`~2 min`, `17/17` published crossing numbers) and/or `--with-cleanroom` (`~10 min`, `50/50` independent second encoder) to either `--fast` or `--full`, or run the adversarial audits directly:

```bash
OMP_NUM_THREADS=1 python3 -B -O -W error run_all_k444_k446.py --fast --with-calibration --with-cleanroom
OMP_NUM_THREADS=1 python3 -B -O -W error verifiers/audit_independent_k445_adversarial.py
OMP_NUM_THREADS=1 python3 -B -O -W error verifiers/audit_independent_k446_adversarial.py
```

---

## Repository Structure

```text
harborth-k444-k446/
├── paper/
│   ├── paper_k444_k446.tex                                             # Standalone LaTeX preprint
│   └── paper_k444_k446.pdf                                             # Compiled PDF preprint
├── docs/
│   ├── DRAWING_TO_CNF_REDUCTION_PROOF.md                               # Line-by-line mathematical CNF soundness proof
│   ├── SOUNDNESS_DOSSIER.md                                            # Clause-to-lemma soundness table (F1-F11)
│   ├── DEPENDENCY_LEDGER.md                                            # Complete acyclic transitive proof DAG
│   ├── NOVELTY_CHECK.md                                                # Literature survey & novelty verification
│   ├── REPORT_CLEANROOM_SECOND_ENCODER.md                              # Independent second-encoder audit report
│   ├── REPORT_EXTERNAL_GROUND_TRUTH.md                                 # 17/17 published crossing-number calibration report
│   └── upstream/                                                       # Complete transitive upstream & case proof docs
│       ├── PROOF_KLMN_KCROSSING_DELETION_AMPLIFICATION_PURE.md         # Lemma 2a & Thm 1 (pure hand)
│       ├── PROOF_MULTI_APEX_TWIN_CLONING_SEMICIRCLE_CAP_AND_SLOT_FLUX_PURE.md  # #45 copositivity minors
│       ├── RESEARCH_K244_K266_ALL_E_SEMICIRCLE_CAP_AND_SHARED_FACE_THEOREM.md  # #47 K_{2,4,4} curve
│       ├── PROOF_WALL_E2_SMALL_ORDER_SHARED_BC_S2J1_AND_K446_120_LRAT.md       # #79 C_8 slot scan & Phi_j1
│       ├── PROOF_K444_FULL_HARBORTH_60_AND_ALL_E_SEMICIRCLE_CAP_LRAT.md        # #61 cr(K_{4,4,4}) = 60
│       ├── PROOF_K445_EXACT_CLASSICAL_92_UNCONDITIONAL_LRAT.md                 # #111 cr(K_{4,4,5}) = 92
│       └── PROOF_K446_EXACT_CLASSICAL_124_UNCONDITIONAL_LRAT.md                # #107 cr(K_{4,4,6}) = 124
├── verifiers/
│   ├── run_cegar_cadical_harborth.py                                   # Core CNF & RotationEncoder library
│   ├── verify_upstream_zero_atlas6_lrat.py                             # 216/216 zero-atlas6 upstream LRAT (#47/#79/#61)
│   ├── verify_multi_apex_twin_cloning_semicircle_cap_and_slot_flux.py  # #45 pure-hand exact verifier
│   ├── verify_upstream_constants_match.py                              # 13/13 table & 6/6 AST continuation sync checker
│   ├── verify_k446_exact_classical_124_unconditional_lrat.py           # 4,774/4,774 LRAT + 1,866 dual LP (K_{4,4,6}=124)
│   ├── verify_k445_exact_classical_92_unconditional_lrat.py            # 2,285/2,285 LRAT + 1,032 dual LP (K_{4,4,5}=92, F!=6)
│   ├── verify_k445_f6_lrat.py                                          # 1,823/1,823 LRAT + 342 dual LP (K_{4,4,5}=92, F=6)
│   ├── verify_cnf_model_external_ground_truth_calibration.py           # 17/17 external published crossing-number calibration
│   ├── verify_cleanroom_second_encoder_k445_k446.py                    # 50/50 independent second-encoder cross-check
│   ├── audit_independent_k445_adversarial.py                           # Independent adversarial audit for K_{4,4,5}
│   └── audit_independent_k446_adversarial.py                           # Independent adversarial audit for K_{4,4,6}
├── run_all_k444_k446.py                                                # Fail-closed master runner (--fast / --full)
├── CITATION.cff                                                        # Citation metadata (v1.0.0)
├── SHA256SUMS                                                          # SHA-256 integrity manifest
├── .gitignore                                                          # Ignore Python bytecode and macOS metadata
└── README.md
```

---

## Scope, Dependencies, & Open Frontiers

- **External Mathematical Dependencies:** Only published classical results — Kleitman (1970) ($\operatorname{cr}(K_{a,b}) = Z(a,b)$ for $\min(a,b) \le 6$), Tutte (1970) (odd crossing parity of $K_{3,3}$), Mantel (1907), and elementary spherical topology (Jordan Curve Theorem on $S^2$). No `atlas6.json` precomputed tables, no Schaefer–Štefankovič (`arXiv:2611.21516`), and no unproved Zarankiewicz conjecture are used anywhere.
- **Explicit Limits & Flat LP Barriers at $K_{4,4,7}$ and $K_{4,5,5}$:** Harborth's conjecture for general $K_{l,m,n}$ remains open. In particular, the star-pair LP architecture used here encounters exact **flat-weight LP barriers** immediately beyond $K_{4,4,6}$:
  - At **$K_{4,4,7}$** ($H(4,4,7) = 168$), **Woodall (1993)** establishes $\operatorname{cr}(K_{7,8}) = 108 = Z(7,8)$ (outside Kleitman's $\min(a,b) \le 6$ range). At $F = 5$ ($X_{AB} = 9$) with uniform apex weights $w = (1,1,1,1,1,1,1)$ ($W_7 = 7$, $M_C = 49$), the flat fractional phantom $c_{ij} = 108/21 = 36/7$ across all $21$ pairs satisfies every single certified $K_2$–$K_7$ subset inequality simultaneously ($\operatorname{inv}\Phi_{\mathrm{j1}}[5](2) = 4 \le \frac{36}{7}$, $\tau_5(1,1,1) = 15 \le \frac{108}{7}$, $K_4$: $26 \le \frac{216}{7}$, $K_5$: $48 \le \frac{360}{7}$, $K_6$: $73 \le \frac{540}{7}$, and $\sum c_{ij} = 108 = Z(7,8)$), yet achieves $\operatorname{cr} = 9 + 49 + 108 = 166 < 168$ (and similarly at $F = 6$ with $w = (2,1,1,1,1,1,1)$).
  - At **$K_{4,5,5}$** ($H(4,5,5) = 136$), the larger base $K_{4,5}$ ($Z(4,5) = 8$) breaks the $K_{4,4}$ rotation-orbit decomposition (`875` / `945` orbits) and the flat star-pair LP admits an exact feasible phantom at crossing count $133 < 136$.
  Extending unconditional exact results to $K_{4,4,7}$ or $K_{4,5,5}$ therefore requires new structural/coupling ideas beyond the $K_{4,4,4}$–$K_{4,4,6}$ framework presented here.
