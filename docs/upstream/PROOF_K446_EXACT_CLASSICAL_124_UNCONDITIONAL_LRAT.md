# Unconditional Exact Classical Crossing Number $\operatorname{cr}(K_{4, 4, 6}) = 124 = H(4, 4, 6)$ via $K_{4, 4}$ $\mathbb{F}_2$-Parity Orbit Decomposition, Pure `s2-j1` `lrat-check` Certificates, and Exact Integer Primal-Dual Linear Programming

> **AI-Provenance & Review Status:** Generated and audited by AI agents; **zero human peer review yet**. Independent human verification is encouraged.

**Status:** `PROVED [unref]` — Complete unconditional proof of the exact classical crossing number $\operatorname{cr}(K_{4, 4, 6}) = 124 = H(4, 4, 6)$, accompanied by the standalone zero-floating-point-math, zero-division (`ast.Div`-free), zero-`assert`, `lrat-check`-verified script `verify_k446_exact_classical_124_unconditional_lrat.py` (passing 100% under `OMP_NUM_THREADS=1 python3 -B -O -W error`).

**Scope & Epistemic Boundaries:**
- **New Unconditional Exact Classical Record:** Upgrades the standing unconditional classical lower bound on $K_{4, 4, 6}$ from `[1-ref]` #79's $\operatorname{cr}(K_{4, 4, 6}) \ge 120$ (`30/31`) to the **exact value**
  $$
  \operatorname{cr}(K_{4, 4, 6}) \;=\; 124 \;=\; H(4, 4, 6),
  $$
  matching Harborth's (1971) conjectured value $H(4, 4, 6) = 124$ with **zero `[SS]` 2026**, **zero `atlas6.json`**, and **zero Zarankiewicz Conjecture** assumptions anywhere in the proof chain!
- **Main Conjecture:** Full Harborth's Conjecture $\operatorname{cr}(K_{l, m, n}) = H(l, m, n)$ for general $(l, m, n)$ and the standing asymptotic $K_{n, n, n}$ records (`[2-ref]` #66 `0.860268`) remain unchanged.
- **Minimal, Explicitly Isolated Dependency Chain:**
  1. **Classical Bipartite Crossing Numbers (Kleitman 1970, all in the unconditional $\min(m, n) \le 6$ range):** $\operatorname{cr}(K_{3, 3}) = 1$, $\operatorname{cr}(K_{4, 4}) = 4$, $\operatorname{cr}(K_{3, 8}) = 12$, $\operatorname{cr}(K_{4, 8}) = 24$, $\operatorname{cr}(K_{5, 8}) = 48$, $\operatorname{cr}(K_{6, 8}) = 72$.
  2. **Elementary Spherical Topology (all proved inline in Sections 2–3, with upstream cross-references):** The $C_4$ Single-Crossing Lemma (Lemma 2.1: every $K_{2, 2}$ and $K_{2, 1, 1}$ in a good spherical drawing has at most $1$ crossing), the $K_{2, 3}$ / $K_{3, 2}$ / witness-octahedron $\mathbb{F}_2$ parity equations (Lemma 2.2), $K_{3, 3}$ odd crossing parity (Kleitman 1970 / Tutte 1970), Mantel's Theorem (1907), and the 4-line Jordan-Curve Lemma J1 (`s2-j1`, Lemma 2.3; also proved in `RESEARCH_COUPLED_G_IDENTITY_AND_CYCLIC_ORDERS.md` and `[1-ref]` #79: on any good spherical drawing of $K_{2, 2, 2}$, $p_{\mathrm{mix}} = 0 \implies p_{\mathrm{pure}} \in \{0, 3\}$).
  3. **Upstream Certified Unconditional Modules (zero-`atlas6` mathematical proof chain, zero-`[SS]`, `lrat-check`-verified):**
     - `[1-ref]` #61 (`PROOF_K444_FULL_HARBORTH_60_AND_ALL_E_SEMICIRCLE_CAP_LRAT.md` + `verify_k444_full_harborth_and_semicircle_cap_lrat.py`): unconditional $\operatorname{cr}(K_{4, 4, 4}) = 60$, exact `min_cr_S[0..16]`, and the $K_{4, 4, 4}$ continuation $24 + \max(17, \lceil 3 W^2 / 64 \rceil)$ for $W \ge 17$. *(Explicit `atlas6` qualification: `#61`'s original executable touched `atlas6.json` solely for the single entry $\Phi_{1,2,2}(2) = 0$; substituting `[1-ref]` #79 Section 3A's standalone pure $C_8$ slot-topology proof of $\Phi_{1,2,2}(2) = 0$ mathematically eliminates `atlas6` from the entire proof chain, and our verifier never loads or touches `atlas6.json`.)*
     - `[1-ref]` #79 (`PROOF_WALL_E2_SMALL_ORDER_SHARED_BC_S2J1_AND_K446_120_LRAT.md` + `verify_wall_e2_small_order_shared_bc_s2j1_and_k446_120_lrat.py`): unconditional pure `s2-j1` LRAT $\operatorname{cr}(K_{1, 4, 4}) \ge 12$ ($w_i \le F_{AB}$), the coupled $K_{2, 4, 4}$ upper-bound table $\Phi_{1,2,2}^{\mathrm{j1+slot}}[0..6]$, and the $X_{BC}$-free $K_{2, 4, 4}$ curve $\Phi_{\mathrm{free}}[0..12]$ (whose $F_{AB} \ge 7$ closure $\max_E(W_6^{\mathrm{free}}(E) - E) = 7$ is also independently re-verified in Section 4D of our verifier).
  4. **Software & Independent Proof-Checking Artifacts:** Helper encoder module `run_cegar_cadical_harborth.py` (`RotationEncoder` and `CNF`; our verifier invokes `cadical --lrat` and `lrat-check` directly inside `run_unsat_lrat` and uses 100% exact integer arithmetic with zero `float` constants and zero `ast.Div` `/` operators), external SAT solver `cadical` (3.1.0+), and independent LRAT proof checker `lrat-check`. **Every single UNSAT deduction in Section 3 (`K_{1, 4, 4}` and `K_{3, 4, 4}` across all `945` orbits) is independently verified by `lrat-check` (exact output line `"c VERIFIED"`, exit code `0`).**

