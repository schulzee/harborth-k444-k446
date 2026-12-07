# Unconditional Exact Classical Crossing Number $\operatorname{cr}(K_{4, 4, 5}) = 92 = H(4, 4, 5)$ via $K_{4, 4}$ $\mathbb{F}_2$-Parity Orbit Decomposition, Pure `s2-j1` `lrat-check` Certificates, Self-Contained Reversed-Pair Peeling, and Exact Integer Primal-Dual Linear Programming

> **AI-Provenance & Review Status:** Generated and audited by AI agents; **zero human peer review yet**. Independent human verification is encouraged.

**Status:** `PROVED [unref]` — Complete unconditional proof of the exact classical crossing number $\operatorname{cr}(K_{4, 4, 5}) = 92 = H(4, 4, 5)$, accompanied by two standalone zero-floating-point-math, zero-division (`ast.Div`-free), zero-`assert`, `lrat-check`-verified scripts (both passing 100% under `OMP_NUM_THREADS=1 python3 -B -O -W error`):
- `verify_k445_exact_classical_92_unconditional_lrat.py` (witness, 4/4 positive SAT calibrations, exhaustive $K_{4,4}$ $\mathbb{F}_2$-parity classification, self-contained Reversed-Pair Peeling, all `940` orbits of $w_1 = 5..9$, and exact integer primal-dual closure for $F \in \{0..5\} \cup \{7..\infty\}$);
- `verify_k445_f6_lrat.py` (companion $F = 6$, $X_{AB} = 10$ closure across all `1,816` orbits of $w_1 \in \{4, 6, 8, 10\}$ with zero Reversed-Pair Peeling needed).

**Scope & Epistemic Boundaries:**
- **New Unconditional Exact Classical Record:** Establishes the **exact classical crossing number**
  $$
  \operatorname{cr}(K_{4, 4, 5}) \;=\; 92 \;=\; H(4, 4, 5),
  $$
  matching Harborth's (1971) conjectured value $H(4, 4, 5) = 2 Z(4, 9) + Z(5, 8) - Z(4, 4) - 2 Z(4, 5) = 64 + 48 - 4 - 16 = 92$ with **zero `[SS]` 2026**, **zero `atlas6.json`**, **zero Zarankiewicz Conjecture**, and **zero external citation of $\operatorname{cr}(K_{3, 4, 4}) = 40$** (proved self-contained for all $F \in \{1..5\}$ in Section 4A!).
