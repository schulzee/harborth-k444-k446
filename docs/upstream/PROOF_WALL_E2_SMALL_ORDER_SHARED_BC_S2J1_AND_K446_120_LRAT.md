# Wall E2 Small-Order Shared-$(B \times C)$ Realizability Ladder, Strict 3-Tier Topological Separation ($\mathcal{T}_3 \subsetneq \mathcal{T}_2 \subsetneq \mathcal{T}_1$), Global Coupled Geometric Mean $9\max(0, W_A)^2 \le 16 E_A F_{BC}$ on $K_{2, 4, 4}$, and Unconditional Lower Bound $\operatorname{cr}(K_{4, 4, 6}) \ge 120$

> **AI-Provenance & Review Status:** Generated and audited by AI agents; **zero human peer review yet**. Independent human verification is encouraged.

**Status:** Complete formal proof with standalone zero-floating-point-math, zero-`assert`, `133/133 lrat-check VERIFIED` verification script (`verify_wall_e2_small_order_shared_bc_s2j1_and_k446_120_lrat.py`, passing 100% under `OMP_NUM_THREADS=1 python3 -B -O -W error`).  
**Scope & Epistemic Boundaries:**
- **Main Conjecture:** Full Harborth's Conjecture on general $K_{m, n, p}$ remains **OPEN**. This manuscript does **not** alter the standing asymptotic $K_{n, n, n}$ records (`[2-ref]` #66 `0.860268`).
- **New Unconditional Classical Record:** Upgrades the certified unconditional classical lower bound on $K_{4, 4, 6}$ ($H(4, 4, 6) = 124$) from `[1-ref]` #70's `118/124` (`95.16%`, `34` candidate pairs) to **$\operatorname{cr}(K_{4, 4, 6}) \ge 120$** ($\operatorname{cr}(K_{4, 4, 6})/124 \ge 30/31 \approx 96.7742\%$, `27` candidate pairs, `F_AB = 1` lifted to `>= 121`, ALL `F_AB >= 7` and ALL `E_C >= 7` closed), with **ZERO `[SS]` 2026**, **ZERO Zarankiewicz conjecture**, and **ZERO `atlas6` dependency** in the lower-bound proof chain!
- **Explicit Dependency Isolation:**
  - **Software & Proof-Checking Artifacts:** Helper module `run_cegar_cadical_harborth.py` (whose `run_cadical` helper records floating-point wall-clock timings for logging only; all mathematical checks in our verifier use 100% exact integer arithmetic), external binaries `cadical` (3.1.0+) and `lrat-check`, and `atlas6.json` (used **exclusively** in Section 2C(ii)'s Tier-2 vs Tier-3 separation and for verifying `atlas6`-consistency of SAT witnesses).
  - **Classical Topological & Combinatorial Inputs:** Kleitman (1970) unconditional bipartite crossing numbers $\operatorname{cr}(K_{3, 3}) = 1$, $\operatorname{cr}(K_{3, 6}) = 6$, $\operatorname{cr}(K_{4, 4}) = 4$, $\operatorname{cr}(K_{5, 4}) = 8$, $\operatorname{cr}(K_{3, 8}) = 12$, $\operatorname{cr}(K_{4, 8}) = 24$, $\operatorname{cr}(K_{5, 8}) = 48$, $\operatorname{cr}(K_{6, 8}) = 72$; the rotation-system crossing parity (witness-octahedron) equations of good spherical drawings; elementary Jordan-Curve Lemma J1 (`s2-j1`: on any $K_{2, 2, 2}$, $p_{\mathrm{mix}} = 0 \implies p_{\mathrm{pure}} \in \{0, 3\}$); and the spherical $C_8$ slot-topology lemma (`[1-ref]` #47 Section 1, independently re-verified over all `748` symmetry-reduced vectors covering all `440` dihedral orbits in Section 3A).
  - **Upstream Certified Modules:**
    - `[1-ref]` #47 (`verify_k244_k266_all_E_semicircle_cap_cadical.py` Section 2): already-sealed pure-`s2-j1` (`84/84 lrat-check VERIFIED`, zero `atlas6`) $X_{BC}$-free $K_{2, 4, 4}$ upper bound $\Phi_{1,2,2}^{\mathrm{j1}}(0..12) = [0, 0, 1, 1, 2, 3, 4, 5, 7, 10, 11, 13, 16]$.
    - `[1-ref]` #61 (`verify_k444_full_harborth_and_semicircle_cap_lrat.py`): unconditional classical $\operatorname{cr}(K_{4, 4, 4}) = 60$, `min_cr_S` for $1 \le W_S \le 16$, and all-$E$ Semicircle Cap $3\max(0, W_S)^2 \le 64 E_S$. **Explicit Zero-`atlas6` Substitution:** In `#61`, the single entry $\Phi_{1,2,2}(2) = 0$ had been obtained via `atlas6`; substituting our Section 3A pure $C_8$ slot-topology proof of $\Phi_{1,2,2}(2) = 0$ (zero SAT, zero `atlas6`) makes Theorem 5's entire lower-bound proof chain genuinely **zero-`atlas6`**.
  - **Section 2C(ii) (8/133 LRATs):** Uses `atlas6.json` (`305/333` realizable $K_{2,2,2}$ orbits, `292/312` realizable $K_{3,2,1}$ orbits) **solely** to prove strict separation of Tier 2 (`s2-j1`) from Tier 3 (`s2-atlas6`) at $(E_A \le 3, F_{BC} \le 1, W_A \ge 1)$ on $K_{2, 4, 4}$. **No lower bound in Theorems 1, 2(1), 2(2i), 3, 4, or 5 uses `atlas6.json`.**

---

## Preliminaries & Exact Notation

For a good spherical drawing $D$ of $K_{m, n, p}$ with vertex partition $(A, B, C)$ ($|A| = m, |B| = n, |C| = p$) and $Y := B \sqcup C$:
- $\mathrm{Cr}_A(D) := \operatorname{cr}(D[A, Y])$, $E_A(D) := \mathrm{Cr}_A(D) - Z(m, n + p)$,
- $X_{BC}(D) := \operatorname{cr}(D[B, C])$, $F_{BC}(D) := X_{BC}(D) - Z(n, p)$,
- $M_A(D) := \operatorname{cr}(E(A, Y), E(B, C)) = \sum_{u \in A} M_{\{u\}}(D)$,
- $L_{0, A}(m, n, p) := H(m, n, p) - Z(m, n + p) - Z(n, p)$ (e.g., $L_{0,A}(1, 4, 4) = 8$, $L_{0,A}(2, 4, 4) = 16$, $L_{0,A}(3, 4, 4) = 24$, $L_{0,A}(3, 3, 3) = 8$, $L_{0,C}(4, 4, 6) = 48$),
- $W_A(D) := L_{0, A}(m, n, p) - M_A(D)$. In the **even-part additive setting** $K_{m, 2r, 2r}$ (where $L_{0,A}(m, 2r, 2r) = m \cdot 2 r^2(r - 1)$, e.g. $L_{0,A}(m, 4, 4) = 8 m$), $W_A(D)$ decomposes additively as $W_A(D) = \sum_{u \in A} W_{\{u\}}(D)$ with $W_{\{u\}}(D) := 2 r^2(r - 1) - M_{\{u\}}(D)$ (note that this additive decomposition does **not** apply to odd-part $K_{3, 3, 3}$, where $L_{0,A}(3, 3, 3) = 8 \ne 3 \cdot L_{0,A}(1, 3, 3)$).
- Exact crossing identity:
  $$
  \operatorname{cr}(D) - H(m, n, p) \;=\; E_A(D) + F_{BC}(D) - W_A(D).
  $$

**Three Nested Topological Relaxation Tiers ($\mathcal{T}_3 \subsetneq \mathcal{T}_2 \subsetneq \mathcal{T}_1$ as Sets of Feasible Rotation Systems):**
1. **Tier 1 ($\mathcal{T}_1$, `abstract-octa`):** Pure cyclic rotation systems satisfying all $K_{2, 2, 2}$ crossing-parity (witness-octahedron) equations.
2. **Tier 2 ($\mathcal{T}_2$, `s2-j1`, zero `atlas6`):** $\mathcal{T}_1$ plus **elementary Jordan-Curve Lemma J1**: in every $K_{2, 2, 2}$ subdrawing, if all $12$ mixed pairs are crossing-free ($p_{\mathrm{mix}} = 0$), then the $3$ pure $K_{2, 2}$ crossings satisfy $p_{\mathrm{pure}} \in \{0, 3\}$ (equivalently $p_{AB} = p_{AC} = p_{BC}$).
3. **Tier 3 ($\mathcal{T}_3$, `s2-atlas6`):** $\mathcal{T}_2$ plus exclusion of all non-$S^2$-realizable 6-vertex $K_{2, 2, 2}$ and $K_{3, 2, 1}$ rotation orbits from `atlas6.json`.

*(Note on SAT witnesses: Throughout this manuscript, SAT models produced by `require_s2=True` are verified to satisfy all witness-octahedron parity equations, all Lemma J1 constraints, and all 6-vertex `atlas6` spherical realizability tests; we designate them precisely as **`atlas6`-consistent rotation systems** rather than claiming global spherical drawings, reserving "spherical drawing" strictly for explicit nondegenerate 3D spherical geodesic drawings such as Theorem 3(4).)*

**Soundness of Symmetry Breaking:**
- On $K_{2,2,3}, K_{2,3,3}, K_{1,3,3}, K_{3,3,3}$, we break only global sphere reflection (`1` bit on $v_0 \in A$), preserving all crossing counts $(E_A, F_{BC}, W_A)$ and all three tiers identically.
- On $K_{m, 4, 4}$ ($m \in \{1, 2, 3\}$), we partition all drawings by the `8` canonical dihedral 2-color necklaces of $4$ zeros and $4$ ones around $a_0 \in A$ (`min_alt = 0`, `break_rest_lex = False`; note that these `8` dihedral necklaces collapse to `7` orbits under $B \leftrightarrow C$ color complementation, so enumerating all `8` dihedral representatives is a safe, exhaustive cover) and break the finite stabilizer group $\mathrm{Stab}(\mathrm{seq})$ acting on $B \sqcup C$ (with optional $B \leftrightarrow C$ swap and sphere reflection) while fixing $A$ pointwise by enforcing lexicographic minimality of the orientation bitvector `X_lits` on $\{a_0\} \cup B \cup C$. Since every element of $\mathrm{Stab}(\mathrm{seq})$ preserves $E_A, F_{BC}, W_A$, every per-vertex $M_{\{a_i\}}$, every pairwise $\operatorname{cr}_Y(a_i, a_j)$ for $a_i, a_j \in A$, and all three tiers, every orbit contains a lexicographically minimal representative; hence the symmetry breaking is 100% lossless.

---

## Theorem 1 (Small-Order Shared-$(B \times C)$ Realizability Ladder, Orders 6–9, `PROVED`, `[unref]`)

Across orders $6 \le V \le 9$, shared-$(B \times C)$ realizability imposes exact, elementary coupled barriers strictly below $X_{BC}$-free bounds:
1. **$K_{2, 2, 2}$ ($V = 6, H = 0, L_{0,A} = 0$):** Realized planarly (octahedron) at $(E_A, F_{BC}, W_A) = (0, 0, 0)$ (verified `atlas6`-consistent witness); no obstruction.
2. **$K_{2, 2, 3}$ ($V = 7, H = 2, Z_{BC} = 0, L_{0,A} = 2$):** Every good drawing satisfies $M_A + 2 X_{BC} \ge 2$ (in particular $X_{BC} = 0 \implies M_A \ge 2$, i.e., $W_A \le 0$ for all $E_A \ge 0$, certified pure `s2-j1` LRAT UNSAT for $(X_{BC} = 0, M_A \le 1)$), whereas an `atlas6`-consistent rotation system attains $(E_A, X_{BC}, M_A) = (4, 1, 0)$ ($W_A = 2$).
3. **$K_{2, 3, 3}$ ($V = 8, H = 7, Z_{BC} = 1, L_{0,A} = 6$):** Every good drawing satisfies $M_A + 4 X_{BC} \ge 8$ and ($X_{BC} \le 2 \implies M_A \ge 4$, i.e., $W_A \le 2$ for all $E_A \ge 0$, certified pure `s2-j1` LRAT UNSAT for $(1 \le X_{BC} \le 2, M_A \le 3)$), whereas `atlas6`-consistent rotation systems attain $(E_A, X_{BC}, M_A) = (2, 1, 4)$ and $(6, 3, 0)$.
4. **$K_{1, 4, 4}$ ($V = 9, H = 12, Z_{BC} = 4, L_{0,A} = 8$) — Zero-`atlas6` Proof of $\operatorname{cr}(K_{1, 4, 4}) \ge 12$:** Every Tier-1/Tier-2 (`abstract-octa`/`s2-j1`, zero `atlas6`) rotation system of $K_{1, 4, 4}$ with $X_{BC} \ge 4$ satisfies $\operatorname{cr}(D) \ge 12$ (`8/8` dihedral necklaces `lrat-check VERIFIED` UNSAT in `1.8s`; since $|A| = 1$, Lemma J1 adds zero clauses, so the refutation already holds in Tier 1 $\mathcal{T}_1$ + Kleitman $Z(4, 4) = 4$). Consequently, in **every** good drawing $D$ of $K_{m, 4, 4}$ ($m \ge 1$), every single apex $u \in A$ satisfies the **Single-Apex Shared-$(B \times C)$ Cap**:
   $$
   W_{\{u\}}(D) \;=\; 8 - M_{\{u\}}(D) \;\le\; F_{BC}(D) \qquad (\forall\, u \in A),
   $$
   and summing over $A$ gives $W_A(D) \le m\, F_{BC}(D)$ for all $E_A(D) \ge 0$ (strictly $2\times$ sharper than the decoupled Kleitman $\operatorname{cr}(K_{5, 4}) = 8$ bound $2 X_{BC} + M_{\{u\}} \ge 16 \iff W_{\{u\}} \le 2 F_{BC}$, and immediately confirming $F_{BC} = 0 \implies W_A \le 0$ for all $E_A \ge 0$).

**Proof.** Verified in Section 1 (`1A–1D`) of `verify_wall_e2_small_order_shared_bc_s2j1_and_k446_120_lrat.py` (`10/10 lrat-check VERIFIED`, zero `atlas6` used in any UNSAT proof). For Part 4, for any $u \in A$, the induced subdrawing $D[\{u\}, B, C]$ is a good drawing of $K_{1, 4, 4}$ with $X_{BC}(D) \ge Z(4, 4) = 4$ (Kleitman 1970) and total crossings $X_{BC}(D) + M_{\{u\}}(D) \ge 12$, whence $W_{\{u\}}(D) = 8 - M_{\{u\}}(D) \le X_{BC}(D) - 4 = F_{BC}(D)$. $\square$

---

## Theorem 2 (Sufficient Topological Axiom for Separation & Strict 3-Tier Feasible-Set Hierarchy $\mathcal{T}_3 \subsetneq \mathcal{T}_2 \subsetneq \mathcal{T}_1$ on $K_{3, 3, 3}$ & $K_{2, 4, 4}$, `PROVED`, `[unref]`)

Pure elementary Jordan-Curve Lemma J1 (`s2-j1`, zero `atlas6`) is a **sufficient topological axiom for the stated separation** of shared-$(B \times C)$ realizability from abstract octahedron-consistent rotation systems on both $K_{3, 3, 3}$ and $K_{2, 4, 4}$, and on $K_{2, 4, 4}$ all three feasible sets are strictly nested ($\mathcal{T}_3 \subsetneq \mathcal{T}_2 \subsetneq \mathcal{T}_1$):

1. **$K_{3, 3, 3}$ ($V = 9, H = 15, Z_A = 6, Z_{BC} = 1, L_{0,A} = 8$) at $F_{BC} = 0$ ($X_{BC} = 1$):**
   - **Strict Tier-1 vs Tier-2 Separation ($\mathcal{T}_2 \subsetneq \mathcal{T}_1$):** The system $(\mathrm{Cr}_A \le 9, X_{BC} = 1, M_A \le 6)$ is **SAT** in Tier 1 (`abstract-octa`: explicit witness with $\mathrm{Cr}_A = 9, X_{BC} = 1, M_A = 6$, all witness-octahedra satisfied, `2` Lemma J1 violations), and **UNSAT** in pure Tier 2 (`s2-j1`, zero `atlas6`, `lrat-check VERIFIED`).
   - **Coupled Linear Law (Beats $H(3, 3, 3) = 15$ by $+2$ at $E_A = 3$):** Every good drawing of $K_{3, 3, 3}$ with $X_{BC} = 1$ satisfies
     $$
     \mathrm{Cr}_A(D) + 3\, M_A(D) \;\ge\; 28.
     $$
     In particular, $(\mathrm{Cr}_A = 9, X_{BC} = 1, M_A = 6)$ has total crossings $16 > 15 = H(3, 3, 3)$ yet is forbidden in $\mathcal{T}_2$. Equality $\mathrm{Cr}_A + 3 M_A = 28$ is attained by an explicit `atlas6`-consistent rotation system at $(\mathrm{Cr}_A = 10, X_{BC} = 1, M_A = 6)$ (pair crossings `[2, 4, 4]`).
2. **$K_{2, 4, 4}$ ($V = 10, H = 20, Z_A = 0, Z_{BC} = 4, L_{0,A} = 16$) — Strict 3-Tier Separation ($\mathcal{T}_3 \subsetneq \mathcal{T}_2 \subsetneq \mathcal{T}_1$):**
   - **Tier 1 vs Tier 2 ($\mathcal{T}_2 \subsetneq \mathcal{T}_1$):** $(E_A \le 4, F_{BC} \le 1, W_A \ge 2)$ is **SAT** in Tier 1 (`abstract-octa`: explicit witness with all witness-octahedra satisfied and `3` Lemma J1 violations), and **UNSAT** in pure Tier 2 (`s2-j1`, zero `atlas6`, `8/8 lrat-check VERIFIED`).
   - **Tier 2 vs Tier 3 ($\mathcal{T}_3 \subsetneq \mathcal{T}_2$):** $(E_A \le 3, F_{BC} \le 1, W_A \ge 1)$ is **SAT** in pure Tier 2 (`s2-j1`: explicit witness with all witness-octahedra satisfied, `0` Lemma J1 violations, and `4` excluded `atlas6` 6-vertex subdrawings), and **UNSAT** in Tier 3 (`s2-atlas6`, `8/8 lrat-check VERIFIED`, `50` excluded-orbit cuts).

**Proof.** Verified in Section 2 (`2A–2C`) of `verify_wall_e2_small_order_shared_bc_s2j1_and_k446_120_lrat.py` (`19/19 lrat-check VERIFIED`). For $K_{3,3,3}$'s linear law at $X_{BC} = 1$: Section 2A proves $\operatorname{cr}(K_{1, 3, 3}) \ge 3$ (Tier-1/Tier-2 LRAT, zero `atlas6`), so each $u \in A$ has $M_{\{u\}} \ge 3 - 1 = 2$, forcing $M_A \ge 6$. Then: (i) $M_A = 6 \implies \mathrm{Cr}_A \ge 10$ (Section 2B LRAT), giving $\mathrm{Cr}_A + 3 M_A \ge 28$; (ii) $M_A = 7 \implies \mathrm{Cr}_A \ge 7$ (Section 2B LRAT), giving $\mathrm{Cr}_A + 3 M_A \ge 28$; (iii) $M_A \ge 8 \implies \mathrm{Cr}_A + 3 M_A \ge Z(3, 6) + 24 = 30 \ge 28$. $\square$

---

## Theorem 3 (Certified 2D Spherical Upper-Bound Table $\Phi_{1, 2, 2}^{\mathrm{j1+slot}}$, Exact 1-Page Threshold, & Unconditional All-$(E_A, F_{BC})$ Global Coupled Geometric Mean on $K_{2, 4, 4}$, `PROVED`, `[unref]`)

Let $D$ be **any** good spherical drawing of $K_{2, 4, 4}$ (arbitrary $E_A(D) \ge 0$, arbitrary $F_{BC}(D) \ge 0$). Relying **solely** on pure `s2-j1` (zero `atlas6`), Kleitman $Z(4, 4) = 4$, the spherical $C_8$ slot-topology lemma, and `[1-ref]` #47's pure-`s2-j1` $X_{BC}$-free curve $\Phi_{1,2,2}^{\mathrm{j1}}(0..12)$:

1. **Certified 2D Spherical Upper-Bound Table $\Phi_{1, 2, 2}^{\mathrm{j1+slot}}(E_A \mid F_{BC})$ for $E_A \in \{0..12\},\; F_{BC} \in \{0..6\}$:**
   For every good spherical drawing $D$ of $K_{2, 4, 4}$ with $E_A(D) \le E$ and $F_{BC}(D) \le F$, $W_A(D) \le \Phi_{1, 2, 2}^{\mathrm{j1+slot}}(E \mid F)$:

| $F_{BC} \backslash E_A$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **0** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **1** | 0 | 0 | 0 | 1* | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| **2** | 0 | 0 | 0 | 1 | 2 | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| **3** | 0 | 0 | 0 | 1 | 2 | 3 | 4 | 4 | 5 | 6 | 6 | 6 | 6 |
| **4** | 0 | 0 | 0 | 1 | 2 | 3 | 4 | 4 | 5 | 6 | 7 | 7 | 8 |
| **5** | 0 | 0 | 0 | 1 | 2 | 3 | 4 | 5 | 7 | 8 | 8 | 8 | 8 |
| **6** | 0 | 0 | 0 | 1 | 2 | 3 | 4 | 5 | 7 | 8 | 8 | 8 | 8 |

   *(Scope notes: (a) This is a **certified spherical upper-bound table**, not a claim of realizability at every entry; e.g., entry $(E_A=3, F_{BC}=1)$ is `1` in $\Phi^{\mathrm{j1+slot}}$ while Theorem 2(2) already excludes $W_A \ge 1$ on $S^2$ via `s2-atlas6`. (b) Column $E_A = 2$ equals `0` via the spherical $C_8$ slot-topology lemma, NOT pure Tier-2 `s2-j1` alone — indeed $(E_A = 2, F_{BC} = 4, W_A = 1)$ admits a Tier-2 `s2-j1` SAT model.)*
2. **Exact 1-Page Threshold Theorem ($E_A$ completely arbitrary):**
   $$
   M_A(D) = 0 \;\;(\text{equivalently } W_A(D) = 16) \quad\Longrightarrow\quad F_{BC}(D) \ge 12 \;\;(\text{equivalently } X_{BC}(D) \ge 16).
   $$
3. **Unconditional Global Coupled Geometric-Mean Theorem (ALL $E_A \ge 0, F_{BC} \ge 0$):**
   $$
   9\,\max\bigl(0, W_A(D)\bigr)^2 \;\le\; 16\, E_A(D)\, F_{BC}(D),
   $$
   and hence by AM–GM ($4\sqrt{E_A F_{BC}} \le 2(E_A + F_{BC})$), the sharp linear surplus bound
   $$
   3\, W_A(D) \;\le\; 2\bigl(E_A(D) + F_{BC}(D)\bigr) \quad\Longleftrightarrow\quad \operatorname{cr}(D) - H(2, 4, 4) \;\ge\; \frac{1}{3}\bigl(E_A(D) + F_{BC}(D)\bigr).
   $$
   - **Wall E2 Quantitative Margin:** Whenever $E_A(D) F_{BC}(D) > 0$, the normalized ratio satisfies $\frac{\max(0, W_A(D))^2}{4 E_A(D) F_{BC}(D)} \le \frac{4}{9}$, which is **exactly $6\times$ below** the limiting `23/24` decoupled phantom's ratio $\frac{w_A^2}{4 e_A e_3} = \frac{1}{4 \cdot (1/4) \cdot (3/8)} = \frac{8}{3}$ (`RESEARCH_ROUTE2_DEPENDENCY_AUDIT_WALL_E.md` Theorem 3(2)), and **$2.25\times$ stronger** than the Harborth-closing geometric-mean threshold $\max(0, W_A)^2 \le 4 E_A F_{BC}$.
4. **Exact 3D Spherical Geodesic Sharpness:** Both inequalities in Part 3 (and Part 2's threshold $F_{BC} = 12$) are **exact**: the explicit zero-degeneracy integer-coordinate 3D spherical geodesic drawing $D_{\mathrm{geo}}$ with
   - $A = \{(1, 2, 10000), (-3, 5, 10000)\}$,
   - $B = \{(1000, 3, -1000), (5, 1000, -1001), (-1000, -7, -1002), (11, -1000, -1003)\}$,
   - $C = \{(707, 709, -1004), (-709, 705, -1005), (-705, -711, -1006), (713, -703, -1007)\}$
   realizes $(E_A, F_{BC}, W_A, M_A) = (12, 12, 16, 0)$, attaining $9 \cdot 16^2 = 2304 = 16 \cdot 12 \cdot 12$ and $\operatorname{cr}(D_{\mathrm{geo}}) - 20 = 8 = \frac{1}{3}(12 + 12)$ (with all $\binom{10}{3} = 120$ vertex triples strictly non-coplanar, `0` multi-crossings, and all `28` crossing intersection lines pairwise distinct — zero triple-edge concurrency).

**Proof.** Verified in Section 3 (`3A–3D`) of `verify_wall_e2_small_order_shared_bc_s2j1_and_k446_120_lrat.py` (`88/88 lrat-check VERIFIED`, zero `atlas6`):
- **Part 1 & Part 2:** Section 3A verifies all `748` symmetry-reduced $C_8$ slot vectors (covering all `440` dihedral orbits, giving `W_slot(0..12) = [0, 0, 0, 1, 2, 4, 5, 6, 8, 11, 14, 15, 16]` and hence $W_A \le 0$ for $E_A \le 2$ with zero SAT). Intersecting with `[1-ref]` #47's pure-`s2-j1` curve `[0, 0, 1, 1, 2, 3, 4, 5, 7, 10, 11, 13, 16]` gives $\Phi_{\mathrm{free}}(0..12) = [0, 0, 0, 1, 2, 3, 4, 5, 7, 10, 11, 13, 16]$. Section 3B certifies the `11`-cell pure-`s2-j1` certificate set (`8/8 lrat-check VERIFIED` each, including `(ALL-E, F<=11, W>=16)` for Part 2!), which together with Theorem 1(4) ($W_A \le 2 F_{BC}$) and Theorem 2(2) (`(E<=4, F<=1, W>=2)` UNSAT) establish every entry of the table.
- **Part 3 (All $(E_A, F_{BC}) \in \mathbb{Z}_{\ge 0}^2$):**
  - *Tail $F_{BC} \ge 12$:* By `[1-ref]` #47's pure-`s2-j1` Semicircle Cap $3\max(0, W_A)^2 \le 64 E_A$ (re-verified on $\Phi_{\mathrm{free}}(0..12)$ and $W_A \le 16$ for $E_A \ge 12$), $9\max(0, W_A)^2 \le 192 E_A = 16 \cdot 12 \cdot E_A \le 16 E_A F_{BC}$.
  - *Tail $0 \le F_{BC} \le 11$ and $E_A \ge 25$:* By Theorem 1(4) ($W_A \le 2 F_{BC}$), $9\max(0, W_A)^2 \le 36 F_{BC}^2 = 4 F_{BC}(9 F_{BC}) \le 4 F_{BC}(99) \le 4 F_{BC}(100) \le 16 E_A F_{BC}$ (note non-strict inequalities hold cleanly at $F_{BC} = 0$ as well).
  - *Finite box $0 \le F_{BC} \le 11,\; 0 \le E_A \le 24$:* Checked exhaustively in exact integer arithmetic in Section 3C (`0` violations of $9 W^2 \le 16 E F$ or $3 W \le 2(E + F)$).
- **Part 4:** Certified in exact integer 3D cross/dot/gcd arithmetic in Section 3D (`120/120` vertex triples nonzero, `0` multi-crossings, `28/28` distinct crossing lines). $\square$

---

## Theorem 4 (3-Apex $K_{3, 4, 4}$ Pure-`s2-j1` Coupled Superadditivity, `PROVED`, `[unref]`)

Every good spherical drawing $D$ of $K_{3, 4, 4}$ ($Z_A = Z(3, 8) = 12, Z_{BC} = 4, L_{0,A} = 24$) satisfies the following two superadditive coupled lower bounds (each strictly $+2$ above the pairwise $K_{2, 4, 4}$ sum), proved purely in Tier 2 (`s2-j1`, zero `atlas6`):
1. If $F_{BC}(D) \le 1$ and $W_A(D) \ge 3$, then $\mathrm{Cr}_A(D) \ge 17$ (`+2` above $3 \times 5 = 15$).
2. If $F_{BC}(D) \le 2$ and $W_A(D) \ge 6$, then $\mathrm{Cr}_A(D) \ge 20$ (`+2` above $3 \times 6 = 18$).

**Proof.** Verified in Section 4 of `verify_wall_e2_small_order_shared_bc_s2j1_and_k446_120_lrat.py` (`16/16 lrat-check VERIFIED`, zero `atlas6`):
1. Suppose $F_{BC} \le 1$ and $W_A \ge 3$. By Theorem 1(4), each $u \in A$ has $W_{\{u\}} \le F_{BC} \le 1$, so $3 \le \sum_{u \in A} W_{\{u\}} \le 3 F_{BC} \le 3$, forcing $F_{BC} = 1$ ($X_{BC} = 5$) and $W_{\{u\}} = 1$ ($M_{\{u\}} = 7$) for every $u \in A$. Hence every pair $\{u, v\} \subset A$ induces a $K_{2, 4, 4}$ with $F_{BC} = 1$ and $W_{\{u, v\}} = 2$, forcing $\operatorname{cr}_Y(u, v) \ge 5$ by Theorem 2(2) (`(E<=4, F<=1, W>=2)` UNSAT). Under these forced constraints, $\mathrm{Cr}_A \le 16$ is `8/8 lrat-check VERIFIED` UNSAT in pure `s2-j1`.
2. Suppose $F_{BC} \le 2$ and $W_A \ge 6$. By Theorem 1(4), $6 \le \sum_{u \in A} W_{\{u\}} \le 3 F_{BC} \le 6$, forcing $F_{BC} = 2$ ($X_{BC} = 6$) and $W_{\{u\}} = 2$ ($M_{\{u\}} = 6$) for every $u \in A$. Hence every pair $\{u, v\} \subset A$ has $W_{\{u, v\}} = 4$, forcing $\operatorname{cr}_Y(u, v) \ge 6$ by `[1-ref]` #47's pure-`s2-j1` bound $\Phi_{1,2,2}^{\mathrm{j1}}(5) = 3 < 4$. Under these forced constraints, $\mathrm{Cr}_A \le 19$ is `8/8 lrat-check VERIFIED` UNSAT in pure `s2-j1`. $\square$

---

## Theorem 5 (Certified Unconditional Classical Lower Bound $\operatorname{cr}(K_{4, 4, 6}) \ge 120$, `PROVED`, `[unref]`)

Every good spherical drawing $D$ of $K_{4, 4, 6}$ ($H(4, 4, 6) = 124, Z(6, 8) = 72, Z(4, 4) = 4, L_{0, C} = 48$) satisfies unconditionally (with **ZERO `[SS]` 2026**, **ZERO Zarankiewicz conjecture**, and **ZERO `atlas6`** — substituting our Section 3A $C_8$ slot-topology proof of $\Phi_{1,2,2}(2) = 0$ for `#61`'s `atlas6` proof of that single entry):
$$
\operatorname{cr}(K_{4, 4, 6}) \;\ge\; \mathbf{120}, \qquad\text{i.e.}\qquad \frac{\operatorname{cr}(K_{4, 4, 6})}{H(4, 4, 6)} \;\ge\; \frac{30}{31} \;\approx\; 96.7742\%,
$$
with full Harborth $\operatorname{cr}(D) \ge 124$ proved unconditionally whenever **$F_{AB}(D) = 0$**, **$F_{AB}(D) \ge 7$**, or **$E_C(D) \ge 7$**. Moreover, only **`27`** $(E_C, F_{AB})$ pairs in $E_C \in \{0..6\}, F_{AB} \in \{1..6\}$ pass the combined necessary inequalities (with per-$F_{AB}$ relaxation lower bounds `{0: 124, 1: 121, 2: 120, 3: 120, 4: 121, 5: 122, 6: 123}`).

**Proof.** Verified in Section 5 (`5A–5B`) of `verify_wall_e2_small_order_shared_bc_s2j1_and_k446_120_lrat.py` (exact integer arithmetic, zero `assert`):
- **Closure of ALL $F_{AB} \ge 7$ (Section 5A):** Orienting along the $6$-vertex part $C$ ($Y = A \sqcup B$, $|Y| = 8$) with sorted per-vertex surpluses $8 \ge w_0 \ge \dots \ge w_5$ ($w_i := W_{\{c_i\}} \le 8$), the truncation $w_i \ge -3 w_0$ is 100% lossless (replacing any $w_i < -3 w_0$ by $-3 w_0$ strictly increases $W_C = \sum w_i$ while keeping every pair sum $\le -2 w_0 \le 0$, every triple sum $\le -w_0 < 0$, and every $4$-subset sum $\le 0$, leaving every pairwise, triple, and $K_{4,4,4}$ lower bound unchanged). Applying the exact $K_6$ vertex-additive dual (`lb_avg15`, `best_split4`, `lb1..lb5` using Kleitman $\operatorname{cr}(K_{5, 8}) = 48$, `lb_k3` using $\operatorname{cr}(K_{3, 8}) = 12$) with $\Phi_{\mathrm{free}}(0..12)$ (Theorem 3) and `[1-ref]` #61's exact $K_{4, 4, 4}$ `min_cr_S` + continuation $24 + \max(17, \lceil 3 w^2 / 64 \rceil)$ for $17 \le w \le 32$ (with `#61`'s $\Phi_{1,2,2}(2) = 0$ supplied by our Section 3A zero-`atlas6` $C_8$ slot lemma) proves $\max_{E_C \ge 0}(W_C - E_C) \le 7$ (checking $E_C \le 42$ exhaustively and $E_C \ge 43$ via $W_C \le 48 \implies W_C - E_C \le 5$). Thus for every $F_{AB} \ge 7$, $\operatorname{cr}(D) - 124 = E_C + F_{AB} - W_C \ge F_{AB} - 7 \ge 0$.
- **Coupled Optimization for $F_{AB} \in \{0..6\}$ (Section 5B):** For each fixed $F := F_{AB} \in \{0..6\}$:
  1. Theorem 1(4) enforces $w_i \le F$ for all $i \in \{0..5\}$ (in particular $F = 0 \implies W_C \le 0 \implies \operatorname{cr}(D) \ge 124$).
  2. Each pair $\{a, b\} \subset C$ satisfies $\operatorname{cr}_Y(a, b) \ge \mathrm{inv}_2(w_a + w_b)$ from Theorem 3(1)'s table $\Phi_{1,2,2}^{\mathrm{j1+slot}}(0..12 \mid F)$ (with $\mathrm{inv}_2(v) = 13$ for $9 \le v \le 2F$ at $F \in \{5, 6\}$, certified by `(E<=12, F<=6, W>=9)` UNSAT in Theorem 3).
  3. Each triple $T = \{a, b, c\} \subset C$ satisfies $\operatorname{cr}(D[T, Y]) \ge m_3(T) := \max\bigl(12, \sum_{\{x,y\}\subset T} \mathrm{inv}_2(w_x + w_y),\, t_{\mathrm{sup}}(F, w_T)\bigr)$, where $t_{\mathrm{sup}}(1, 3) = 17$ and $t_{\mathrm{sup}}(2, 6) = 20$ by Theorem 4 (and $0$ otherwise).
  4. Each $4$-subset $S \subset C$ satisfies $\operatorname{cr}(D[S, Y]) \ge \max\bigl(m_4^{\mathrm{unc}}(w_S),\, 24 + \max(0, w_S - F),\, \sum_{\{x,y\}\subset S}\mathrm{inv}_2(w_x+w_y),\, \lceil \frac{1}{2}\sum_{T \in \binom{S}{3}} m_3(T)\rceil\bigr)$, combining `[1-ref]` #61's unconditional $\operatorname{cr}(K_{4, 4, 4}) = 60$ ($\operatorname{cr}(D[S, Y]) + X_{AB} + (32 - w_S) \ge 60 \implies \operatorname{cr}(D[S, Y]) \ge 24 + w_S - F$) with the exact $K_4$ $4$-triangle double-counting identity $2\operatorname{cr}(D[S, Y]) = \sum_{T \in \binom{S}{3}} \operatorname{cr}(D[T, Y])$.
  5. Exhaustive integer enumeration over all sorted tuples $F \ge w_0 \ge \dots \ge w_5 \ge -3 w_0$ with $W_C > 0$ (and analytic tail $E_C \ge 37 \implies E_C + F - W_C \ge 37 - 5 F \ge 7 > 0$) yields the certified lower bound $\operatorname{cr}(K_{4, 4, 6}) \ge 120$ (with relaxation lower bounds `{0: 124, 1: 121, 2: 120, 3: 120, 4: 121, 5: 122, 6: 123}`) and exactly `27` candidate $(E_C, F_{AB})$ pairs passing all necessary inequalities, all inside $E_C \in \{0..6\}, F_{AB} \in \{1..6\}$. $\square$

---

## Complete Verification Ledger (`133/133 lrat-check VERIFIED`)

Command: `OMP_NUM_THREADS=1 python3 -B -O -W error verify_wall_e2_small_order_shared_bc_s2j1_and_k446_120_lrat.py`

| Section | Result Certified | Topological Basis | LRATs Verified |
|---|---|---|---:|
| **Sec 1** | $K_{2,2,2}, K_{2,2,3}, K_{2,3,3}, K_{1,4,4} \ge 12$ ($W_{\{u\}} \le F_{BC}$) | Pure $\mathcal{T}_1/\mathcal{T}_2$ (ZERO `atlas6`) | `10 / 10` |
| **Sec 2A–B** | $K_{3,3,3}$ Tier-1 SAT vs Pure `s2-j1` UNSAT & $\mathrm{Cr}_A + 3 M_A \ge 28$ at $X_{BC} = 1$ | Pure `s2-j1` (ZERO `atlas6`) | `3 / 3` |
| **Sec 2C(i)** | $K_{2,4,4}$ $(E \le 4, F \le 1, W \ge 2)$ Tier-1 SAT vs Pure `s2-j1` UNSAT | Pure `s2-j1` (ZERO `atlas6`) | `8 / 8` |
| **Sec 2C(ii)** | $K_{2,4,4}$ $(E \le 3, F \le 1, W \ge 1)$ Pure `s2-j1` SAT vs Tier-3 `s2-atlas6` UNSAT | Tier-3 `s2-atlas6` (`50` cuts) | `8 / 8` |
| **Sec 3** | $C_8$ slot (`748` vecs / `440` orbits) + `11`-cell certificate set + $M_A=0 \implies F_{BC}\ge 12$ + global $9\max(0,W_A)^2 \le 16 E_A F_{BC}$ + 3D geodesic witness (`120/120` triples, `28/28` lines) | Pure `s2-j1` + $C_8$ slot (ZERO `atlas6`) | `88 / 88` |
| **Sec 4** | 3-Apex $K_{3,4,4}$ superadditivity: $(F\le 1, W\ge 3) \implies \mathrm{Cr}_A\ge 17$; $(F\le 2, W\ge 6) \implies \mathrm{Cr}_A\ge 20$ | Pure `s2-j1` (ZERO `atlas6`) | `16 / 16` |
| **Sec 5** | Certified unconditional classical $\operatorname{cr}(K_{4,4,6}) \ge 120$ ($\operatorname{cr}/124 \ge 30/31$; `27` pairs, ALL $F_{AB} \ge 7$ & $E_C \ge 7$ closed) | Pure `s2-j1` + $C_8$ slot + `#61` (ZERO `atlas6`, ZERO `[SS]`) | exact int |
| **TOTAL** | **All 5 Theorems Certified** | **125 Zero-`atlas6` + 8 `s2-atlas6` sep.** | **`133 / 133`** |