---

## Theorem 1 (Main Theorem — Unconditional Exact Classical Crossing Number of $K_{4, 4, 6}$)

$$
\operatorname{cr}(K_{4, 4, 6}) \;=\; 124 \;=\; H(4, 4, 6).
$$

---

## Section 1. Explicit Exact-Integer Spherical Geodesic Upper Bound ($\operatorname{cr}(K_{4, 4, 6}) \le 124$)

**Proposition 1.1.** There exists a good spherical drawing of $K_{4, 4, 6}$ on $S^2$ with exactly $124$ crossings; hence $\operatorname{cr}(K_{4, 4, 6}) \le 124$.

**Proof.** Set $M := 100{,}000$ and place the $14$ vertices of $K_{4, 4, 6}$ at the radial projections onto $S^2$ of the following integer points in $\mathbb{Z}^3 \setminus \{0\}$:
- **Part $A$ ($4$ vertices near $(\pm 1, 0, 0)$):**
  $$
  a_0 = (M, 100, 1),\quad a_1 = (M, 300, 7),\quad a_2 = (-M, -100, 3),\quad a_3 = (-M, -300, 11).
  $$
- **Part $B$ ($4$ vertices near $(0, \pm 1, 0)$):**
  $$
  b_0 = (2, M, 100),\quad b_1 = (13, M, 300),\quad b_2 = (5, -M, 100),\quad b_3 = (17, -M, 300).
  $$
- **Part $C$ ($6$ vertices near $(0, 0, \pm 1)$):**
  $$
  \begin{aligned}
  c_0 &= (100, 3, M), & c_1 &= (300, 19, M), & c_2 &= (500, 31, M), \\
  c_3 &= (-100, 7, -M), & c_4 &= (-300, 23, -M), & c_5 &= (-500, 37, -M).
  \end{aligned}
  $$
Draw each of the $64$ edges $uv$ as the unique shortest great-circle geodesic arc between $u / \|u\|$ and $v / \|v\|$ on $S^2$. Section 1 of `verify_k446_exact_classical_124_unconditional_lrat.py` checks in exact integer arithmetic (`3 ms`):
1. Every one of the $\binom{14}{3} = 364$ vertex triples $(u, v, w)$ satisfies $\det(u, v, w) \neq 0$. This simultaneously guarantees that all $14$ points lie on distinct non-antipodal rays (so every edge has geodesic length strictly less than $\pi$), no vertex lies on any non-incident edge, and no two edges lie on the same great circle (so adjacent edges meet only at their common endpoint, and any two disjoint edges intersect in at most one interior point).
2. For two disjoint edges $e_1 = (u_1, v_1)$ and $e_2 = (u_2, v_2)$ with plane normals $n_1 = u_1 \times v_1$ and $n_2 = u_2 \times v_2$, the intersection line of their great-circle planes is spanned by $L = n_1 \times n_2 \neq 0$. A ray $\pm L$ lies strictly inside the open convex cone of $(u, v)$ iff $(u \times (\pm L)) \cdot n > 0$ and $((\pm L) \times v) \cdot n > 0$ (since for $p = \alpha u + \beta v$, $(u \times p) \cdot n = \beta \|n\|^2$ and $(p \times v) \cdot n = \alpha \|n\|^2$). Across all $1{,}488$ vertex-disjoint edge pairs of $K_{4, 4, 6}$, **exactly $124$ pairs cross**.
3. Normalizing each crossing ray by its integer $\gcd$ confirms that all $124$ crossing points are pairwise distinct (no triple crossings).

Hence this drawing is a valid good spherical drawing of $K_{4, 4, 6}$ with exactly $124$ crossings. $\square$

---

## Section 2. Axis-$C$ Decomposition, the $C_4$ Single-Crossing Lemma, and Inline Reversed-Pair Peeling

Every crossing-minimal drawing $D$ of $K_{4, 4, 6}$ on $S^2$ is a good drawing (adjacent edges do not cross, two edges cross at most once, no three edges cross at a point). Partition the vertices as $(A, B, C)$ with $|A| = 4$, $|B| = 4$, $|C| = 6$, and set $Y := A \sqcup B$ ($|Y| = 8$). Decompose $\operatorname{cr}(D)$ into three disjoint sectors:
- $X_{AB} := \operatorname{cr}(D[A, B])$ and $F := X_{AB} - 4$ (by Kleitman 1970, $\operatorname{cr}(K_{4, 4}) = 4$, so $F \ge 0$);
- $M_C := \operatorname{cr}(E(C, Y), E(A, B)) = \sum_{i \in C} M_{\{i\}}$, with per-vertex deficits $w_i := 8 - M_{\{i\}}$ and $W_C := \sum_{i \in C} w_i = 48 - M_C$;
- $\operatorname{Cr}_C := \operatorname{cr}(D[C, Y]) = \sum_{\{i, j\} \subset C} c_{ij}$, where $c_{ij} := \operatorname{cr}(D[\{i\}, Y], D[\{j\}, Y])$, and $E_C := \operatorname{Cr}_C - 72$ (by Kleitman 1970, $\operatorname{cr}(K_{6, 8}) = 72$, so $E_C \ge 0$).

Summing the three sectors yields the exact identity
$$
\operatorname{cr}(D) \;=\; X_{AB} + M_C + \operatorname{Cr}_C \;=\; (4 + F) + (48 - W_C) + (72 + E_C) \;=\; 124 + F + E_C - W_C. \tag{1}
$$
Thus $\operatorname{cr}(D) \le 123$ holds if and only if $W_C \ge F + E_C + 1$ (equivalently $\sum_{\{i, j\} \subset C} c_{ij} \le 71 + W_C - F$).