- **Main Conjecture:** Full Harborth's Conjecture $\operatorname{cr}(K_{l, m, n}) = H(l, m, n)$ for general $(l, m, n)$ and the standing asymptotic $K_{n, n, n}$ records (`[2-ref]` #66 `0.860268`) remain unchanged.
- **Minimal, Explicitly Isolated Dependency Chain:**
  1. **Classical Bipartite Crossing Numbers (Kleitman 1970, all in the unconditional $\min(m, n) \le 6$ range):** $\operatorname{cr}(K_{3, 3}) = 1$, $\operatorname{cr}(K_{4, 4}) = 4$, $\operatorname{cr}(K_{4, 5}) = 8$, $\operatorname{cr}(K_{3, 8}) = 12$, $\operatorname{cr}(K_{4, 8}) = 24$, $\operatorname{cr}(K_{4, 9}) = 32$, $\operatorname{cr}(K_{5, 8}) = 48$.
  2. **Elementary Spherical Topology (all proved inline in Section 2):** The $C_4$ Single-Crossing Lemma (Lemma 2.1: every $K_{2, 2}$ and $K_{2, 1, 1}$ in a good spherical drawing has crossing count in $\{0, 1\}$, so $w_2 \equiv 0$ identically), the $K_{2, 3}$/$K_{3, 2}$/witness-octahedron $\mathbb{F}_2$ parity equations (Lemma 2.2), $K_{3, 3}$ odd crossing parity (Kleitman 1970 / Tutte 1970), the 4-line Jordan-Curve Lemma J1 (`s2-j1`, Lemma 2.3), and the 5-line Planar-$K_{2, 8}$ Lune Bound (Lemma 2.4: $c_{uv} = 0 \implies M_{\{u\}} + M_{\{v\}} \ge 16$).
  3. **Upstream Certified Unconditional Modules (zero-`atlas6` mathematical proof chain, zero-`[SS]`, `lrat-check`-verified):**
     - `[1-ref]` #61 (`PROOF_K444_FULL_HARBORTH_60_AND_ALL_E_SEMICIRCLE_CAP_LRAT.md`): unconditional $\operatorname{cr}(K_{4, 4, 4}) = 60$, exact `min_cr_S[0..16]`, and the $K_{4, 4, 4}$ continuation $24 + \max(17, \lceil 3 W_4^2 / 64 \rceil)$ for $W_4 \ge 17$. *(Explicit `atlas6` qualification: `#61`'s original executable touched `atlas6.json` solely for $\Phi_{1,2,2}(2) = 0$; substituting `[1-ref]` #79 Section 3A's standalone pure $C_8$ slot-topology proof of $\Phi_{1,2,2}(2) = 0$ mathematically eliminates `atlas6` from the entire proof chain, and neither $K_{4, 4, 5}$ verifier ever loads or touches `atlas6.json`.)*
     - `[1-ref]` #47 / #79 (`PROOF_WALL_E2_SMALL_ORDER_SHARED_BC_S2J1_AND_K446_120_LRAT.md`): unconditional pure `s2-j1` LRAT $\operatorname{cr}(K_{1, 4, 4}) \ge 12$ ($w_i \le F$ at $F = 6, 7$), the coupled $K_{2, 4, 4}$ upper-bound table $\Phi_{1,2,2}^{\mathrm{j1+slot}}[0..6]$, and the $X_{AB}$-free curve $\Phi_{\mathrm{free}}[0..12] = [0, 0, 0, 1, 2, 3, 4, 5, 7, 10, 11, 13, 16]$.
     - `[1-ref]` #107 (`PROOF_K446_EXACT_CLASSICAL_124_UNCONDITIONAL_LRAT.md` + `verify_k446_exact_classical_124_unconditional_lrat.py`, `4,774 / 4,774` `lrat-check`-verified LRAT proofs across all `945` orbits of $w_1 = 4..9$): unconditional single-apex caps $w_{\max}(0..5) = (0, 1, 2, 3, 4, 4)$ and base 3-apex $K_{3, 4, 4}$ lower bounds `K344_SPECS_BY_W1_107`.
  4. **Software & Independent Proof-Checking Artifacts:** Helper encoder module `run_cegar_cadical_harborth.py` (`RotationEncoder` and `CNF`), external SAT solver `cadical` (3.1.0+), and independent LRAT proof checker `lrat-check`. **Every single UNSAT deduction across both verifiers (`2,285` delta LRAT proofs in `verify_k445_exact_classical_92_unconditional_lrat.py` + `1,823` $F = 6$ LRAT proofs in `verify_k445_f6_lrat.py`, layered atop `#107`'s `4,774` base LRAT proofs) is independently verified by `lrat-check` (exact output line `"c VERIFIED"` or `"s VERIFIED"`, exit code `0`, `"NOT VERIFIED"` absent).**

---

## Theorem 1 (Main Theorem — Unconditional Exact Classical Crossing Number of $K_{4, 4, 5}$)

$$
\operatorname{cr}(K_{4, 4, 5}) \;=\; 92 \;=\; H(4, 4, 5).
$$

---

## Section 1. Explicit Exact-Integer Spherical Geodesic Upper Bound ($\operatorname{cr}(K_{4, 4, 5}) \le 92$) and Positive SAT Calibration

**Proposition 1.1.** There exists a good spherical drawing of $K_{4, 4, 5}$ on $S^2$ with exactly $92$ crossings; hence $\operatorname{cr}(K_{4, 4, 5}) \le 92$.

**Proof.** Set $M := 100{,}000$ and place the $13$ vertices of $K_{4, 4, 5}$ at the radial projections onto $S^2$ of the following integer points in $\mathbb{Z}^3 \setminus \{0\}$:
- **Part $A$ ($4$ vertices near $(\pm 1, 0, 0)$):**
  $$
  a_0 = (M, 100, 1),\quad a_1 = (M, 300, 7),\quad a_2 = (-M, -100, 3),\quad a_3 = (-M, -300, 11).
  $$
- **Part $B$ ($4$ vertices near $(0, \pm 1, 0)$):**
  $$
  b_0 = (2, M, 100),\quad b_1 = (13, M, 300),\quad b_2 = (5, -M, 100),\quad b_3 = (17, -M, 300).
  $$
- **Part $C$ ($5$ vertices near $(0, 0, \pm 1)$):**
  $$
  \begin{aligned}
  c_0 &= (100, 3, M), & c_1 &= (300, 19, M), & c_2 &= (500, 31, M), \\
  c_3 &= (-100, 7, -M), & c_4 &= (-300, 23, -M). & &
  \end{aligned}
  $$
Draw each of the $56$ edges $uv$ as the unique shortest great-circle geodesic arc between $u / \|u\|$ and $v / \|v\|$ on $S^2$. Section 1 of `verify_k445_exact_classical_92_unconditional_lrat.py` checks in exact integer arithmetic:
1. All $\binom{13}{3} = 286$ vertex triples $(u, v, w)$ satisfy $\det(u, v, w) \neq 0$ (no antipodal pairs, no vertex on a non-incident edge, no two edges on a common great circle).
2. Across all $1{,}112$ vertex-disjoint edge pairs of $K_{4, 4, 5}$, **exactly $92$ pairs cross** (tested purely via exact integer cross/dot products $(u \times (\pm L)) \cdot n > 0$ and $((\pm L) \times v) \cdot n > 0$ for $L = n_1 \times n_2$).
3. Normalizing each crossing ray by its integer $\gcd$ confirms all $92$ crossing rays are pairwise distinct (no triple crossings).
4. *(Positive SAT Calibration):* Extracting the exact cyclic rotations $(r_A, r_B)$, $K_{4, 4}$ crossing mask $x$ ($X_{AB} = 4$), apex deficits $w_i$, and pairwise crossing counts $c_{ij}$ from this explicit geometric witness, Section 1 (when invoked without `--skip-sec3`) confirms that all four pure `s2-j1` encoders used in Section 3 — `build_k244_enc`, `build_k344_enc`, `build_k444_enc`, and `build_k445_enc(..., deg4_max=exact, enforce_c_ge1=False)` (note that the optimal $92$-crossing witness itself has zero-crossing apex pairs, so `enforce_c_ge1` is set to `False` on the witness calibration while each `c_{ij} >= 1` disjunction clause in Section 3 is checked for exact size `28 = C(8, 2)`) — return **SAT (`rc = 10`)** on true subdrawings of this geometric drawing (`4/4` positive calibrations passed). $\square$

---

## Section 2. Axis-$C$ Decomposition, Spherical Parity Lemmas, and Self-Contained Reversed-Pair Peeling

Every crossing-minimal drawing $D$ of $K_{4, 4, 5}$ on $S^2$ is a good drawing. Partition the vertices as $(A, B, C)$ with $|A| = 4$, $|B| = 4$, $|C| = 5$, and set $Y := A \sqcup B$ ($|Y| = 8$). Decompose $\operatorname{cr}(D)$ into three disjoint sectors:
- $X_{AB} := \operatorname{cr}(D[A, B])$ and $F := X_{AB} - 4 \ge 0$ (Kleitman 1970: $\operatorname{cr}(K_{4, 4}) = 4$);
- $M_C := \operatorname{cr}(E(C, Y), E(A, B)) = \sum_{i \in C} M_{\{i\}}$, with per-vertex deficits $w_i := 8 - M_{\{i\}} \le 8$ and $W_5 := \sum_{i \in C} w_i = 40 - M_C$;
- $\operatorname{Cr}_5 := \operatorname{cr}(D[C, Y]) = \sum_{\{i, j\} \subset C} c_{ij}$, where $c_{ij} := \operatorname{cr}(D[\{i\}, Y], D[\{j\}, Y])$, and $E_5 := \operatorname{Cr}_5 - 48 \ge 0$ (Kleitman 1970: $\operatorname{cr}(K_{5, 8}) = 48$).

Summing the three sectors yields the exact identity
$$
\operatorname{cr}(D) \;=\; X_{AB} + M_C + \operatorname{Cr}_5 \;=\; (4 + F) + (40 - W_5) + (48 + E_5) \;=\; 92 + F + E_5 - W_5. \tag{1}
$$
Thus $\operatorname{cr}(D) \le 91$ holds if and only if $W_5 \ge F + E_5 + 1$ (equivalently $\operatorname{Cr}_5 = \sum_{\{i, j\} \subset C} c_{ij} \le 47 + W_5 - F$).

### Lemma 2.1 ($C_4$ Single-Crossing Lemma — Exact Equality of Crossing Counts and $\mathbb{F}_2$ Parities)
*In every good drawing on $S^2$, every $4$-cycle $C_4 = (v_1, v_2, v_3, v_4)$ has at most one self-crossing. Consequently, in every good drawing $D$ of $K_{m, 4, 4}$ on $S^2$, every $K_{2, 2}$ and every $K_{2, 1, 1}$ subgraph has crossing count in $\{0, 1\}$, identically equal to its crossing parity modulo $2$; in particular, $X_{AB} = w_1$ with $w_2 \equiv 0$.*

**Proof.** A $4$-cycle $(v_1, v_2, v_3, v_4)$ has only two pairs of non-adjacent edges, $\{e_{12}, e_{34}\}$ and $\{e_{23}, e_{41}\}$. If both crossed at distinct points $X \neq Y$, deleting $\{X, Y\}$ would split $C_4$ into four internally disjoint arcs from $X$ to $Y$ containing $v_1, v_2, v_3, v_4$. Transverse crossing at $X$ orders the four arcs leaving $X$ cyclically as $(v_1, v_3, v_2, v_4)$, so non-intersection on $S^2$ forces them to arrive at $Y$ in reverse cyclic order $(v_1, v_4, v_2, v_3)$, in which the two halves $v_1, v_4$ of $e_{41}$ are adjacent and cannot cross $e_{23}$ transversely at $Y$. Since every $K_{2, 2}$ is a $C_4$ and every $K_{2, 1, 1}$ is a $C_4$ plus one chord adjacent to all four edges of the $C_4$, every $K_{2, 2}$ and $K_{2, 1, 1}$ has crossing count in $\{0, 1\}$. $\square$

### Lemma 2.2 (Rotation-System Crossing Parity & Witness-Octahedron Identities)
*In any good spherical drawing on $S^2$:*
1. *(Classical $K_{2, 3}$ Parity):* *On $\{u, v\} \times \{x, y, z\}$, $\operatorname{cr}(K_{2, 3}) \equiv 1 \oplus \operatorname{ori}(\pi_u, x, y, z) \oplus \operatorname{ori}(\pi_v, x, y, z) \pmod 2$.*
2. *(Mixed $K_{2, 1, 1}$ Parity):* *On $\{x_1, x_2\}, \{y\}, \{z\}$ with edge $yz$, $q_{\mathrm{mix}}(x_1, x_2; y, z) = 1 \iff \operatorname{ori}(\pi_y, z, x_1, x_2) = \operatorname{ori}(\pi_z, y, x_1, x_2)$.*
3. *(Witness-Octahedron Identity on $K_{2, 2, 1}$):* *On $\{x_1, x_2\}, \{y_1, y_2\}, \{w\}$,*
   $$
   q_{\mathrm{pure}}(x_1, x_2; y_1, y_2) \;=\; \bigl(1 \oplus \operatorname{ori}(\pi_{x_1}, y_1, y_2, w) \oplus \operatorname{ori}(\pi_{x_2}, y_1, y_2, w)\bigr) \oplus q_{\mathrm{mix}}(x_1, x_2; y_1, w) \oplus q_{\mathrm{mix}}(x_1, x_2; y_2, w).
   $$

**Proof.** (1) Under generic homotopy of the three $u$–$v$ paths fixing endpoint stubs at $u, v$, tangencies and passing a path across the closed cycle of the other two paths change the crossing count mod $2$ by $0$; opposite cyclic triples embed planarly ($\operatorname{cr}=0$), while identical triples realize $\operatorname{cr}=1$. (2) Apply (1) to the three $y$–$z$ paths $y - x_1 - z$, $y - x_2 - z$, and $y - z$. (3) Decompose the $K_{2, 3}$ on $\{x_1, x_2\} \times \{y_1, y_2, w\}$ mod $2$ into its one pure $K_{2, 2}$ and two mixed $K_{2, 1, 1}$'s, using Lemma 2.1. $\square$

### Lemma 2.3 (Jordan-Curve Lemma J1 on $K_{2, 2, 2}$, `s2-j1`; cf. `[1-ref]` #79 & `#107`)
*In any good spherical drawing of $K_{2, 2, 2}$ on $A_2 \sqcup B_2 \sqcup C_2$ on $S^2$ with all $12$ mixed $K_{2, 1, 1}$ subgraphs crossing-free ($p_{\mathrm{mix}} = 0$), the $3$ pure $K_{2, 2}$ crossing counts satisfy $p_{\mathrm{pure}} \in \{0, 3\}$.*

**Proof.** If $p_{\mathrm{mix}} = 0$ and WLOG $K_{2, 2}(A_2, B_2)$ crosses at a unique point $x$ (Lemma 2.1), planarizing $K_{2, 2}(A_2, B_2)$ produces a unique $4$-vertex face $F_3$ whose closed-disk lift $\mathbb{D} \to \overline{F_3}$ places $(a_0, a_1, b_0, b_1)$ cyclically on $\partial \mathbb{D}$. Since $p_{\mathrm{mix}} = 0$, $\{c_0, c_1\}$ and all $8$ edges to $A_2 \cup B_2$ lift into $\mathbb{D}$. The four edges from $c_0$ divide $\mathbb{D}$ into four sectors $R_{AA}, R_{AB}, R_{BB}, R_{BA}$: $c_1 \in R_{AA} \cup R_{BB}$ contradicts $p_{\mathrm{mix}} = 0$, while $c_1 \in R_{AB} \cup R_{BA}$ forces one $A$-crossing and one $B$-crossing, giving $p_{\mathrm{pure}} = 3$. $\square$

### Lemma 2.4 (Planar-$K_{2, 8}$ Lune Bound — Elementary 5-Line Proof of $c_{uv} = 0 \implies M_{\{u\}} + M_{\{v\}} \ge 16$)
*In any good spherical drawing of $K_{2, 4, 4}$ on $A \sqcup B \sqcup \{u, v\}$ with $c_{uv} = 0$, the mixed crossing count satisfies $M_{\{u\}} + M_{\{v\}} \ge 16$ (equivalently $w_u + w_v \le 0$).*

**Proof.** Since $c_{uv} = 0$, the subgraph $H_{uv} = E(u, Y) \cup E(v, Y) \cong K_{2, 8}$ is embedded planarly on $S^2$. Its eight internally disjoint paths $P_y = u - y - v$ ($y \in Y = A \sqcup B$) partition $S^2$ into $8$ lunes bounded by the cyclic order $y_0, y_1, \dots, y_7$ of $Y$ around $u$. Every edge $ab \in E(A, B)$ connects two vertices $y_p, y_q$ on this $8$-cycle while avoiding $\{u, v\}$, hence by the Jordan Curve Theorem separates the two arcs of $C_8$ between $y_p$ and $y_q$ and therefore crosses at least $\operatorname{dist}_{C_8}(p, q) - 1$ internal paths $P_y$ ($y \notin \{a, b\}$). Summing over all $16$ edges $ab \in E(A, B)$ yields
$$
M_{\{u\}} + M_{\{v\}} \;\ge\; \min_{\substack{A \sqcup B = \mathbb{Z}/8\mathbb{Z} \\ |A| = |B| = 4}} \sum_{a \in A,\, b \in B} \bigl(\operatorname{dist}_{C_8}(a, b) - 1\bigr) \;=\; 16,
$$
where the exact minimum over all $\binom{8}{4} = 70$ partitions (verified in Section 4A of the verifier) is $16$, achieved by alternating $(a, b, a, b, a, b, a, b)$ ($4 \cdot (0 + 0 + 2 + 2) = 16$). $\square$

### Corollary 2.5 (Self-Contained Reversed-Pair Peeling for $F \in \{1, 2, 3, 4, 5\}$)
*Let $D$ be any good spherical drawing of $K_{4, 4, 5}$ with $F = X_{AB} - 4 \in \{1, 2, 3, 4, 5\}$. If some pair $\{u, v\} \subset C$ satisfies $c_{uv} = 0$, then $\operatorname{cr}(D) \ge 92$. Consequently, any counterexample $D$ at $F \in \{1, 2, 3, 4, 5\}$ with $\operatorname{cr}(D) \le 91$ satisfies $c_{ij} \ge 1$ for all $10$ pairs $\{i, j\} \subset C$.*

**Proof.** Deleting $\{u, v\}$ yields a good spherical drawing $D_1 = D - \{u, v\}$ of $K_{3, 4, 4}$ with the **exact same** $K_{4, 4}$ subdrawing $D[A, B]$, hence the **exact same** $F \in \{1, 2, 3, 4, 5\}$. Partitioning the crossings of $D$ gives
$$
\operatorname{cr}(D) \;=\; \operatorname{cr}(D_1) + \underbrace{c_{uv}}_{=\,0} + \underbrace{(M_{\{u\}} + M_{\{v\}})}_{\ge\, 16\text{ (Lemma 2.4)}} + \sum_{k \in C \setminus \{u, v\}} \underbrace{(c_{uk} + c_{vk})}_{\ge\, Z(3, 8) = 12} \;\ge\; \operatorname{cr}(D_1) + 16 + 3 \cdot 12 \;=\; \operatorname{cr}(D_1) + 52.
$$
Now $\operatorname{cr}(D_1) = 28 + F - W_3 + \operatorname{Cr}_3$ where $W_3 = \sum_{k \in C \setminus \{u, v\}} w_k$ and $\operatorname{Cr}_3 \ge Z(3, 8) = 12$. If $W_3 \le F$ then $\operatorname{cr}(D_1) \ge 40$ immediately; if $W_3 > F$, Section 4A exhaustively checks all $80$ sorted triples $(w_0, w_1, w_2)$ with $W_3 > F$ across all $F \in \{1..5\}$ (using only `[1-ref]` #79 $\Phi_{j1}[F]$, `[1-ref]` #107 base $K_{3, 4, 4}$ bounds `K344_SPECS_BY_W1_107`, and our single $w_1 = 6$ universal `lrat-check` bound $(2, 2, -1) \le 15 \implies \operatorname{Cr}_3 \ge 16$ from Theorem 3 below) and certifies $\operatorname{cr}(D_1) \ge 42 > 40$ in every case. Hence uniformly $\operatorname{cr}(D_1) \ge 40$ and therefore $\operatorname{cr}(D) \ge 40 + 52 = 92$, excluding every counterexample with $\operatorname{cr}(D) \le 91$. $\square$

*(Note: For $F = 0$, $F = 6$, $F = 7$, and $F \ge 8$, our proofs require **zero** Reversed-Pair Peeling — all use $c_{ij} \ge 0$ directly!)*

---

## Section 3. Exhaustive $K_{4, 4}$ $\mathbb{F}_2$-Parity Orbit Classification and Pure `s2-j1` `lrat-check` Certificates

### Theorem 2 (Exact $\mathbb{F}_2$-Parity Classification of $K_{4, 4}$ for $X_{AB} \le 9$; cf. `[1-ref]` #107)
Under the full symmetry group $G = ((S_4 \times S_4) \rtimes C_2) \times C_2$ ($|G| = 2{,}304$), the $6^8 = 1{,}679{,}616$ rotation systems of $K_{4, 4}$ partition into **exactly $875$ canonical rotation orbits** ($\sum_{i=1}^{875} |G| / |\operatorname{Aut}(r_A^{(i)}, r_B^{(i)})| = 6^8$). Solving the $48$ $K_{2, 3}$/$K_{3, 2}$ + $16$ $K_{3, 3}$-odd $\mathbb{F}_2$ parity equations (rank $27$, nullity $9$, $512$ solutions per orbit) proves $w_1 \le 3$ empty and deduplicates $w_1 \in \{4, 5, 6, 7, 8, 9\}$ into exact unique orbit counts **`[5, 5, 29, 83, 241, 582]`** (`945` total; raw counts `[5, 5, 29, 83, 274, 621]`). Independently re-verified in pure integer arithmetic (`130 ms`) in Section 2 of `verify_k445_exact_classical_92_unconditional_lrat.py`. $\square$

### Theorem 3 (Pure `s2-j1` `lrat-check`-Verified Delta Certificates on $w_1 = 5, 6, 7, 8, 9$)
Layered atop `[1-ref]` #107's already `lrat-check`-verified base bounds (`w_max(0..5) = (0, 1, 2, 3, 4, 4)` and `K344_SPECS_BY_W1_107` across all `945` orbits), every orbit $(r_A, r_B, x)$ with $w_1 = 4 + F \in \{5, 6, 7, 8, 9\}$ is dynamically classified via `lrat-check`-verified $K_{1, 4, 4}$, $K_{2, 4, 4}$, $K_{3, 4, 4}$, $K_{4, 4, 4}$, and (for $F = 1$ only) $K_{4, 4, 5}$ pure `s2-j1` UNSAT certificates into one of the $19$ exact branches verified in Section 4B:

1. **$w_1 = 5$ ($F = 1$, `5` orbits — `10` LRAT proofs):**
   - For every orbit: (i) $K_{4, 4, 4}$ with weights $(1, 1, 1, 0)$ and $\operatorname{Cr}_4 \le 35$ is UNSAT (`lrat-check VERIFIED`), proving $\operatorname{Cr}_4(0, 1, 2, 3) \ge 36$; hence in any $K_{4, 4, 5}$ drawing with weights $(1, 1, 1, 0, -1)$ and $\operatorname{Cr}_5 \le 48$, vertex $c_4$ has crossing degree $\deg_5(c_4) := \sum_{i=0}^3 c_{i4} = \operatorname{Cr}_5 - \operatorname{Cr}_4(0, 1, 2, 3) \le 48 - 36 = 12$.
   - (ii) Direct $K_{4, 4, 5}$ with weights $(1, 1, 1, 0, -1)$, $\operatorname{Cr}_5 \le 48$, $\deg_5(c_4) \le 12$, and $c_{ij} \ge 1$ for all $10$ pairs (valid by Corollary 2.5; encoded as single $28$-literal positive clauses) is UNSAT (`lrat-check VERIFIED`, with symmetry breaking restricted strictly to the three weight-$1$ vertices $c_0, c_1, c_2$, never involving $c_4$). This eliminates `(1, 1, 1, 0, -1)`, the unique $F = 1$ LP survivor!
2. **$w_1 = 6$ ($F = 2$, `29` orbits — `98` LRAT proofs):**
   - **`F2_wmax1` (`10` orbits):** $K_{1, 4, 4}$ ($w_{\mathrm{req}} = 2$) UNSAT $\implies w_i \le 1$ (zero extra $K_{3, 4, 4}$ needed beyond `#107`).
   - Remaining `19` orbits ($w_{\max} = 2$): ALL `19` satisfy universal $K_{3, 4, 4}$ UNSAT bounds $(2, 1, -1) \le 14$ and $(2, 2, -1) \le 15$ (the latter also certifying Corollary 2.5!), and partition via `lrat-check` into:
     - **`F2_CaseA` (`12` orbits):** $(2, 0, 0) \le 14$ and $(2, 2, 2) \le 24$ UNSAT.
     - **`F2_CaseC` (`4` orbits):** $(2, 0, 0) \le 14$ UNSAT + $K_{4, 4, 4}$ $(2, 2, 2, -1) \le 36$ and $(2, 2, 2, -2) \le 29$ UNSAT.
     - **`F2_CaseB1` (`2` orbits):** $K_{2, 4, 4}$ $(2, 0) \le 5, (2, 2) \le 9, (2, 1) \le 6$ UNSAT + $K_{3, 4, 4}$ $(2, 2, 2) \le 31, (2, 1, 0) \le 19$ UNSAT (zero $K_{4, 4, 4}$ needed!).
     - **`F2_CaseB2` (`1` orbit):** $K_{3, 4, 4}$ $(2, 2, 2) \le 24$ UNSAT + $K_{4, 4, 4}$ $(2, 2, 0, 0) \le 32$, $(2, 2, 0, -1) \le 30$, $(2, 1, 0, 0) \le 31$ UNSAT.
3. **$w_1 = 7$ ($F = 3$, `83` orbits — `382` LRAT proofs):**
   - **`F3_wmax1` (`39` orbits):** $K_{1, 4, 4}$ ($w_{\mathrm{req}} = 2$) UNSAT $\implies w_i \le 1$.
   - Remaining `44` orbits (each certified $w_{\max} = 2$ via $K_{1, 4, 4}$ $w_{\mathrm{req}} = 3$ UNSAT, or $w_{\max} = 3$) partition via `lrat-check` into:
     - **`F3_norm_w2` (`26`) / `F3_norm_w3` (`5`):** $(2, 1, -1) \le 13$, $(2, 0, 0) \le 14$, $(2, 1, 1) \le 17$, $(2, 2, -1) \le 15$, $(2, 2, 2) \le 21$ UNSAT (plus $7$ minimal $w_3$ queries for `w3`).
     - **`F3_sp_w2` (`5`) / `F3_sp_w3` (`7`):** $(2, 2, -1) \le 15$, $(2, 0, 0) \le 14$, $(2, 1, 1) \le 18$, $(2, 2, 0) \le 17$, $(2, 2, 1) \le 20$ UNSAT (plus $6$ minimal $w_3$ queries for `w3`).
     - **`F3_orb1_w3` (`1` orbit):** $(2, 2, -1) \le 14$, $(2, 0, 0) \le 14$, $(2, 1, 0) \le 15$, $(2, 1, 1) \le 18$, $(2, 2, 0) \le 17$, $(2, 2, 1) \le 20$, $(2, 2, 2) \le 22$ UNSAT + $13$ $w_3$ queries UNSAT.
4. **$w_1 = 8$ ($F = 4$, `241` orbits — `457` LRAT proofs):**
   - **`F4_wmax1` (`107` orbits):** $K_{1, 4, 4}$ ($w_{\mathrm{req}} = 2$) UNSAT.
   - **`F4_wmax2` (`93` orbits):** $(2, 2, 1) \le 18$ UNSAT and $K_{1, 4, 4}$ ($w_{\mathrm{req}} = 3$) UNSAT.
   - **`F4_wmax4` (`41` orbits, covering both $w_{\max} = 3$ and $w_{\max} = 4$):** $(2, 2, 1) \le 18$, $(3, 1, 0) \le 15$, $(3, 1, 1) \le 17$, $(3, 2, 0) \le 17$ UNSAT.
5. **$w_1 = 9$ ($F = 5$, `582` orbits — `1,338` LRAT proofs):**
   - **`F5_wmax1` (`204` orbits):** $K_{1, 4, 4}$ ($w_{\mathrm{req}} = 2$) UNSAT.
   - **`F5_wmax2` (`257` orbits):** $(2, 1, 0) \le 14$, $(2, 2, 1) \le 17$ UNSAT and $K_{1, 4, 4}$ ($w_{\mathrm{req}} = 3$) UNSAT.
   - **`F5_wmax4` (`121` orbits, covering both $w_{\max} = 3$ and $w_{\max} = 4$):** $(2, 1, 0) \le 14$, $(2, 2, 1) \le 17$, $(3, 2, 0) \le 16$ UNSAT.

**Total Delta Section 3 (`w_1 = 5..9`):** **`2,285 / 2,285` LRAT proofs independently verified by `lrat-check`** (see Section 5 for the exact verbatim single-invocation verification ledger). $\square$

### Theorem 4 (Companion Unconditional $F = 6$ ($X_{AB} = 10$) Closure — `verify_k445_f6_lrat.py`)
Let $D$ be any good spherical drawing of $K_{4, 4, 5}$ with $F = 6$ ($X_{AB} = 10$). Using `[1-ref]` #79's $\Phi_{j1}[6]$ and $w_i \le 6$ with $c_{ij} \ge 0$ (**zero Reversed-Pair Peeling needed**), Section 4A of `verify_k445_f6_lrat.py` certifies that the baseline $K_5$ LP leaves strictly $3$ surviving weight $5$-tuples — `(2, 2, 2, 2, -1)`, `(2, 2, 2, 1, 0)`, and `(2, 2, 1, 1, 1)` (all at $W_5 = 7$). By Lemma 2.1 ($w_2 \equiv 0$), an actual good spherical drawing at $F = 6$ requires only the $w_1 = 10$ layer (`1,541` unique orbits); as a conservative extra robustness check beyond Lemma 2.1, `verify_k445_f6_lrat.py` additionally verifies the $w_1 \in \{4, 6, 8\}$ layers (`5, 29, 241` orbits — `1,816` orbits total), closing 100% of orbits via a 3-tier pure `s2-j1` `lrat-check` cascade (`1,823 / 1,823` LRAT proofs verified, `1,459,925 KiB` [`1.39 GiB`], `93–165s`):
- **Tier 0 (`744` orbits):** $K_{1, 4, 4}$ ($w_{\mathrm{req}} = 2$) UNSAT $\implies w_i \le 1 \implies W_5 \le 5 < 6 = F \implies \operatorname{cr}(D) \ge 93 > 92$ trivially.
- **Tier 1 (`1,065` orbits):** $K_{2, 4, 4}$ with weights $(2, 2)$ and $c_{uv} \le 6$ UNSAT $\implies c_{uv} \ge 7$ on every $(2, 2)$ pair, closing all $F = 6$ tuples to $\operatorname{cr}(D) \ge 92$ via exact integer dual LP certificates.
- **Tier 2 (`7` orbits: `3` at $w_1 = 6$, `3` at $w_1 = 8$, `1` at $w_1 = 10$):** $K_{3, 4, 4}$ $(2, 2, 2) \le 18$ UNSAT AND $(2, 1, 1) \le 14$ UNSAT, closing all $F = 6$ tuples to $\operatorname{cr}(D) \ge 92$ via exact integer dual LP certificates (`342` exact integer dual LP certificates verified in total across Tiers 1 and 2). $\square$

---

## Section 4. Exact Pure-Integer Primal-Dual $K_5$ LP Closure Across All $F \ge 0$ (Proof of Theorem 1)

Let $D$ be any good spherical drawing of $K_{4, 4, 5}$ with $F = X_{AB} - 4 \ge 0$, and sort the five apex deficits $w_0 \ge w_1 \ge w_2 \ge w_3 \ge w_4$ with $W_5 = \sum_{i=0}^4 w_i$. By (1), if $W_5 \le F$ then $\operatorname{cr}(D) = 92 + F + E_5 - W_5 \ge 92$ immediately; assume therefore $W_5 \ge F + 1$ (so $w_0 \ge 1$). Notice that $W_5 \ge F + 1$ and $w_i \le w_0$ imply the **exact lossless lower bound**
$$
w_4 \;=\; W_5 - (w_0 + w_1 + w_2 + w_3) \;\ge\; F + 1 - 4 w_0,
$$
requiring zero heuristic truncation!

1. **Case $F = 0$ ($X_{AB} = 4$):** By `[1-ref]` #107 (`w_max(0) = 0`), $w_i \le 0$ for all $i \in C$, so $W_5 \le 0 = F \implies \operatorname{cr}(D) \ge 92$.
2. **Case $F \in \{1, 2, 3, 4, 5\}$:** By Corollary 2.5, we may assume $c_{ij} \ge 1$ for all $10$ pairs $\{i, j\} \subset C$. On each of the $19$ orbit branches of Theorem 3, the $10$ non-negative integer pair crossing counts $c = (c_e)_{e \in E(K_5)}$ satisfy $A c \ge b$ consisting of $10$ pair inequalities (combining $c_{ij} \ge 1$, `[1-ref]` #79 $\Phi_{j1}[F]$, and any branch $K_{2, 4, 4}$ bounds), $10$ triple inequalities (combining Kleitman $\operatorname{cr}(K_{3, 8}) = 12$, `[1-ref]` #107 base bounds, and branch $K_{3, 4, 4}$ bounds), $5$ four-subset inequalities (combining Kleitman $\operatorname{cr}(K_{4, 8}) = 24$, `[1-ref]` #61's $\operatorname{cr}(K_{4, 4, 4}) = 60$ and `min_cr_S`, and any branch $K_{4, 4, 4}$ bounds), and $1$ full-$K_5$ inequality $\sum_e c_e \ge 48$ (Kleitman $\operatorname{cr}(K_{5, 8}) = 48$).
   - By (1), $\operatorname{cr}(D) \ge 92$ follows from $\sum_{e=0}^9 c_e \ge T := 48 + W_5 - F$.
   - For every tuple across all $19$ branches not immediately closed by $\sum_e b_e \ge T$ or $48 \ge T$, an exact rational simplex solver (`solve_dual_cert_k5_exact`, zero floats, zero `/`) computes an integer denominator $D > 0$ and dual vector $y \in \mathbb{Z}_{\ge 0}^{26}$ independently verified by pure integer multiplication (`verify_dual_cert_k5_integer`):
     $$
     \sum_{j=1}^{26} A_{j, e}\, y_j \;\le\; D \quad (\forall\, e \in \{0, \dots, 9\}) \qquad\text{and}\qquad \sum_{j=1}^{26} b_j\, y_j \;>\; D \cdot (T - 1).
     $$
   - Section 4B of `verify_k445_exact_classical_92_unconditional_lrat.py` verifies all $1{,}482$ branch-tuples (`780` exact integer dual LP certificates), closing $100\%$ of all $18$ branches at $F \in \{2, 3, 4, 5\}$ with **zero survivors**, and leaving strictly the single $F = 1$ tuple `(1, 1, 1, 0, -1)` — which is directly eliminated on all $5/5$ orbits by Theorem 3(1)'s $K_{4, 4, 5}$ `lrat-check` proof!
3. **Case $F = 6$ ($X_{AB} = 10$):** Closed unconditionally to $\operatorname{cr}(D) \ge 92$ by Theorem 4 (`verify_k445_f6_lrat.py`, `min_c = 0`).
4. **Case $F = 7$ ($X_{AB} = 11$):** By `[1-ref]` #79 ($\operatorname{cr}(K_{1, 4, 4}) \ge 12$), $w_0 \le F = 7$. Using only `[1-ref]` #47/#79's $X_{AB}$-free curve $\Phi_{\mathrm{free}}[0..12]$, `[1-ref]` #61's $K_{4, 4, 4}$ bounds, and Kleitman's bipartite bounds with $c_{ij} \ge 0$ (`min_c = 0`), Section 4C certifies all $3{,}509$ lossless tuples with $W_5 \ge 8$ to $\operatorname{cr}(D) \ge 92$ (`252` exact integer dual LP certificates, `0` survivors).
5. **Case $F \ge 8$ ($X_{AB} \ge 12$):** Unconditionally $w_i = 8 - M_{\{i\}} \le 8$ for every $i \in C$. Using only the $F$-independent constraints $c_{ij} \ge \operatorname{inv}\Phi_{\mathrm{free}}(w_i + w_j)$ (`min_c = 0`), $\operatorname{Cr}_3 \ge 12$, $\operatorname{Cr}_4(S) \ge m_4^{\mathrm{unc}}(W_4(S))$ (`[1-ref]` #61), and $\operatorname{Cr}_5 \ge 48$, Section 4C exhaustively verifies all $6{,}074$ lossless tuples with $w_0 \le 8$ and $W_5 \ge 9$ (using $3 \operatorname{Cr}_5 \ge \sum_{|S|=4} \operatorname{Cr}_4(S)$ and $\sum_{e} \operatorname{inv}\Phi_{\mathrm{free}}(w_i + w_j) \ge 48 + W_5 - 8$), proving $W_5 - E_5 \le 8$ unconditionally for every good spherical drawing of $K_{4, 4, 5}$! Therefore for every $F \ge 8$,
   $$
   \operatorname{cr}(D) \;=\; 92 + F - (W_5 - E_5) \;\ge\; 92 + 8 - 8 \;=\; 92.
   $$

Combining Proposition 1.1 ($\operatorname{cr}(K_{4, 4, 5}) \le 92$) with Cases 1–5 ($\operatorname{cr}(K_{4, 4, 5}) \ge 92$ for all $F \ge 0$) completes the unconditional proof of **$\operatorname{cr}(K_{4, 4, 5}) = 92 = H(4, 4, 5)$**. $\square$

---

## Section 5. Exact Reproducibility & Verification Summary

- **Primary Verifier ($F \in \{0..5\} \cup \{7..\infty\}$):** `verifiers/verify_k445_exact_classical_92_unconditional_lrat.py`
  - **AST & Hygiene Audit:** `asserts=0, fconsts=0, fnames=0, fdivs=0`, zero personal identifiers or local paths.
  - **Command:**
    ```bash
    OMP_NUM_THREADS=1 python3 -B -O -W error verifiers/verify_k445_exact_classical_92_unconditional_lrat.py --jobs 2
    ```
  - **Exact Verified Layer Ledger (verbatim from single-invocation bare `OMP_NUM_THREADS=1 python3 -B -O -W error` run):**
    - $w_1 = 5$ ($F = 1$, `5/5` orbits): `10` LRAT proofs verified (`7,567,625 KB`, `349,024 ms`, `F1_direct_k445: 5`).
    - $w_1 = 6$ ($F = 2$, `29/29` orbits): `98` LRAT proofs verified (`1,369,614 KB`, `51,592 ms`, `F2_wmax1: 10, F2_CaseA: 12, F2_CaseC: 4, F2_CaseB1: 2, F2_CaseB2: 1`).
    - $w_1 = 7$ ($F = 3$, `83/83` orbits): `382` LRAT proofs verified (`3,353,581 KB`, `128,135 ms`, `F3_wmax1: 39, F3_norm_w2: 26, F3_norm_w3: 5, F3_sp_w2: 5, F3_sp_w3: 7, F3_orb1_w3: 1`).
    - $w_1 = 8$ ($F = 4$, `241/241` orbits): `457` LRAT proofs verified (`1,935,494 KB`, `70,158 ms`, `F4_wmax1: 107, F4_wmax2: 93, F4_wmax4: 41`).
    - $w_1 = 9$ ($F = 5$, `582/582` orbits): `1,338` LRAT proofs verified (`6,887,391 KB`, `244,532 ms`, `F5_wmax1: 204, F5_wmax2: 257, F5_wmax4: 121`).
    - **Section 4:** `1,032` exact integer dual LP certificates verified (`519 ms`; `780` on $F = 0..5$ + `252` on $F = 7$, plus $6{,}074$ lossless tuples on $F \ge 8$).
    - **Observed Single-Invocation Final Pass Banner:** `ALL SECTIONS PASSED 100%! UNCONDITIONAL EXACT CLASSICAL cr(K_{4,4,5}) = 92 = H(4,4,5) (F=0..5 & F>=7; combine with verify_k445_f6_lrat.py for F=6) VERIFIED (2285 LRAT proofs, 21113709 KB LRAT, 1032 exact integer dual LP certs, 848230 ms)` (exit code `0`, `0` warnings under `-B -O -W error`).
- **Companion Verifier ($F = 6$, $X_{AB} = 10$):** `verifiers/verify_k445_f6_lrat.py`
  - **AST & Hygiene Audit:** `asserts=0, fconsts=0, fnames=0, fdivs=0`, zero personal identifiers or local paths.
  - **Command:**
    ```bash
    OMP_NUM_THREADS=1 python3 -B -O -W error verifiers/verify_k445_f6_lrat.py --jobs 2
    ```
  - **Exact Verified Result:** `1,823 / 1,823` LRAT proofs independently verified by `lrat-check` across all `1,816` orbits of $w_1 \in \{4, 6, 8, 10\}$ (`1,459,925 KiB` [`1.39 GiB`] LRAT, `342` exact integer dual LP certificates, `93–165 s`).
