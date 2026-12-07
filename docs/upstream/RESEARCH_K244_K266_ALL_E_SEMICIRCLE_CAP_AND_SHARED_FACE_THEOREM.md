# Exact All-$E$ Semicircle Caps on $K_{2, 4, 4}$ and $K_{2, 6, 6}$ ($X_{BC}$ Free), the $K_{4a - 1, k}$ Face-Boundary & 2-Vertex Shared-Face Theorems, and All-$r$ Elimination of the 4-Slot Phantom

> **AI-Provenance & Review Status:** Generated and audited by AI agents; **zero human peer review yet**. Independent human verification is encouraged.

**Status:** `PROVED [1-ref]` (Astra 6.2 Audit #48 Round-2 **`CLEAN ACCEPT`** in `REFEREE_K244_K266_ALL_E_SEMICIRCLE_CAP_R2_ASTRA.md`; Theorems 1–3, zero Kleitman / zero Zarankiewicz for Theorems 1–2, `87/87` `lrat-check VERIFIED` in `98.13s`; pure Jordan Curve Theorem + Kleitman $K_{3, k}$ for Theorem 3; Section 4 SA `COMPUTED`).  
**Target:** Exact sharp all-$E$ Universal $a$-Independent Semicircle Cap
$$\max\big(0, W_A(D)\big)^2 \;\le\; C_{\mathrm{id2}}(r)\, E_A(D), \qquad C_{\mathrm{id2}}(r) \;:=\; \frac{8 r^3 (r - 1)^2}{2r - 1}$$
on balanced $K_{2a, 2r, 2r}$ with **$X_{BC}$ completely unconstrained** ($F_{BC}$ free).  
**Verification Artifact:** `verify_k244_k266_all_E_semicircle_cap_cadical.py` (`[historical workspace command; superseded by bundled verifiers/verify_upstream_zero_atlas6_lrat.py]` — zero floats, zero `assert`, `-B -O -W error` safe).  
**Main Target Bound Impact:** Main unrestricted asymptotic Harborth / balanced $K_{n,n,n}$ records (`> 0.960970` flag+Zar, `> 0.948602` pure flag, `> 0.8593619` zero-computer) are **unchanged**. This note completely proves the sharp all-$E$ Semicircle Cap with $X_{BC}$ free on **$K_{2, 4, 4}$** (`3*max(0, W_A)^2 <= 64*E_A`) and **$K_{2, 6, 6}$** (`5*max(0, W_A)^2 <= 864*E_A`, eliminating the 4-slot phantom), establishes the pure-topology **$K_{4a - 1, k}$ Face-Boundary** and **2-Vertex Shared-Face** Theorems for all $a, r \ge 1$, proves the **All-$r$ Linear $M_A$ Gap Theorem** ($E_A < z(4r) \implies M_A \ge 2r - 4$ for all $r \ge 5$, eliminating the 4-slot phantom at $E_A = z(4r) - 2$ for every $r \ge 5$ to infinity), and computes an empirical `E = 0..48` 3D-spherical SA Pareto lower-bound frontier on balanced $K_{4, 4, 4}$.

---

## 1. Exact All-$E$ Semicircle Cap & Complete Curve $\Phi_{1, 2, 2}(E)$ on $K_{2, 4, 4}$ ($X_{BC}$ Free)

For $K_{2, 4, 4}$ ($a = 1, r = 2$, $Z_A = 0$, $L_{0, A} = 16$, $z(8) = 12$, $C_{\mathrm{id2}}(2) = 64/3$), Section 1 and Section 2 of `verify_k244_k266_all_E_semicircle_cap_cadical.py` certify the exact maximum achievable $W_A(E)$ across every $E \in \{0, 1, \dots, 12\}$ across four hierarchies (all with $X_{BC}$ completely free):

| $E_A$ | Tier 1 (`[t1]`) | Exact $C_8$ Slot Model | Tier 2 (`[j1]`, `lrat-check`) | Tier 3 (`[s2]`) | Exact Ratio $3 W_A^2 / (64 E_A)$ (`[j1]` / `[s2]`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `0` | **`0`** | **`0`** | — |
| `1` | `4` | `0` | **`0`** | **`0`** | `0.0000` |
| `2` | `8` | `0` | **`1`** | **`0`** | `0.0234` / `0.0000` |
| `3` | `12` | `1` | **`1`** | **`1`** | `0.0156` |
| `4` | `16` | `2` | **`2`** | **`2`** | `0.0469` |
| `5` | `16` | `4` | **`3`** | **`3`** | `0.0844` |
| `6` | `16` | `5` | **`4`** | **`4`** | `0.1250` |
| `7` | `16` | `6` | **`5`** | **`5`** | `0.1674` |
| `8` | `16` | `8` | **`7`** | **`7`** | `0.2871` |
| `9` | `16` | `11` | **`10`** | **`10`** | `0.5208` |
| `10` | `16` | `14` | **`11`** | **`11`** | `0.5672` |
| `11` | `16` | `15` | **`13`** | **`13`** | `0.7202` |
| `12` | `16` | `16` | **`16`** | **`16`** | **`1.0000` (SHARP!)** |

**Theorem 1 (Exact Sharp All-$E$ Semicircle Cap on $K_{2, 4, 4}$ — $X_{BC}$ Free, Zero Kleitman, Zero Zarankiewicz).**
1. *(Pure Slot-Model Proof, Zero SAT):* For every good spherical drawing $D$ of $K_{2, 4, 4}$ (via `[1-ref]` Lemma 2a of `PROOF_KLMN_KCROSSING_DELETION_AMPLIFICATION_PURE.md`), exhaustive enumeration over all canonical $C_8$ slot compositions certifies $W_{\mathrm{slot}}(E) \le [0,0,0,1,2,4,5,6,8,11,14,15,16]$ and hence $3\max(0, W_A(D))^2 \le 64 E_A(D)$ for every $E_A(D) \ge 0$.
2. *(Exact Tier-2 `[j1]` LRAT & Tier-3 `[s2]` Sharpening):* Pure Tier 1 (`abstract-octa`) fails the bound at $E_A = 2$ ($W_A = 8$), whereas adding **only** Lemma J1 (Tier 2 `[j1]`, `84/84` `lrat-check VERIFIED` across all 7 WLOG necklaces for $E = 0..11$) proves the exact Tier-2 relaxation curve $\Phi_{1, 2, 2}^{[j1]}(E) = [0,0,1,1,2,3,4,5,7,10,11,13,16]$ (with SAT witnesses matching each value inside Tier 2 / Tier 3, and Section 4 certifying global spherical realizability of the extremal endpoint `(12, 16)`) — strictly tighter than the slot model at every $E \in \{5..11\}$ and obeying $3\max(0, W_A)^2 \le \frac{507}{704}\cdot 64 E_A$ ($< 0.7202 \cdot 64 E_A$) for all $E \le 11$! Tier 3 (`[s2]`) sharpens $E = 2$ ($1 \to 0$). Equality in $3\max(0, W_A)^2 \le 64 E_A$ for $W_A > 0$ holds **if and only if** $(E_A, W_A) = (12, 16)$ (plus all feasible $(0, W_A)$ with $W_A \le 0$).

---

## 2. Exact Sharp All-$E$ Semicircle Cap on $K_{2, 6, 6}$ ($X_{BC}$ Free, Zero Kleitman)

On $K_{2, 6, 6}$ ($a = 1, r = 3$, $Z_A = 0$, $L_{0, A} = 72$, $z(12) = 30$, $C_{\mathrm{id2}}(3) = 864/5 = 172.8$), the $C_{12}$ slot model exhibits the first `+1.55%` 4-slot phantom (`B = (1, 0, 5, 0^9), C = (0, 5, 0, 1, 0^8)` at $E = 28, W_{\mathrm{slot}} = 70$, ratio $1.0127 > 1$).

**Theorem 2 (Exact Sharp All-$E$ Semicircle Cap on $K_{2, 6, 6}$ — $X_{BC}$ Free, Zero Kleitman, Zero Zarankiewicz).**  
*For every good spherical drawing $D$ of $K_{2, 6, 6}$ ($X_{BC}$ completely free),*
$$5\max\big(0, W_A(D)\big)^2 \;\le\; 864\, E_A(D),$$
*with equality for $W_A(D) > 0$ **if and only if** $(E_A(D), W_A(D)) = (30, 72)$ (realized by $D_{\mathrm{id2}}(1, 1)$ in Section 4; plus all feasible $(0, W_A)$ with $W_A \le 0$).*

*Proof.* For $E_A \ge 30$, $W_A \le 72 \implies 5 W_A^2 \le 5 \cdot 72^2 = 25920 = 864 \cdot 30 \le 864 E_A$ (strict for $E_A \ge 31$). For $E_A = 0$, $W_A \le 0$ by `[1-ref]` Lemma 2a of `PROOF_KLMN_KCROSSING_DELETION_AMPLIFICATION_PURE.md` (or Theorem 1 of `[1-ref]` #44). For $1 \le E_A \le 30$, Section 1 exhaustively scans all `105,708` dihedral-canonical $C_{12}$ slot vectors with $k(M) \le 30$ (`105,539` killed immediately by the exact capped $g_3$ upper bound, the remaining `169` solved by exact DFS over $B_r \le M_r$, $\sum B_r = 6$), certifying that **$5 W_{\mathrm{slot}}^2 \le 864 E_A$ holds for every $E \in \{1..27\}$** and fails **only** at the two slot-model phantoms $(E, W) = (28, 70)$ and $(29, 71)$ (for $E = 30$, $W \le 72$ gives equality). Section 3 then certifies via CaDiCaL 3.1.0 + `lrat-check` in Tier 2 (`+ Lemma J1`, WLOG ordering $B$ and $C$ around $a_0$) that **both** $(E \le 29, W \ge 71)$ and $(E \le 28, W \ge 70)$ (in fact even $(E \le 28, W \ge 69)$!) are **UNSAT** (`lrat=VERIFIED`). Combining with Lemma 2a (valid for all good spherical drawings) completes the proof! $\square$

---

## 3. Pure-Topology All-$(a, r)$ Theorems: Face-Boundary, 2-Vertex Shared-Face, & All-$r$ Linear $M_A$ Gap (Zero Computers)

Let $D_A := D[A, Y]$ be any good spherical drawing of $K_{2a, N}$ ($|A| = 2a \ge 2$, $|Y| = N \ge 3$), and let $G(D_A)$ be its embedded planarization on $S^2$.

### Theorem 3 (Pure-Topology Face-Boundary, 2-Vertex Shared-Face, & All-$r$ Linear $M_A$ Gap Theorems)
1. **($K_{4a - 1, k}$ Face-Boundary Theorem — All $a \ge 1, k \ge 1$):** For any open face $F$ of $G(D_A)$ with $Y_0 := Y \cap \partial F$ ($k := |Y_0|$), modulo Bipartite Zarankiewicz on $K_{4a - 1, k}$ (**100% unconditional via Kleitman 1970 $K_{3, k}$ when $a = 1$**):
   $$E_{Y_0}(D) \;:=\; \operatorname{cr}_{Y_0}(A) - Z(2a, k) \;\ge\; a^2\, z(k).$$
   In particular, for any good spherical drawing $D$ of $K_{2a, 2b, 2c}$ whose entire opposite part $Y = B \sqcup C$ lies on the boundary of a **single** face $F$ of $G(D_A)$ ($Y \subset \partial F$, e.g. empty-disk drawings where $D[B, C]$ is drawn inside $F$), we have $E_A(D) \ge a^2 z(2b + 2c)$ and therefore
   $$\frac{\max\big(0, W_A(D)\big)^2}{E_A(D)} \;\le\; \frac{\big(2abc(b + c - 2)\big)^2}{a^2 z(2b + 2c)} \;=\; \frac{4 b^2 c^2 (b + c - 2)^2}{(b + c)(b + c - 1)} \;=\; C_{\mathrm{id2}}(b, c)$$
   **identically for every $a, b, c \ge 1$** (with $b + c \ge 2$, the $a^2$ factor cancels identically!). *(Scope note: $M_A(D) = 0$ alone does **not** force $Y \subset \partial F$ in general — for example, in the planar octahedral drawing of $K_{2, 2, 2}$ with opposite vertices in each part, $M_A = E_A = 0$ while the connected $BC$ 4-cycle traverses four distinct faces of $D_A$ joined at vertices of $Y$.)*
2. **(3-Line 2-Vertex Shared-Face Theorem — Pure Jordan Curve Theorem, All $a \ge 1, N \ge 3$):** For any two **distinct** faces $F_1 \ne F_2$ of $G(D_A)$,
   $$\big|\, Y \cap \partial F_1 \cap \partial F_2 \,\big| \;\le\; 2.$$
3. **(All-$r$ Linear $M_A$ Gap Theorem on $K_{2, 2r, 2r}$ — Pure Jordan + Kleitman $K_{3, 4r}$, All $r \ge 5$):** For every integer $r \ge 5$ and every good spherical drawing $D$ of $K_{2, 2r, 2r}$ ($X_{BC}$ completely free):
   $$E_A(D) \;<\; z(4r) = 2r(2r - 1) \quad \Longrightarrow \quad M_A(D) \;\ge\; 2r - 4.$$
   Consequently, for every $r \ge 5$, every drawing with $E_A(D) \in [z(4r) - 2,\, z(4r) - 1]$ (and $[z(4r) - 3,\, z(4r) - 1]$ for all $r \ge 7$) satisfies $\max(0, W_A(D))^2 < C_{\mathrm{id2}}(r)\, E_A(D)$ strictly — analytically eliminating the `+1.55%` 4-slot phantom at $E_A = z(4r) - 2$ for every $r \ge 5$ to infinity.

*Proof.*
- **Part 1:** Take the prime-end completion $\widehat{F} \cong \mathbb{D}^2$ of the open face $F$ of $G(D_A)$ (note $D_A$ is connected, so $F$ is a topological open disk), and select one boundary occurrence on $\partial\widehat{F} \cong S^1$ for each of the $k$ vertices of $Y_0$. Inside $\mathbb{D}^2$, place $t := 2a - 1$ new vertices $V' = \{v_1, \dots, v_{2a - 1}\}$ along a tiny strictly convex interior arc separating the $k$ selected boundary points into $\lfloor k/2 \rfloor$ on one side and $\lceil k/2 \rceil$ on the other side, and draw straight chords inside $\mathbb{D}^2$ from every $v_i \in V'$ to every selected boundary point of $Y_0$ (with a tiny generic perturbation so no three chords are concurrent). Every edge is simple, adjacent edges never cross, non-adjacent edges cross at most once, each pair $\{v_i, v_j\} \subset V'$ crosses in exact $\binom{\lfloor k/2 \rfloor}{2} + \binom{\lceil k/2 \rceil}{2} = z(k)$ points (zero crossings between the two sides), and every open edge lies strictly inside $F$ (hence $0$ crossings with $D_A$). Thus $D_A[A, Y_0] \cup (V' \times Y_0)$ is a good spherical drawing of $K_{4a - 1, k}$ with crossing number $\operatorname{cr}_{Y_0}(A) + \binom{2a - 1}{2} z(k) \ge Z(4a - 1, k) = (2a - 1)^2 z(k)$. Subtracting $\binom{2a - 1}{2} z(k) = (2a - 1)(a - 1) z(k)$ and $Z(2a, k) = a(a - 1) z(k)$ gives $\operatorname{cr}_{Y_0}(A) - Z(2a, k) \ge \big((2a - 1)^2 - (2a - 1)(a - 1) - a(a - 1)\big) z(k) = a^2 z(k)$. When $Y \subset \partial F$ ($k = 2b + 2c$), we have $E_A(D) \ge a^2 z(2b + 2c)$ and $W_A(D) \le L_{0, A}(2a, 2b, 2c) = 2abc(b + c - 2)$, yielding $\max(0, W_A(D))^2 \le C_{\mathrm{id2}}(b, c)\, E_A(D)$.
- **Part 2:** Suppose for contradiction that three distinct vertices $y_1, y_2, y_3 \in Y$ lie on $\partial F_1 \cap \partial F_2$ ($F_1 \ne F_2$). Place $u_1 \in F_1$ and $u_2 \in F_2$ and draw non-crossing stars $S_{u_1} \subset F_1 \cup \{y_1, y_2, y_3\}$ and $S_{u_2} \subset F_2 \cup \{y_1, y_2, y_3\}$. Since $F_1 \cap F_2 = \emptyset$ are faces of $G(D_A)$, $\Gamma := S_{u_1} \cup S_{u_2}$ is a planar $K_{2, 3}$ on $S^2$ disjoint from $A$ and from every open edge of $D_A$. By the Jordan Curve Theorem, $\Gamma$ divides $S^2$ into three open digons, each containing only **two** of $\{y_1, y_2, y_3\}$ on its boundary. Thus any $a \in A$ lies inside one open digon and cannot reach the third vertex of $\{y_1, y_2, y_3\}$ without crossing $\Gamma$, contradiction.
- **Part 3:** Let $r \ge 5$ and suppose $E_A(D) < z(4r)$ and $M_A(D) < 2r - 4$. Since $M_A(D) < 2r$, some $b^* \in B$ has zero crossings with $D_A$ on all $2r$ edges $(b^*, c)$ ($c \in C$). Because $b^*$ has degree $2$ in $D_A = K_{2, 4r}$, $b^*$ is incident to at most $2$ faces of $G(D_A)$, so at least one face $F_1$ incident to $b^*$ satisfies $c_1 := |C \cap \partial F_1| \ge r$. Write $b_1 := |B \cap \partial F_1| = 2r - y$ ($0 \le y \le 2r$) and $c_1 = 2r - t$ ($0 \le t \le r$). By Part 1 ($a = 1$, Kleitman $K_{3, 4r}$), $E_A(D) < z(4r)$ forbids $|Y \cap \partial F_1| = 4r$, so $(y, t) \ne (0, 0)$. Every $b \in B \setminus \partial F_1$ has degree $2$ in $D_A$, so its $\le 2$ incident faces are distinct from $F_1$ and by Part 2 each shares $\le 2$ vertices with $\partial F_1$; hence $b$ shares a face with at most $4$ vertices of $C \cap \partial F_1$, contributing at least $\max(0, 2r - t - 4)$ crossings to $M_A$ on edges to $C \cap \partial F_1$. Symmetrically, every $c \in C \setminus \partial F_1$ contributes at least $\max(0, 2r - y - 4)$ crossings on edges to $B \cap \partial F_1$. Since $(B \setminus \partial F_1) \times (C \cap \partial F_1)$ and $(B \cap \partial F_1) \times (C \setminus \partial F_1)$ are disjoint edge sets,
  $$M_A(D) \;\ge\; f(y, t) \;:=\; y\max(0, 2r - t - 4) + t\max(0, 2r - y - 4).$$
  - If $y = 0, t \ge 1$ or $t = 0, y \ge 1$: $f(y, t) \ge 2r - 4$.
  - If $y \ge r + 1$ ($t \le r$): $f(y, t) \ge (r + 1)(r - 4) = (2r - 4) + r(r - 5) \ge 2r - 4$ (for all $r \ge 5$).
  - If $1 \le y \le r$ and $1 \le t \le r$: $f(y, t) = (2r - 4)(y + t) - 2yt$ is bilinear on $[1, r]^2$, so its minimum occurs at a corner: $f(1, 1) = 4r - 10 \ge 2r - 4$, $f(1, r) = f(r, 1) = 2r^2 - 4r - 4 > 2r - 4$, and $f(r, r) = 2r^2 - 8r = (2r - 4) + 2(r^2 - 5r + 2) > 2r - 4$ (for all $r \ge 5$).
  This contradicts $M_A(D) < 2r - 4$. Finally, setting $L := 4r^2(r - 1)$, $z := 2r(2r - 1)$, and $\Delta := 2r - 4$, the exact polynomial difference $P_d(r) := (2 L \Delta - \Delta^2) z - d L^2 = L^2(z - d) - (L - \Delta)^2 z$ satisfies:
  - for $d = 2$, $r = s + 5$ ($s \ge 0$): $P_2(s + 5) = 32 s^6 + 800 s^5 + 8176 s^4 + 43528 s^3 + 126424 s^2 + 187672 s + 108760 > 0$;
  - for $d = 3$, $r = s + 7$ ($s \ge 0$): $P_3(s + 7) = 16 s^6 + 544 s^5 + 7440 s^4 + 51528 s^3 + 184312 s^2 + 296216 s + 113512 > 0$;
  proving $\max(0, W_A(D))^2 \le (L - \Delta)^2 < (L^2 / z)(z - d) = C_{\mathrm{id2}}(r)\, E_A(D)$ strictly for all $r \ge 5$ ($d \le 2$) and all $r \ge 7$ ($d \le 3$). $\square$

---

## 4. Empirical Balanced $K_{4, 4, 4}$ (`E = 0..48`) Spherical SA Frontier (`COMPUTED`) & Verification Log

Empirical 3D spherical geodesic simulated annealing (`COMPUTED`, lower-bound witnesses — not a proved upper frontier) on balanced $K_{4, 4, 4}$ ($Z_A = 24, L_{0, A} = 32$, $X_{BC}$ free) exhibits the same $a$-independent plateau pattern proved on $K_{4, 2, 4}$ (`[1-ref]` #44):
- `E = 0, 1, 2`: SA best `W_A = 0`;
- `E = 3..12`: SA best `W_A = [1, 2, 3, 3, 3, 7, 10, 11, 13, 16]` (matching $a = 1$ `K_{2, 4, 4}` `[s2]` at `E = 3, 4, 5, 8, 9, 10, 11, 12`, with exact integer witness for `(12, 16)` in Section 4 of the verifier);
- `E = 12..31`: flat empirical plateau at `W_A = 16`, rising to `W_A = 17` at `E = 32` and reaching `W_A = 32` at `E = 48` (certified in exact zero-float 3D integer coordinates in Section 4 of the verifier, ratio `1.0000`).

### Verification Log
`[historical workspace command; superseded by bundled verifiers/verify_upstream_zero_atlas6_lrat.py]` — Run strictly bare under 1 core (`OMP_NUM_THREADS=1 python3 -B -O -W error verify_k244_k266_all_E_semicircle_cap_cadical.py`): **`ALL 4 SECTIONS PASSED 100% in 95.80s` (`87/87` `lrat-check VERIFIED`, zero floats, zero `assert`, `-O` safe):**
- **Sec 1 (`0.55s`):** Exact $C_8$ slot-model table for $K_{2, 4, 4}$ + exact $C_{12}$ slot-model scan for $K_{2, 6, 6}$ (`105,708` canonical vectors, `105,539` fast-$g_3$ killed, sole violators `{28: 70, 29: 71}`) + exact integer audit of Theorem 3(3) for $r = 5..100$.
- **Sec 2 (`87.92s`):** Exact ALL-$E$ $\Phi_{1, 2, 2}(E)$ on $K_{2, 4, 4}$ (`84/84` Tier-2 `[j1]` `lrat-check VERIFIED` UNSAT bounds across $E = 0..11$ + Tier-3 `[s2]` CEGAR UNSAT at `(2, 1)` in `1.34s` + SAT sharpness witnesses across $E = 2..12$).
- **Sec 3 (`7.22s`):** Exact ALL-$E$ closure of $K_{2, 6, 6}$ (`3/3` Tier-2 `[j1]` `lrat-check VERIFIED` UNSAT proofs: `(29, 71)` in `1.494s`, `(28, 70)` in `2.009s`, `(28, 69)` in `2.786s` + SAT witness at `(30, 72)` in `0.027s`).
- **Sec 4 (`0.00s`):** Exact zero-float 3D integer spherical geodesic witnesses for $K_{2, 4, 4}$ `(12, 16)`, $K_{4, 4, 4}$ `(12, 16)` and `(48, 32)`, and $K_{2, 6, 6}$ `(30, 72)`.