### Lemma 2.1 ($C_4$ Single-Crossing Lemma — Exact Equality of Crossing Counts and $\mathbb{F}_2$ Parities)
*In every good drawing on $S^2$, every $4$-cycle $C_4 = (v_1, v_2, v_3, v_4)$ has at most one self-crossing. Consequently, in every good drawing $D$ of $K_{m, 4, 4}$ on $S^2$, every $K_{2, 2}$ subgraph and every $K_{2, 1, 1}$ subgraph has crossing count in $\{0, 1\}$, identically equal to its crossing parity modulo $2$.*

**Proof.** A $4$-cycle $C_4 = (v_1, v_2, v_3, v_4)$ has only two pairs of non-adjacent edges, $\{e_{12}, e_{34}\}$ and $\{e_{23}, e_{41}\}$. Suppose for contradiction that both pairs cross: $e_{12} \cap e_{34} = \{X\}$ and $e_{23} \cap e_{41} = \{Y\}$. By goodness, adjacent edges do not cross and each pair crosses at most once, so $X \neq Y$ are the sole crossings among the four edges. Deleting $X$ and $Y$ decomposes $C_4$ into four pairwise internally disjoint simple arcs connecting $X$ to $Y$, containing $v_1, v_2, v_3, v_4$ respectively. Because $e_{12}$ ($v_1 - X - v_2$) and $e_{34}$ ($v_3 - X - v_4$) cross transversely at $X$, the four arcs leave $X$ in cyclic order $(v_1, v_3, v_2, v_4)$ (up to sphere reflection). Since these four arcs are pairwise internally disjoint on $S^2$, they arrive at $Y$ in the reverse cyclic order $(v_1, v_4, v_2, v_3)$. In $(v_1, v_4, v_2, v_3)$, however, the two halves $v_1, v_4$ of $e_{41}$ are adjacent and the two halves $v_2, v_3$ of $e_{23}$ are adjacent, contradicting transverse crossing of $e_{41}$ and $e_{23}$ at $Y$. Thus $\operatorname{cr}(C_4) \in \{0, 1\}$. Since every $K_{2, 2}$ is a $4$-cycle and every $K_{2, 1, 1}$ consists of a $4$-cycle plus one chord adjacent to all four edges of the $4$-cycle (hence crossing none of them), every $K_{2, 2}$ and every $K_{2, 1, 1}$ has crossing count in $\{0, 1\}$, equal to its $\mathbb{F}_2$ parity. $\square$

### Lemma 2.2 (Rotation-System Crossing Parity & Witness-Octahedron Identities)
*In any good spherical drawing on $S^2$:*
1. *(Classical $K_{2, 3}$ Parity):* *For any $K_{2, 3}$ on $\{u, v\} \times \{x, y, z\}$, the crossing number satisfies $\operatorname{cr}(K_{2, 3}) \equiv 1 \oplus \operatorname{ori}(\pi_u, x, y, z) \oplus \operatorname{ori}(\pi_v, x, y, z) \pmod 2$.*
2. *(Mixed $K_{2, 1, 1}$ Parity):* *For any $K_{2, 1, 1}$ on $\{x_1, x_2\}, \{y\}, \{z\}$ with edge $yz$, its unique crossing indicator $q_{\mathrm{mix}}(x_1, x_2; y, z) \in \{0, 1\}$ equals $1$ iff $\operatorname{ori}(\pi_y, z, x_1, x_2) = \operatorname{ori}(\pi_z, y, x_1, x_2)$.*
3. *(Witness-Octahedron Identity on $K_{2, 2, 1}$):* *For any $K_{2, 2, 1}$ on $\{x_1, x_2\}, \{y_1, y_2\}, \{w\}$, the pure $K_{2, 2}$ crossing indicator $q_{\mathrm{pure}}(x_1, x_2; y_1, y_2)$ satisfies*
   $$
   q_{\mathrm{pure}}(x_1, x_2; y_1, y_2) \;=\; \bigl(1 \oplus \operatorname{ori}(\pi_{x_1}, y_1, y_2, w) \oplus \operatorname{ori}(\pi_{x_2}, y_1, y_2, w)\bigr) \oplus q_{\mathrm{mix}}(x_1, x_2; y_1, w) \oplus q_{\mathrm{mix}}(x_1, x_2; y_2, w).
   $$

**Proof.**
1. View $K_{2, 3}$ on $\{u, v\} \times \{x, y, z\}$ as three paths $P_x, P_y, P_z$ from $u$ to $v$. Under any generic homotopy of these three paths on $S^2$ that fixes small endpoint stubs at $u, v$ (preserving $\pi_u, \pi_v$) while allowing interiors to pass across vertices and edges, tangencies preserve crossing parity, and passing an interior point of $P_x$ across the closed cycle $P_y \cup P_z$ (including across $u$ or $v$, where $P_y \cup P_z$ has degree $2$) changes the number of crossings between $P_x$ and $P_y \cup P_z$ by an even integer. When $\pi_u, \pi_v$ induce opposite cyclic orders on $\{x, y, z\}$, $K_{2, 3}$ embeds planarly ($\operatorname{cr} = 0$, even); reversing one stub introduces a single crossing ($\operatorname{cr} = 1$, odd).
2. Applying (1) to the three paths $y - x_1 - z$, $y - x_2 - z$, and $y - z$ connecting $y$ and $z$ (since $y - z$ cannot cross its adjacent edges, all crossings of the three paths lie in $K_{2, 1, 1}$) gives $q_{\mathrm{mix}}(x_1, x_2; y, z) = 1 \oplus \operatorname{ori}(\pi_y, z, x_1, x_2) \oplus \operatorname{ori}(\pi_z, y, x_1, x_2)$ — noting that replacing the third path $y - z$ reverses the sense of opposite vs. same order, specifically if $(z, x_1, x_2)$ is positive at $y$ and negative at $z$ then the three paths embed planarly with $0$ crossings, so $q_{\mathrm{mix}} = 1 \iff \operatorname{ori}(\pi_y, z, x_1, x_2) = \operatorname{ori}(\pi_z, y, x_1, x_2)$.
3. Applying (1) to the $K_{2, 3}$ on $\{x_1, x_2\} \times \{y_1, y_2, w\}$ decomposes its crossings mod $2$ into the pure $K_{2, 2}$ on $\{x_1, x_2\} \times \{y_1, y_2\}$ plus the two mixed $K_{2, 1, 1}$'s on $\{x_1, x_2\} \times \{y_1, w\}$ and $\{x_1, x_2\} \times \{y_2, w\}$ (by Lemma 2.1, each crossing count is in $\{0, 1\}$ and equals its mod-$2$ parity). $\square$

### Lemma 2.3 (Jordan-Curve Lemma J1 on $K_{2, 2, 2}$, `s2-j1`; cf. `[1-ref]` #79)
*In any good spherical drawing $D$ of $K_{2, 2, 2}$ on $A_2 \sqcup B_2 \sqcup C_2$ on $S^2$ whose $12$ mixed $K_{2, 1, 1}$ subgraphs are all crossing-free ($p_{\mathrm{mix}} = 0$), the $3$ pure $K_{2, 2}$ crossing counts satisfy $p_{\mathrm{pure}} \in \{0, 3\}$.*

**Proof (4 lines).** Suppose $p_{\mathrm{mix}} = 0$ and $p_{\mathrm{pure}} \ge 1$; without loss of generality, $K_{2, 2}(A_2, B_2)$ has a crossing, which by Lemma 2.1 is unique (say $(a_0, b_0) \times (a_1, b_1)$ at $x$). Planarizing $K_{2, 2}(A_2, B_2)$ gives $V = 5, E = 6$ and by Euler's formula $F = 3$ faces: two triangles missing two vertices each and one open disk face $F_3$ whose boundary walk visits $x$ twice; passing to the closed-disk parameterization $\mathbb{D} \to \overline{F_3}$ places $(a_0, a_1, b_0, b_1)$ in cyclic order on $\partial \mathbb{D}$ (with $a_0, a_1$ adjacent and $b_0, b_1$ adjacent). Because $p_{\mathrm{mix}} = 0$, both $c_0, c_1$ and all $8$ edges from $\{c_0, c_1\}$ to $A_2 \cup B_2$ lift into $\mathbb{D}$, where the $4$ edges from $c_0$ divide $\mathbb{D}$ into $4$ sectors $R_{AA}, R_{AB}, R_{BB}, R_{BA}$. If $c_1 \in R_{AA}$, any curve in $\mathbb{D}$ from $c_1$ to $b_0$ crosses $(c_0, a_0)$ or $(c_0, a_1)$, contradicting $p_{\mathrm{mix}} = 0$ (and symmetrically $c_1 \notin R_{BB}$); if $c_1 \in R_{AB}$, $(c_1, a_0)$ must cross $(c_0, a_1)$ ($p_{AC} = 1$) and $(c_1, b_1)$ must cross $(c_0, b_0)$ ($p_{BC} = 1$), forcing $p_{\mathrm{pure}} = 3$ (and symmetrically for $c_1 \in R_{BA}$). $\square$

### Lemma 2.4 (Inline Reversed-Pair Peeling — $c_{ij} \ge 1$ for Every Pair in $C$)
*Let $D$ be any good spherical drawing of $K_{4, 4, 6}$. If some pair $\{u, v\} \subset C$ satisfies $c_{uv} = 0$, then $\operatorname{cr}(D) \ge 124$. Consequently, any counterexample $D$ with $\operatorname{cr}(D) \le 123$ satisfies $c_{ij} \ge 1$ for all $15$ pairs $\{i, j\} \subset C$.*

**Proof.** Suppose $c_{uv} = 0$ for some $\{u, v\} \subset C$.
1. For every $3$-element subset $T \subset Y = A \sqcup B$, the induced $K_{2, 3}$ on $\{u, v\} \times T$ has $0$ crossings (even), so by $K_{2, 3}$ rotation parity the cyclic rotations $\pi_u|_T$ and $\pi_v|_T$ are opposite. Hence $\pi_v|_Y = (\pi_u|_Y)^{\mathrm{rev}}$; in particular, $\pi_v|_A = (\pi_u|_A)^{\mathrm{rev}}$ and $\pi_v|_B = (\pi_u|_B)^{\mathrm{rev}}$.
2. *(Reversed-pair mixed-crossing lower bound $M_{\{u\}} + M_{\{v\}} \ge 16$, `[1-ref]` #90 Theorem 1):* For every $b \in B$ and every $3$-subset $A_3 \subset A$, the induced $K_{3, 3}$ on $\{u, v, b\} \times A_3$ has odd crossing number $\equiv 1 \pmod 2$ (Kleitman 1970 / Tutte 1970). Because $\pi_v|_{A_3} = (\pi_u|_{A_3})^{\mathrm{rev}}$, the $K_{2, 3}$ on $\{u, v\} \times A_3$ has even crossing number, so the crossings between $E(\{u, v\}, A_3)$ and $E(b, A_3)$ are odd, hence $\ge 1$. Therefore the graph $G_b$ on vertex set $A$ ($|A| = 4$) whose edges are pairs $\{a, a'\} \subset A$ with zero crossings between $E(\{u, v\}, \{a, a'\})$ and $E(b, \{a, a'\})$ is triangle-free. By Mantel's Theorem (1907), $|E(G_b)| \le \lfloor 4^2 / 4 \rfloor = 4$, so $b$ contributes at least $\binom{4}{2} - 4 = 2$ mixed crossings in $M_{A; BC}(\{u, v\})$. Summing over all $4$ vertices $b \in B$ gives $M_{A; BC}(\{u, v\}) \ge 4 \cdot 2 = 8$. Symmetrically, summing over all $4$ vertices $a \in A$ gives $M_{B; AC}(\{u, v\}) \ge 8$, whence $M_{\{u\}} + M_{\{v\}} \ge 16$.
3. For each of the $4$ remaining vertices $w \in C \setminus \{u, v\}$, the induced $K_{3, 8}$ on $\{u, v, w\} \times Y$ has at least $\operatorname{cr}(K_{3, 8}) = 12$ crossings (Kleitman 1970; also directly by Mantel on $\{u, v, w\} \times Y$ as in `[1-ref]` #93 Lemma 1(1), giving $c_{uw} + c_{vw} \ge \binom{8}{2} - \lfloor 8^2/4 \rfloor = 12$). Since $c_{uv} = 0$, $c_{uw} + c_{vw} \ge 12$ for all $4$ vertices $w \in C \setminus \{u, v\}$.
4. Finally, $D - \{u, v\}$ is a good spherical drawing of $K_{4, 4, 4}$, so $\operatorname{cr}(D - \{u, v\}) \ge 60$ by `[1-ref]` #61 (unconditional pure `s2-j1` LRAT). Summing the disjoint crossing sets gives
   $$
   \operatorname{cr}(D) \;=\; \operatorname{cr}(D - \{u, v\}) + (M_{\{u\}} + M_{\{v\}}) + c_{uv} + \sum_{w \in C \setminus \{u, v\}} (c_{uw} + c_{vw}) \;\ge\; 60 + 16 + 0 + 4 \cdot 12 \;=\; 124. \qquad \square
   $$

---

## Section 3. Exhaustive $\mathbb{F}_2$-Parity Classification of $K_{4, 4}$ and Pure `s2-j1` `lrat-check` Orbit Certificates ($X_{AB} \le 9$)

### Theorem 2 (Exact $\mathbb{F}_2$-Parity Classification of $K_{4, 4}$ for $X_{AB} \le 9$)
Let $D_0$ be any good spherical drawing of $K_{4, 4}$ on parts $A = \{0, 1, 2, 3\}$ and $B = \{0, 1, 2, 3\}$, with vertex cyclic rotations $r_A = (\pi_{a_0}, \dots, \pi_{a_3}) \in \{0, \dots, 5\}^4$, $r_B = (\pi_{b_0}, \dots, \pi_{b_3}) \in \{0, \dots, 5\}^4$, and $K_{2, 2}$-crossing indicator vector $x \in \mathbb{F}_2^{36}$ indexed by the $36$ $K_{2, 2}$ subgraphs $Q = (\{a_1, a_2\}, \{b_1, b_2\})$. By Lemma 2.1, $X_{AB} = \operatorname{wt}(x)$ identically. Then:
1. The vector $x \in \mathbb{F}_2^{36}$ satisfies the $48$ $K_{2, 3}$/$K_{3, 2}$ parity equations
   $$
   x(\{a_1, a_2\}, \{b_1, b_2\}) \oplus x(\{a_1, a_2\}, \{b_1, b_3\}) \oplus x(\{a_1, a_2\}, \{b_2, b_3\}) \;=\; 1 \oplus \operatorname{ori}(\pi_{a_1}, b_1, b_2, b_3) \oplus \operatorname{ori}(\pi_{a_2}, b_1, b_2, b_3)
   $$
   (and symmetrically for all $24$ $K_{3, 2}$ subgraphs) together with the $16$ $K_{3, 3}$ odd-parity equations $\bigoplus_{Q \subset A_3 \times B_3} x(Q) = 1$.
2. Over $\mathbb{F}_2$, this $64 \times 36$ linear system has exact rank $27$ and nullity $9$ ($512$ solutions per rotation system), and every solution has Hamming weight $w_1 = \operatorname{wt}(x) \ge 4$ (since $4 w_1 = \sum_{K_{3,3}} (\text{odd} \ge 1) \ge 16$).
3. Under the full symmetry group $G = ((S_4 \times S_4) \rtimes C_2) \times C_2$ (where $S_4 \times S_4$ permutes $A$ and $B$, the semidirect factor $C_2$ swaps $A \leftrightarrow B$ by conjugating the two $S_4$ factors, and the direct factor $C_2$ reflects $S^2$) of order $|G| = 24 \cdot 24 \cdot 2 \cdot 2 = 2{,}304$, the $6^8 = 1{,}679{,}616$ rotation systems of $K_{4, 4}$ partition into **exactly $875$ canonical rotation orbits** (exhaustiveness certified by the exact orbit-stabilizer identity $\sum_{i=1}^{875} |G| / |\operatorname{Aut}(r_A^{(i)}, r_B^{(i)})| = 1{,}679{,}616 = 6^8$).
4. Across all $875$ rotation orbits, deduplicating the $\mathbb{F}_2$ parity solutions $x$ of weight $w_1 \in \{4, 5, 6, 7, 8, 9\}$ under $\operatorname{Aut}(r_A, r_B)$ yields **exact symmetry-reduced orbit counts**:
   | Crossing Count $X_{AB} = w_1$ | $F = X_{AB} - 4$ | Raw Parity Solutions (over 875 rot orbits) | Unique $(r_A, r_B, x)$ Orbits |
   | :---: | :---: | :---: | :---: |
   | $4$ | $0$ | $5$ | **`5`** |
   | $5$ | $1$ | $5$ | **`5`** |
   | $6$ | $2$ | $29$ | **`29`** |
   | $7$ | $3$ | $83$ | **`83`** |
   | $8$ | $4$ | $274$ | **`241`** |
   | $9$ | $5$ | $621$ | **`582`** |
   | **Total ($4 \le X_{AB} \le 9$)** | **$0 \le F \le 5$** | **$1{,}017$** | **`945`** |

**Proof.** Verified exhaustively in pure integer arithmetic (`145 ms`) in Section 2 of `verify_k446_exact_classical_124_unconditional_lrat.py`. For every rotation orbit, the verifier independently checks that every nullspace basis vector annihilates all $64$ equations, that the particular solution $x_0$ satisfies all $64$ equations, that zero solutions have weight $w_1 \le 3$, and that the $\operatorname{Aut}(r_A, r_B)$-orbits of the unique representatives partition the raw solution set identically. *(Note: Even if one relaxed Lemma 2.1 to allow double-crossed $K_{2, 2}$'s with $X_{AB} = w_1 + 2 w_2$, all $64$ equations remain valid mod-$2$ congruences on $x(Q) = c(Q) \bmod 2$.)* $\square$

### Theorem 3 (Pure `s2-j1` `lrat-check`-Verified $K_{1, 4, 4}$ and $K_{3, 4, 4}$ Bounds Across All `945` Orbits)
Let $D$ be any good spherical drawing of $K_{m, 4, 4}$ ($m \ge 3$) whose $K_{4, 4}$ base subdrawing $D[A, B]$ has $X_{AB} = 4 + F$ crossings with $F \in \{0, 1, 2, 3, 4, 5\}$ (so up to $G$-symmetry its $(r_A, r_B, x)$ is one of the $945$ orbits of Theorem 2). Then:
1. **(Single-Apex $K_{1, 4, 4}$ Weight Caps):** Every apex $u \in C$ satisfies $w_u = 8 - M_{\{u\}} \le w_{\max}(F)$, where
   $$
   w_{\max}(0) = 0,\quad w_{\max}(1) = 1,\quad w_{\max}(2) = 2,\quad w_{\max}(3) = 3,\quad w_{\max}(4) = 4,\quad w_{\max}(5) = 4.
   $$
   (In particular, for $F = 5$, $w_u \le 4 < 5$, strictly beating the generic $w_u \le F$ bound of `[1-ref]` #79!)
2. **(3-Apex $K_{3, 4, 4}$ Coupled Lower Bounds):** Every triple $T = \{u, v, t\} \subset C$ with sorted weights $(w_a, w_b, w_c)$ ($w_a \ge w_b \ge w_c$) satisfies $\operatorname{Cr}_3(T) := c_{uv} + c_{ut} + c_{vt} \ge \tau_F(a, b, c)$ whenever $(w_a, w_b, w_c) \ge (a, b, c)$ componentwise, for the exact certified table:
   - **$F = 1$ ($X_{AB} = 5$, `5` orbits):** $\tau_1(1, 1, 1) = 22$, $\tau_1(1, 1, 0) = 16$, $\tau_1(1, 0, 0) = 15$, $\tau_1(0, 0, 0) = 15$.
   - **$F = 2$ ($X_{AB} = 6$, `29` orbits):** $\tau_2(1, 1, 1) = 19$, $\tau_2(1, 1, 0) = 15$, $\tau_2(2, 1, 0) = 17$, $\tau_2(2, 1, 1) = 20$, $\tau_2(2, 2, 0) = 20$, $\tau_2(2, 2, 1) = 22$, $\tau_2(2, 2, 2) = 24$.
   - **$F = 3$ ($X_{AB} = 7$, `83` orbits):** $\tau_3(1, 1, 1) = 16$, $\tau_3(1, 1, 0) = 14$, $\tau_3(2, 1, 0) = 15$, $\tau_3(2, 1, 1) = 17$, $\tau_3(2, 2, 0) = 17$, $\tau_3(2, 2, 1) = 19$, $\tau_3(2, 2, 2) = 21$.
   - **$F = 4$ ($X_{AB} = 8$, `241` orbits):** $\tau_4(1, 1, 1) = 16$, $\tau_4(2, 1, 0) = 15$, $\tau_4(2, 1, 1) = 17$, $\tau_4(2, 2, 0) = 17$, $\tau_4(2, 2, 1) = 18$, $\tau_4(2, 2, 2) = 20$.
   - **$F = 5$ ($X_{AB} = 9$, `582` orbits):** $\tau_5(1, 1, 1) = 15$, $\tau_5(2, 1, 1) = 16$, $\tau_5(2, 2, 0) = 16$, $\tau_5(2, 2, 1) = 17$, $\tau_5(2, 2, 2) = 19$.

**Proof & Soundness Audit.**
For each of the $945$ orbits $(r_A, r_B, x)$ of Theorem 2, we pin the $K_{4, 4}$ core of `RotationEncoder((m, 4, 4), k_tot)` ($m \in \{1, 3\}$) by unit clauses fixing all $4 \times 4 = 16$ cyclic-triple orientation literals `ori_lit(a, b1, b2, b3)` around $a \in A$, all $16$ literals `ori_lit(b, a1, a2, a3)` around $b \in B$, and all $36$ crossing parity variables `q_pure[(1, 2, a1, a2, b1, b2)] = x`. By Lemma 2.1, every `q_pure` and `q_mix` variable equals the exact crossing count (`0` or `1`) of its $K_{2, 2}$ or $K_{2, 1, 1}$ subgraph, so:
- On $K_{1, 4, 4}$ ($m = 1$), `all_q = q_pure[AB] ∪ q_mix`, hence $M_{\{0\}} \le 8 - w_{\mathrm{req}}$ implies `sum(q_mix) <= 8 - w_req` and `sum(all_q) <= w_1 + (8 - w_req) = k_tot`. The encoding uses only cyclic-order transitivity and the $36$ exact $K_{2, 2, 1}$ witness-octahedron parity equations (Tier 1, zero `atlas6`).
- On $K_{3, 4, 4}$ ($m = 3$), `all_q = q_C ∪ q_pure[AB] ∪ q_mix`, hence $\operatorname{Cr}_3 \le \mathrm{cr}_{\max}$ and $M_{\{i\}} \le 8 - w_i$ imply `sum(q_C) <= cr_max`, `sum(q_mix(i)) <= 8 - w_i`, and `sum(all_q) <= cr_max + w_1 + sum(8 - w_i) = k_tot`. The encoding uses only cyclic-order transitivity, all witness-octahedron parity equations across all three axes, and the 4-line Jordan-Curve Lemma J1 (`s2-j1`, zero `atlas6`). Whenever two apices in $\{0, 1, 2\}$ have identical weight bounds ($w_0 = w_1$ or $w_1 = w_2$), relabeling those two apices leaves the pinned $K_{4, 4}$ core $(r_A, r_B, x)$ and all crossing sums strictly invariant, so lexicographic ordering `add_lex_le(v_ovars[i], v_ovars[i+1])` is 100% lossless.
- For every orbit $(r_A, r_B, x)$:
  1. We certify $w_u \le w_{\max}(F)$ directly by proving $K_{1, 4, 4}$ with $w_{\mathrm{req}} = w_{\max}(F) + 1$ UNSAT via `lrat-check`.
  2. Whenever an orbit has $w_{\max}^{\mathrm{orb}} = 0$ (no apex can reach $w \ge 1$) or $w_{\max}^{\mathrm{orb}} = 1$ (no apex can reach $w \ge 2$), we **explicitly certify** $K_{1, 4, 4}$ with $w_{\mathrm{req}} = 1$ (resp. $w_{\mathrm{req}} = 2$) UNSAT via `lrat-check`; any `K_{3, 4, 4}` query requiring an apex weight $\ge 1$ (resp. $\ge 2$) is then vacuously UNSAT on that orbit.
  3. Every remaining required `K_{3, 4, 4}` query is proved UNSAT by `cadical --lrat` and independently checked by `lrat-check` (exact output line `"c VERIFIED"`, exit code `0`).

*(Exact Section 3 `lrat-check` verification ledger — verbatim from the end-to-end bare `OMP_NUM_THREADS=1 python3 -B -O -W error` run of `verify_k446_exact_classical_124_unconditional_lrat.py --jobs 2`:)*
- **$w_1 = 4$ ($F = 0$, `5` orbits):** `5/5` orbits 100% `lrat-check VERIFIED` (`w_cap <= 0`, `tiers = {0: 5}`, `5` LRATs, `1,399 KB`, `284 ms`).
- **$w_1 = 5$ ($F = 1$, `5` orbits):** `5/5` orbits 100% `lrat-check VERIFIED` (`w_cap <= 1`, `tiers = {1: 5}`, `25` LRATs, `540,052 KB`, `26,430 ms`).
- **$w_1 = 6$ ($F = 2$, `29` orbits):** `29/29` orbits 100% `lrat-check VERIFIED` (`w_cap <= 2`, `tiers = {0: 2, 1: 8, 2: 19}`, `188` LRATs, `1,749,267 KB`, `76,527 ms`).
- **$w_1 = 7$ ($F = 3$, `83` orbits):** `83/83` orbits 100% `lrat-check VERIFIED` (`w_cap <= 3`, `tiers = {0: 5, 1: 34, 2: 44}`, `498` LRATs, `4,503,378 KB`, `313,710 ms`).
- **$w_1 = 8$ ($F = 4$, `241` orbits):** `241/241` orbits 100% `lrat-check VERIFIED` (`w_cap <= 4`, `tiers = {0: 29, 1: 78, 2: 134}`, `1,230` LRATs, `8,020,856 KB`, `602,911 ms`).
- **$w_1 = 9$ ($F = 5$, `582` orbits):** `582/582` orbits 100% `lrat-check VERIFIED` (`w_cap <= 4`, `tiers = {0: 52, 1: 152, 2: 378}`, `2,828` LRATs, `15,203,956 KB`, `1,126,195 ms`).
- **Total Section 3:** **`4,774 / 4,774` LRAT proofs independently verified by `lrat-check` (exact `"c VERIFIED"` line)** (`30,018,910 KB` total verified LRAT proof data, `2,146,059 ms`). $\square$

*(Remark on Monotonicity / Robustness against $w_2 \ge 1$: Even without invoking Lemma 2.1's $w_2 = 0$ equality, `q_pure[AB] = x`, `q_mix <= M_i`, and `q_C <= Cr_C` remain valid relaxations for all $w_2 \ge 0$, and Section 4B of the verifier confirms in $14$ exact dominance checks that for every $(w_1, w_2 \ge 1)$ with $w_1 + 2 w_2 \le 9$, the certified $w_{\max}$ and $\tau$ bounds at $w_1$ are strictly stronger than those needed by the $K_6$ LP at $F = w_1 + 2 w_2 - 4$.)*

---

## Section 4. Exact Pure-Integer Primal-Dual $K_6$ LP Closure Across All $F \ge 0$ (Proof of Theorem 1)

Let $D$ be any good spherical drawing of $K_{4, 4, 6}$ with $F = X_{AB} - 4 \ge 0$. By Lemma 2.4, we may assume $c_{ij} \ge 1$ for all $15$ pairs $\{i, j\} \subset C$ (otherwise $\operatorname{cr}(D) \ge 124$ immediately). Sort the six apex deficits $w_0 \ge w_1 \ge w_2 \ge w_3 \ge w_4 \ge w_5$ with sum $W_C = \sum_{i=0}^5 w_i$. By (1), if $W_C \le F$ then $\operatorname{cr}(D) = 124 + F + E_C - W_C \ge 124$ immediately; assume therefore $W_C \ge F + 1$ (in particular $w_0 \ge 1$).

1. **Case $F = 0$ ($X_{AB} = 4$):** By Theorem 3(1) ($w_{\max}(0) = 0$; also `[1-ref]` #79 Theorem 1(4)), $w_i \le 0$ for all $i \in C$, so $W_C \le 0 \le F$, giving $\operatorname{cr}(D) \ge 124$.
2. **Case $F \in \{1, 2, 3, 4, 5, 6\}$:**
   - Upper bound on $w_0$: $w_0 \le w_{\max}(F)$ from Theorem 3(1) for $F \in \{1..5\}$ (`1, 2, 3, 4, 4`), and $w_0 \le 6$ for $F = 6$ from `[1-ref]` #79 Theorem 1(4) ($\operatorname{cr}(K_{1, 4, 4}) \ge 12 \implies w_i \le F$).
   - Lossless lower truncation $w_5 \ge -3 w_0$: As proved in `[1-ref]` #79 Section 5A, if any vertex has $w_i < -3 w_0$, replacing $w_i$ by $-3 w_0$ strictly increases $W_C$ while keeping every pair sum $w_j + w_i \le -2 w_0 \le 0$, every triple containing $i$ below all positive triple thresholds, and every $4$-subset sum containing $i$ at most $3 w_0 - 3 w_0 = 0$; hence restricting to $w_5 \ge -3 w_0$ is $100\%$ lossless.
   - For every sorted $6$-tuple $w = (w_0, \dots, w_5)$ with $1 \le w_0 \le w_{\max}(F)$, $w_5 \ge -3 w_0$, and $W_C \ge F + 1$, the $15$ non-negative integer pair crossing counts $c = (c_e)_{e \in E(K_6)}$ satisfy the $57$ linear inequalities $A c \ge b$:
     - **15 Pair inequalities:** $c_{ij} \ge \max(1,\; \operatorname{inv}\Phi_F(w_i + w_j))$, combining Lemma 2.4 ($c_{ij} \ge 1$) with `[1-ref]` #79's certified pure-`s2-j1` coupled table $\Phi_F = \Phi_{1,2,2}^{\mathrm{j1+slot}}[F]$.
     - **20 Triple inequalities:** $c_{ij} + c_{ik} + c_{jk} \ge \max(12,\; \tau_F(w_i, w_j, w_k))$, combining Kleitman's $\operatorname{cr}(K_{3, 8}) = 12$ with Theorem 3(2) (for $F \in \{1..5\}$; pure Kleitman $12$ for $F = 6$).
     - **15 Four-subset inequalities:** For each $S \in \binom{C}{4}$ with $W_S = \sum_{v \in S} w_v$, $\sum_{e \subset S} c_e \ge \max(24,\; 24 + (W_S - F)^+,\; m_4^{\mathrm{unc}}(W_S))$, combining Kleitman's $\operatorname{cr}(K_{4, 8}) = 24$ with `[1-ref]` #61's unconditional $\operatorname{cr}(K_{4, 4, 4}) = 60$ and exact `min_cr_S[0..16]` (plus continuation $24 + \max(17, \lceil 3 W_S^2 / 64 \rceil)$ for $W_S \ge 17$).
     - **6 Five-subset inequalities:** $\sum_{e \subset S} c_e \ge 48$ (Kleitman $\operatorname{cr}(K_{5, 8}) = 48$).
     - **1 Full-$K_6$ inequality:** $\sum_e c_e \ge 72$ (Kleitman $\operatorname{cr}(K_{6, 8}) = 72$).
   - By (1), $\operatorname{cr}(D) \ge 124$ follows from $\sum_{e=0}^{14} c_e \ge T := 72 + W_C - F$. In Section 4C of `verify_k446_exact_classical_124_unconditional_lrat.py`, for every tuple not already closed directly by $\sum_e b_e \ge T$ or $72 \ge T$, an exact rational simplex solver (using reduced integer `(num, den)` pairs with zero floating-point math and zero `/` division) computes an explicit integer denominator $D > 0$ and non-negative integer dual vector $y \in \mathbb{Z}_{\ge 0}^{57}$ which is then **independently verified** by pure integer multiplication (`verify_dual_cert_integer`):
     $$
     \sum_{j=1}^{57} A_{j, e}\, y_j \;\le\; D \quad (\forall\, e \in \{0, \dots, 14\}) \qquad\text{and}\qquad \sum_{j=1}^{57} b_j\, y_j \;>\; D \cdot (T - 1).
     $$
     Since $\sum_e c_e$ is an integer, multiplying $A c \ge b$ by $y \ge 0$ gives $D \sum_e c_e \ge \sum_j b_j y_j > D(T - 1) \implies \sum_e c_e \ge T$, hence $\operatorname{cr}(D) \ge 124$!
   - **Exact Section 4C Closure Summary (ZERO survivors across all $10{,}009$ tuples!):**
     | $F$ | $w_{\max}(F)$ | Tuples with $W_C \ge F + 1$ | Exact Integer Dual LP Certificates Verified | Survivors ($\operatorname{cr} \le 123$) |
     | :---: | :---: | :---: | :---: | :---: |
     | $1$ | $1$ | $12$ | $12$ | **`0`** |
     | $2$ | $2$ | $89$ | $85$ | **`0`** |
     | $3$ | $3$ | $385$ | $265$ | **`0`** |
     | $4$ | $4$ | $1{,}223$ | $416$ | **`0`** |
     | $5$ | $4$ | $993$ | $468$ | **`0`** |
     | $6$ | $6$ | $7{,}307$ | $620$ | **`0`** |
     | **Total ($1 \le F \le 6$)** | — | **$10{,}009$** | **$1{,}866$** | **`0`** |
3. **Case $F \ge 7$:** By the uncoupled $K_{4, 4, 6}$ dual (`[1-ref]` #79 Section 5A, independently re-verified in exact integer arithmetic in Section 4D of our verifier), every good drawing of $K_{4, 4, 6}$ satisfies $W_C - E_C \le 7$ (with the tail $E_C \ge 43$ trivial since $W_C \le 48 \implies W_C - E_C \le 5 \le 7$). Therefore for every $F \ge 7$, $\operatorname{cr}(D) = 124 + F - (W_C - E_C) \ge 124 + F - 7 \ge 124$.

Combining Proposition 1.1 ($\operatorname{cr}(K_{4, 4, 6}) \le 124$) with Cases 1–3 ($\operatorname{cr}(K_{4, 4, 6}) \ge 124$ for all $F \ge 0$) completes the unconditional proof of **$\operatorname{cr}(K_{4, 4, 6}) = 124 = H(4, 4, 6)$**. $\square$

---

## Section 5. Exact Reproducibility & Verification Summary

- **Standalone Verifier:** `verifiers/verify_k446_exact_classical_124_unconditional_lrat.py`
- **AST Hygiene Check:** `floats=[]`, `divs=[]` (zero `ast.Div` `/` operators anywhere in the script), `asserts=[]` (zero `assert` statements), zero personal identifiers or local paths.
- **Command:**
  ```bash
  OMP_NUM_THREADS=1 python3 -B -O -W error verifiers/verify_k446_exact_classical_124_unconditional_lrat.py --jobs 2
  ```
- **Observed Final Pass Summary:** `ALL SECTIONS PASSED 100%! cr(K_{4,4,6}) = 124 = H(4,4,6) UNCONDITIONALLY VERIFIED (4774 LRAT proofs, 30018910 KB LRAT, 1866 exact integer dual LP certs, 2152234 ms)` (exit code `0`, `0` warnings under `-B -O -W error`).
