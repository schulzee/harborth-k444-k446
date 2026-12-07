# Universal $a$-Independent Multi-Apex Semicircle Cap via Parallel Twin-Cloning Blowup, One-Face-Tight $K_{6, 6, 6}$ Harborth Closure, and Half-Circle Slot-Flux Stability

> **AI-Provenance & Review Status:** Generated and audited by AI agents; **zero human peer review yet**. Independent human verification is encouraged.

**Status:** `PROVED [1-ref]` (Astra 6.2 Audit #45 **`ACCEPT WITH MINOR REPAIRS`** in `REFEREE_MULTI_APEX_TWIN_CLONING_SEMICIRCLE_CAP_ASTRA.md`, all minor repairs folded; Lemma 1.1, Theorems 1–3, Corollaries 1.2 & 2.1, Theorem 4) + `COMPUTED` (Sections 1–4 exact zero-float checks in `verify_multi_apex_twin_cloning_semicircle_cap_and_slot_flux.py`).  
**External published & internal `[1-ref]` inputs (explicitly isolated):**
- **Lemma 1.1 (Local Parallel Twin-Cloning) & Theorem 4 (Integer-Geometric Empty-Disk Extremal Family $D_a(b, c)$):** **100% self-contained** (zero external theorems, zero computers).
- **Theorems 1 & 2 (Universal $a$-Independent Multi-Apex Semicircle Cap, $2 \times 2$ Copositivity Minors, & One-Face-Tight $K_{6, 6, 6}$ Harborth Closure):** **100% computer-free**, using **only Kleitman (1970)** ($\operatorname{cr}(K_{2N, n}) = Z(2N, n)$ for $n \le 6$) for the unconditional regimes ($n_B, n_C \le 6$, all $a \ge 1 \to \infty$, and all $K_{2a, 2b, 2c}$ with $a, b, c \le 3$); for $n_B \ge 7$ or $n_C \ge 7$, stated explicitly conditional on $\operatorname{cr}(K_{2N, n_B}) = Z(2N, n_B)$ and $\operatorname{cr}(K_{2N, n_C}) = Z(2N, n_C)$.
- **Theorem 3 (Exact Half-Circle Slot-Flux Polarization Identity, Universal $m$-Independent $k^{3/2}$ Staircase Cap, $k \le 1$ Rigidity, & Unconditional $a = 1$ Square-Root Cap for All $b, c \ge 1$):** **100% computer-free** and **zero Zarankiewicz / zero Kleitman**, building solely on `[1-ref]` Lemma 2a of `PROOF_KLMN_KCROSSING_DELETION_AMPLIFICATION_PURE.md` for the slot-profile lower bound $E_A(D) \ge k$.

**Main target bound impact:** **Full All-Even Harborth and the asymptotic $K_{n,n,n}$ record remain unchanged.** Within Route II ($3 \times 3$ sector-excess copositivity & $X_{BC}$-free multi-apex stability), this paper establishes four structural advances:
1. Proves the **Universal $a$-Independent Multi-Apex Semicircle Cap** $W_A(D) \le n_B\sqrt{z(n_C) E_{AC}} + n_C\sqrt{z(n_B) E_{AB}}$ (zero $X_{BC}$ assumptions, zero computers) via a 5-line pure-integer Parallel Twin-Cloning Blowup — **unconditional for all $a \ge 1 \to \infty$ and all $n_B, n_C \le 6$** (including $K_{2a, 6, 6}$, $K_{2a, 5, 5}$, $K_{2a, 4, 6}$, $K_{2a, 4, 4}$, $K_{2a, 3, 5}$, $K_{2a, 3, 3}$, $K_{2a, 2, 6}$, $K_{2a, 2, 4}$), and sharp with **exact equality** for all $(a, b, c) \ge (1, 1, 1)$!
2. Proves all three **$2 \times 2$ sector-excess copositivity minors** for every $a \ge 1$ via the same 5-line blowup, yielding an immediate **4-line unconditional zero-computer proof of Harborth's Conjecture $\operatorname{cr}(D) \ge H(2a, 2b, 2c)$ for every one-face-tight drawing ($E_{AB} = 0$, $E_{AC} = 0$, or $F_{BC} = 0$) of balanced $K_{6, 6, 6}$** (and every $K_{2a, 2b, 2c}$ with $a, b, c \le 3$).
3. Proves the **Exact Half-Circle Slot-Flux Polarization Identity** on all $K_{2, 2b, 2c}$ ($b, c \ge 1 \to \infty$, zero Zarankiewicz), yielding simultaneously $W_A \le \frac{2bc}{b+c} E_A$, the $m$-independent staircase bound $W_A \le \frac{\sqrt{4 E_A + 1} - 1}{2} E_A < E_A^{3/2}$ (instant 1-line proof of $E_A \le 1 \implies W_A \le 0$ for all $b, c \ge 1$), and the unconditional $a = 1$ square-root cap $\max(0, W_A)^2 \le \frac{4 b^2 c^2 (m - 2)}{m} E_A$.
4. Constructs an explicit integer-coordinate geometric **Empty-Disk Family $D_a(b, c)$** achieving exact equality in Theorem 1 (and in the conjectured $E_A$ Semicircle Cap) for all $a, b, c \ge 1$, while proving $W_{\mathrm{cut}}^D(B, C) / E_A = \frac{2bc(b+c-2)}{a(b+c)(b+c-1)} \to \infty$.

---

## Notation & Exact Baseline Decomposition

For any integer $n \ge 1$, write $z(n) := \lfloor n/2 \rfloor \lfloor (n - 1)/2 \rfloor$ and $Z(r, s) := z(r) z(s)$. Notice that $z(2c) = c(c - 1)$ and $z(2c + 1) = c^2$, and for every $n \ge 2$:
$$\binom{\lfloor n/2 \rfloor}{2} + \binom{\lceil n/2 \rceil}{2} \;=\; z(n).$$

Let $D$ be any good spherical drawing of the complete tripartite graph $K_{2a, n_B, n_C}$ with vertex parts $(A, B, C)$ of sizes $|A| = 2a$ ($a \ge 1$), $|B| = n_B \ge 2$, $|C| = n_C \ge 2$. Write:
- $E_{AB}(D) := \operatorname{cr}(D[A, B]) - Z(2a, n_B) = \operatorname{cr}(D[A, B]) - a(a - 1) z(n_B)$,
- $E_{AC}(D) := \operatorname{cr}(D[A, C]) - Z(2a, n_C) = \operatorname{cr}(D[A, C]) - a(a - 1) z(n_C)$,
- $F_{BC}(D) := \operatorname{cr}(D[B, C]) - Z(n_B, n_C)$ (also denoted $X_{BC}(D) - Z(n_B, n_C)$),
- $E_A(D) := \operatorname{cr}(D[A, B \cup C]) - Z(2a, n_B + n_C) = E_{AB}(D) + \delta_A(D) + E_{AC}(D)$ (when $n_B = 2b, n_C = 2c$, where $\delta_A(D) := c_{AB, AC}(D) - 2 a(a - 1) b c$).

Every crossing between an $A$-spoke $(x, z)$ ($x \in A, z \in B \cup C$) and a $B$-$C$ edge $(b, c)$ has either $z \in C \setminus \{c\}$ (contributing to $M_A^{(C)}(D)$) or $z \in B \setminus \{b\}$ (contributing to $M_A^{(B)}(D)$), giving the **exact additive decomposition**:
$$M_A(D) \;=\; M_A^{(C)}(D) + M_A^{(B)}(D) \;=\; \sum_{b \in B} \sum_{x \in A} \operatorname{cr}\big(D[\{x, b\}, C]\big) \;+\; \sum_{c \in C} \sum_{x \in A} \operatorname{cr}\big(D[\{x, c\}, B]\big).$$
Define the exact baseline $L_{0, A}(2a, n_B, n_C) := a\big(n_B z(n_C) + n_C z(n_B)\big)$. Whenever $n_B + n_C = 2m$ is even, direct algebra confirms $n_B z(n_C) + n_C z(n_B) = \beta_1(n_B) := \frac{1}{2}(n_B n_C (m - 2) + m(n_B \bmod 2))$ (and for $n_B = 2b, n_C = 2c$, $L_{0, A}(2a, 2b, 2c) = 2 a b c (b + c - 2)$ agrees identically with the Harborth target $H(2a, 2b, 2c) = Z(2a, 2b + 2c) + Z(2b, 2c) + L_{0, A}(2a, 2b, 2c)$). Thus the $A$-axis crossing deficit splits identically as:
$$W_A(D) \;:=\; L_{0, A}(2a, n_B, n_C) - M_A(D) \;=\; W_A^{(C)}(D) + W_A^{(B)}(D),$$
$$W_A^{(C)}(D) \;:=\; \sum_{b \in B} W_C(b), \qquad W_C(b) \;:=\; a\, z(n_C) - \sum_{x \in A} \operatorname{cr}\big(D[\{x, b\}, C]\big),$$
$$W_A^{(B)}(D) \;:=\; \sum_{c \in C} W_B(c), \qquad W_B(c) \;:=\; a\, z(n_B) - \sum_{x \in A} \operatorname{cr}\big(D[\{x, c\}, B]\big).$$

---

## Section 1. Local Parallel Twin-Cloning & Universal $a$-Independent Multi-Apex Semicircle Cap (`PROVED`)

### Lemma 1.1 (Exact Local Parallel Twin-Cloning on Complete Bipartite Drawings)
Let $D_0$ be any good spherical drawing of $K_{M, n}$ with bipartition $(L, R)$ ($|L| = M \ge 1$, $|R| = n \ge 2$). For any nonnegative integer multiplicity vector $(k_u)_{u \in L} \in \mathbb{Z}_{\ge 0}^L$ with $K := \sum_{u \in L} k_u \ge 1$, there exists a **good spherical drawing** $\widetilde{D}_0(\mathbf{k})$ of $K_{K, n}$ obtained by replacing each $u \in L$ with $k_u$ parallel copies $u^{(1)}, \dots, u^{(k_u)}$ (deleting $u$ if $k_u = 0$) whose exact crossing number is
$$\operatorname{cr}\big(\widetilde{D}_0(\mathbf{k})\big) \;=\; z(n) \sum_{u \in L} \binom{k_u}{2} \;+\; \sum_{\{u, v\} \subset L} k_u k_v\, \operatorname{cr}\big(D_0[\{u, v\}, R]\big).$$

**Proof.**
Delete any vertices $u \in L$ with $k_u = 0$ (retaining a good spherical drawing). Choose pairwise disjoint small closed topological disks $\Delta_u$ ($u \in L$, $k_u \ge 1$) and $\Delta_r$ ($r \in R$) meeting only the edges incident to their respective center vertices transversely on their boundaries, and choose thin closed tubular neighborhoods $T_e$ around the portion of each edge $e = (u, r)$ outside $\Delta_u \cup \Delta_r$, mutually disjoint except for small transverse $1 \times 1$ crossing squares $Q_{e, e'}$ at each original crossing $e \cap e'$ of $D_0$.

Fix $u \in L$ with $k_u \ge 1$. List the $n$ boundary entry points of the edges $(u, r_1), \dots, (u, r_n)$ in CCW cyclic order around $\partial \Delta_u$ as $P_1, \dots, P_n$, and set $n_1 := \lfloor n/2 \rfloor$, $n_2 := \lceil n/2 \rceil = n - n_1$. Draw a straight diameter $L_u$ of $\Delta_u$ separating $\{P_1, \dots, P_{n_1}\}$ (on the lower semicircle of $\partial \Delta_u$, ordered left-to-right as $P_1 < \dots < P_{n_1}$) from $\{P_{n_1 + 1}, \dots, P_n\}$ (on the upper semicircle of $\partial \Delta_u$, ordered right-to-left in CCW order, i.e., left-to-right as $P_n < \dots < P_{n_1 + 1}$). Place the $k_u$ copies $u^{(1)}, \dots, u^{(k_u)}$ in strict left-to-right order along $L_u$. For each $j \in \{1, \dots, n\}$, place $k_u$ closely spaced points $P_j^{(1)}, \dots, P_j^{(k_u)}$ in strict left-to-right order along $\partial \Delta_u$ inside $T_{(u, r_j)} \cap \partial \Delta_u$ near $P_j$, and connect $u^{(i)}$ to $P_j^{(i)}$ by a straight segment inside $\Delta_u$ (perturbed infinitesimally if needed so no three segments are concurrent).
- **Inside $\Delta_u$:** The lower and upper semicircles are separated by $L_u$ and have $0$ crossings between them. Within the lower semicircle, two segments $(u^{(i_1)}, P_{j_1}^{(i_1)})$ and $(u^{(i_2)}, P_{j_2}^{(i_2)})$ ($i_1 < i_2$) have $0$ crossings if $j_1 = j_2$ (same endpoint $r_{j_1}$: adjacent edges never cross!), $0$ crossings if $j_1 < j_2$, and exactly $1$ crossing if $j_1 > j_2$. Thus each pair $i_1 < i_2$ contributes exactly $\binom{n_1}{2}$ crossings in the lower semicircle and symmetrically $\binom{n_2}{2}$ crossings in the upper semicircle, totaling $\binom{n_1}{2} + \binom{n_2}{2} = z(n)$ crossings per pair $\{u^{(i_1)}, u^{(i_2)}\}$ (and $0$ crossings between adjacent edges sharing $u^{(i)}$ or $r_j$).
- **Inside tubes $T_e$ and disks $\Delta_r$:** Along each tube $T_{(u, r_j)}$, route the $k_u$ parallel strands $(u^{(1)}, r_j), \dots, (u^{(k_u)}, r_j)$ strictly parallel without crossing to $\partial \Delta_{r_j}$, and connect them radially inside $\Delta_{r_j}$ to $r_j$ with $0$ crossings.
- **At each original crossing square $Q_{e, e'}$:** If $e = (u, r_j)$ and $e' = (v, r_\ell)$ crossed in $D_0$, then $u \ne v$ and $r_j \ne r_\ell$ (since $D_0$ is good), and the $k_u$ parallel strands of $e$ cross the $k_v$ parallel strands of $e'$ transversely in an exact $k_u \times k_v$ grid. Because $e$ and $e'$ crossed at most once in $D_0$, every cloned edge pair $(u^{(i)}, r_j)$ and $(v^{(i')}, r_\ell)$ crosses at most once, and no adjacent edges ever cross.

Summing all crossings over $\Delta_u$ ($u \in L$) and $Q_{e, e'}$ yields the exact formula. $\square$

---

### Theorem 1 (Universal $a$-Independent Multi-Apex Semicircle Cap — Pure 5-Line Blowup, `PROVED`, Zero $X_{BC}$)
Let $D$ be **any** good spherical drawing of $K_{2a, n_B, n_C}$ ($a \ge 1$, $n_B, n_C \ge 2$).
1. **(Single-Vertex $K_{2a + 1, n_C}$ Stability):** Suppose $\operatorname{cr}(K_{2N, n_C}) = Z(2N, n_C)$ for all $N \ge 1$ (**unconditional for all $n_C \le 6$ by Kleitman 1970**). Then for **every** vertex $b \in B$:
   $$\max\big(0,\, W_C(b)\big)^2 \;\le\; z(n_C)\, E_{AC}(D), \qquad\text{hence}\qquad \max\big(0,\, W_A^{(C)}(D)\big) \;\le\; n_B \sqrt{z(n_C)\, E_{AC}(D)}.$$
2. **(Universal $a$-Independent Multi-Apex Semicircle Cap):** Suppose $\operatorname{cr}(K_{2N, n_B}) = Z(2N, n_B)$ and $\operatorname{cr}(K_{2N, n_C}) = Z(2N, n_C)$ for all $N \ge 1$ (**unconditional for all $a \ge 1 \to \infty$ and all $n_B, n_C \le 6$ by Kleitman 1970**). Then:
   $$W_A(D) \;\le\; n_B \sqrt{z(n_C)\, E_{AC}(D)} \;+\; n_C \sqrt{z(n_B)\, E_{AB}(D)}.$$
   In particular, **unconditionally for all $a \ge 1 \to \infty$** (modulo only Kleitman 1970, zero $X_{BC}$ assumptions, zero computers):
   - on $K_{2a, 6, 6}$: $W_A(D) \le 6\sqrt{6 E_{AC}} + 6\sqrt{6 E_{AB}} \le 12\sqrt{3(E_{AB} + E_{AC})}$,
   - on $K_{2a, 5, 5}$: $W_A(D) \le 10\sqrt{E_{AC}} + 10\sqrt{E_{AB}}$,
   - on $K_{2a, 4, 6}$: $W_A(D) \le 4\sqrt{6 E_{AC}} + 6\sqrt{2 E_{AB}}$,
   - on $K_{2a, 2, 6}$: $\max(0, W_A(D))^2 \le 24\, E_{AC}(D)$,
   - on $K_{2a, 4, 4}$: $W_A(D) \le 4\sqrt{2 E_{AC}} + 4\sqrt{2 E_{AB}} \le 8\sqrt{E_{AB} + E_{AC}}$,
   - on $K_{2a, 3, 3}$: $W_A(D) \le 3\sqrt{E_{AC}} + 3\sqrt{E_{AB}}$, and on $K_{2a, 2, 4}$: $\max(0, W_A(D))^2 \le 8\, E_{AC}(D)$.
3. **(Corollary 1.2 — Zero-Excess $B/C$-Tight Rigidity for All $a \ge 1$):** Under the same Zarankiewicz hypotheses (unconditional for all $a \ge 1$ and $n_B, n_C \le 6$), if $E_{AB}(D) = E_{AC}(D) = 0$ — regardless of how large $\delta_A(D)$ or $X_{BC}(D)$ is — then $W_A(D) \le 0$.

**Proof.**
Fix any $b \in B$, and consider the induced good spherical drawing $D_b := D[A \cup \{b\}, C]$ of $K_{2a + 1, n_C}$. Because all edges incident to $b$ are adjacent at $b$, $\operatorname{cr}(D_b) = \operatorname{cr}(D[A, C]) + M_C(b)$ where $M_C(b) := \sum_{x \in A} \operatorname{cr}(D[\{x, b\}, C]) = a z(n_C) - W_C(b)$. If $n_C = 2$, then $z(2) = 0$ and $W_C(b) = -M_C(b) \le 0$, so (1) holds trivially. Assume $n_C \ge 3$, so $z(n_C) \ge 1$.

For any integers $p \ge 1$ and $r \ge 0$, apply Lemma 1.1 to $D_b$ with multiplicities $k_x = p$ for every $x \in A$ and $k_b = 2r$, obtaining a good spherical drawing $\widetilde{D}_b(p, 2r)$ of $K_{2(a p + r),\, n_C}$. Substituting $\operatorname{cr}(D[A, C]) = a(a - 1) z(n_C) + E_{AC}$ and $M_C(b) = a z(n_C) - W_C(b)$ into Lemma 1.1:
$$\begin{aligned}
\operatorname{cr}\big(\widetilde{D}_b(p, 2r)\big)
&\;=\; \Big(2a\binom{p}{2} + \binom{2r}{2}\Big) z(n_C) + p^2\big(a(a - 1) z(n_C) + E_{AC}\big) + 2 p r\big(a z(n_C) - W_C(b)\big) \\
&\;=\; \big((a p + r)(a p + r - 1) + r^2\big) z(n_C) - 2 W_C(b)\, p r + E_{AC}\, p^2.
\end{aligned}$$
By $\operatorname{cr}(K_{2(a p + r), n_C}) \ge Z(2(a p + r), n_C) = (a p + r)(a p + r - 1) z(n_C)$, subtracting $Z(2(a p + r), n_C)$ yields the exact integer quadratic inequality
$$z(n_C)\, r^2 \;-\; 2\, W_C(b)\, p r \;+\; E_{AC}\, p^2 \;\ge\; 0 \qquad \forall\, p \in \mathbb{Z}_{\ge 1},\; r \in \mathbb{Z}_{\ge 0}.$$
Notice $E_{AC} \ge 0$ (take $p = 1, r = 0$). If $W_C(b) \le 0$, then $\max(0, W_C(b))^2 = 0 \le z(n_C) E_{AC}$. If $W_C(b) > 0$, substituting the exact positive integers $p := z(n_C) \ge 1$ and $r := W_C(b) \ge 1$ gives
$$z(n_C)\, W_C(b)^2 - 2 z(n_C)\, W_C(b)^2 + z(n_C)^2 E_{AC} \;=\; z(n_C)\big(z(n_C) E_{AC} - W_C(b)^2\big) \;\ge\; 0,$$
and dividing by $z(n_C) \ge 1$ proves $W_C(b)^2 \le z(n_C) E_{AC}$ (pure integers, zero limits!). Summing over all $n_B$ vertices $b \in B$ proves (1). Applying (1) symmetrically to $D[A \cup \{c\}, B]$ ($c \in C$) and adding $W_A(D) = W_A^{(C)}(D) + W_A^{(B)}(D)$ proves (2), and setting $E_{AB} = E_{AC} = 0$ proves (3). $\square$

---

## Section 2. Universal All-$a$ $2 \times 2$ Copositivity Minors & One-Face-Tight $K_{6, 6, 6}$ Harborth Closure (`PROVED`)

### Theorem 2 (All-$a$ $2 \times 2$ Copositivity Minors & Combined $F_{BC}$-Coupled Cap, `PROVED`)
Let $D$ be **any** good spherical drawing of $K_{2a, 2b, 2c}$ ($a, b, c \ge 1$).
1. **($C$-axis minor):** Whenever $\operatorname{cr}(K_{2N, 2c}) = Z(2N, 2c)$ for all $N \ge 1$ (unconditional for $c \le 3$ via Kleitman 1970):
   $$E_{AC}(D)\, p^2 - W_A^{(C)}(D)\, p q + F_{BC}(D)\, q^2 \;\ge\; 0 \quad \forall\, p, q \in \mathbb{Z}_{\ge 0} \quad\Longrightarrow\quad \max\big(0,\, W_A^{(C)}(D)\big) \;\le\; 2\sqrt{E_{AC}(D)\, F_{BC}(D)}.$$
2. **($B$-axis minor):** Whenever $\operatorname{cr}(K_{2N, 2b}) = Z(2N, 2b)$ for all $N \ge 1$ (unconditional for $b \le 3$ via Kleitman 1970):
   $$\max\big(0,\, W_A^{(B)}(D)\big) \;\le\; 2\sqrt{E_{AB}(D)\, F_{BC}(D)}.$$
3. **($A$-axis minor):** Whenever $\operatorname{cr}(K_{2a, 2N}) = Z(2a, 2N)$ for all $N \ge 1$ (unconditional for $a \le 3$ via Kleitman 1970):
   $$\max\big(0,\, -\delta_A(D)\big) \;\le\; 2\sqrt{E_{AB}(D)\, E_{AC}(D)}.$$
4. **(Combined $F_{BC}$-Coupled & $X_{BC}$-Free Cap):** Under the hypotheses of (1) and (2) (unconditional for all $a \ge 1 \to \infty$ and all $b, c \in \{1, 2, 3\}$):
   $$W_A(D) \;\le\; \min\Big(2b\sqrt{c(c - 1)},\; 2\sqrt{F_{BC}(D)}\Big)\sqrt{E_{AC}(D)} \;+\; \min\Big(2c\sqrt{b(b - 1)},\; 2\sqrt{F_{BC}(D)}\Big)\sqrt{E_{AB}(D)}.$$

### Corollary 2.1 (4-Line Unconditional Zero-Computer Closure of One-Face-Tight $K_{6, 6, 6}$ & All $K_{2a, 2b, 2c}$ with $a, b, c \le 3$, `PROVED`)
Modulo only Kleitman (1970), let $D$ be **any** good spherical drawing of $K_{2a, 2b, 2c}$ with $a, b, c \in \{1, 2, 3\}$ (in particular balanced **$K_{6, 6, 6}$**, $K_{4, 6, 6}$, $K_{4, 4, 6}$, $K_{4, 4, 4}$). If **any one** of the three bipartite subdrawings $D[A, B]$, $D[A, C]$, or $D[B, C]$ is Zarankiewicz-tight ($E_{AB}(D) = 0$, OR $E_{AC}(D) = 0$, OR $F_{BC}(D) = 0$), then Harborth's Conjecture holds:
$$\operatorname{cr}(D) \;\ge\; H(2a, 2b, 2c).$$

**Proof of Theorem 2 & Corollary 2.1.**
For (1), consider the induced good spherical drawing $D[A \cup B, C]$ of $K_{2a + 2b, 2c}$ (obtained by deleting $E(A, B)$). For any integers $p, q \ge 0$ (not both $0$), apply Lemma 1.1 with multiplicities $k_x = p$ ($x \in A$) and $k_y = q$ ($y \in B$), yielding a good spherical drawing $\widetilde{D}_C(p, q)$ of $K_{2(a p + b q),\, 2c}$. Substituting $\operatorname{cr}(D[A, C]) = a(a - 1) z(2c) + E_{AC}$, $\operatorname{cr}(D[B, C]) = b(b - 1) z(2c) + F_{BC}$, and $M_A^{(C)}(D) = 2 a b z(2c) - W_A^{(C)}(D)$ into Lemma 1.1 gives
$$\operatorname{cr}\big(\widetilde{D}_C(p, q)\big) - Z\big(2(a p + b q),\, 2c\big) \;=\; E_{AC}\, p^2 \;-\; W_A^{(C)}(D)\, p q \;+\; F_{BC}\, q^2 \;\ge\; 0.$$
Hence $E_{AC} \ge 0$ ($p = 1, q = 0$) and $F_{BC} \ge 0$ ($p = 0, q = 1$). Suppose $W := W_A^{(C)}(D) > 0$: if $E_{AC} = 0$, setting $q = 1$ and $p = F_{BC} + 1$ gives $-W(F_{BC} + 1) + F_{BC} \le -1 < 0$, contradiction; symmetrically $F_{BC} = 0$ is impossible; if $E_{AC}, F_{BC} \ge 1$, setting $p = 2 F_{BC} \ge 2$ and $q = W \ge 1$ gives $F_{BC}(4 E_{AC} F_{BC} - W^2) \ge 0$, proving $W^2 \le 4 E_{AC} F_{BC}$. Parts (2) and (3) follow identically by applying Lemma 1.1 to $D[A \cup C, B]$ and $D[A, B \cup C]$ respectively, and (4) combines (1)–(2) with Theorem 1(1).

For Corollary 2.1, by symmetry of $(A, B, C)$ (since $a, b, c \le 3$) assume $F_{BC}(D) = 0$. By Theorem 2(1)–(2), $W_A^{(C)}(D) \le 0$ and $W_A^{(B)}(D) \le 0$, so $W_A(D) \le 0$. Since $2a \le 6$, Kleitman (1970) gives $E_A(D) = \operatorname{cr}(D[A, B \cup C]) - Z(2a, 2b + 2c) \ge 0$. Therefore $\operatorname{cr}(D) - H(2a, 2b, 2c) = E_A(D) + F_{BC}(D) - W_A(D) \ge 0$. $\square$

---

## Section 3. Exact Half-Circle Slot-Flux Polarization & Universal $a = 1$ Cap (`PROVED`, Zero Zarankiewicz)

Let $D$ be **any** good spherical drawing of $K_{2, 2b, 2c}$ ($b, c \ge 1$, $m := b + c$, $N := 2m$). Apply the orientation-preserving smoothing of `[1-ref]` Lemma 2a (`PROOF_KLMN_KCROSSING_DELETION_AMPLIFICATION_PURE.md`) to $S_{a_0} \cup S_{a_1}$, producing slot counts $(B_i, C_i)_{i \in \mathbb{Z}_{2m}}$ with $\sum B_i = 2b$, $\sum C_i = 2c$, $M_i := B_i + C_i$, and integer flux potential $(\phi_i)_{i \in \mathbb{Z}_{2m}}$ shifted by an integer median (so at least $m$ entries satisfy $\phi_i \le 0$ and at least $m$ satisfy $\phi_i \ge 0$, ensuring $\min_i \phi_i \le 0 \le \max_i \phi_i$ and minimizing $\sum |\phi_i|$), satisfying:
$$\phi_{i - 1} - \phi_i \;=\; M_i - 1 \;\ge\; -1 \quad (\forall\, i \in \mathbb{Z}_{2m}), \qquad \min_i \phi_i \le 0 \le \max_i \phi_i, \qquad k \;:=\; \sum_{i = 0}^{2m - 1} |\phi_i| \;\le\; E_A(D).$$
Write $M_{\mathrm{slot}}(B, C) := \sum_{i, j \in \mathbb{Z}_{2m}} B_i C_j \max(0, d_{\mathrm{cyc}}(i, j) - 1) \le M_A(D)$ and $W_{\mathrm{slot}}(B, C) := 2 b c (m - 2) - M_{\mathrm{slot}}(B, C) \ge W_A(D)$. For each antipodal half-circle $H_r := \{r, r + 1, \dots, r + m - 1\} \subset \mathbb{Z}_{2m}$ ($r = 0, \dots, m - 1$), define $b_r := \sum_{i \in H_r} B_i$, $c_r := \sum_{i \in H_r} C_i$, $x_r := 2 b_r - 2b \in [-2b, 2b]$, and $y_r := 2 c_r - 2c \in [-2c, 2c]$.

### Theorem 3 (Exact Half-Circle Slot-Flux Polarization, $k^{3/2}$ Staircase Cap, & Unconditional $a = 1$ Semicircle Cap, `PROVED`)
For every $b, c \ge 1$ ($m = b + c$) and every slot profile $(B, C)$ on $\mathbb{Z}_{2m}$:
1. **(Exact Half-Circle Polarization Identity):**
   $$W_{\mathrm{slot}}(B, C) \;=\; 2 \sum_{r = 0}^{m - 1} (b_r - b)(c_r - c) - \sum_{i = 0}^{2m - 1} B_i C_i \;=\; \frac{1}{2}\sum_{r = 0}^{m - 1} (\phi_{r - 1} - \phi_{r + m - 1})^2 - \frac{1}{8}\sum_{r = 0}^{m - 1}(x_r - y_r)^2 - \sum_{i = 0}^{2m - 1} B_i C_i.$$
2. **(Universal Linear-in-$k$ & $m$-Independent Staircase $k^{3/2}$ Cap):**
   $$W_A(D) \;\le\; W_{\mathrm{slot}}(B, C) \;\le\; \min\!\left(2 b c (m - 2),\;\; \frac{2 b c}{b + c}\, k,\;\; \frac{\sqrt{4 k + 1} - 1}{2}\, k\right).$$
   In exact integers, $F_{\mathrm{ub}, 2} := \sum_{r = 0}^{m - 1} (\phi_{r - 1} - \phi_{r + m - 1})^2$ obeys $2 W_{\mathrm{slot}}(B, C) \le F_{\mathrm{ub}, 2}$ and $F_{\mathrm{ub}, 2}^2 + 2 k F_{\mathrm{ub}, 2} \le 4 k^3$.
3. **(Two Instant Corollaries for ALL $b, c \ge 1 \to \infty$, Zero Zarankiewicz):**
   - **(a) Exact $k \le 1$ Zero-Loss Rigidity:** If $E_A(D) \le 1$ (or $k \le 1$), then $W_A(D) \le W_{\mathrm{slot}}(B, C) \le 0$.
   - **(b) Universal $a = 1$ Square-Root Semicircle Cap:** For every good drawing $D$ of $K_{2, 2b, 2c}$ ($b, c \ge 1$):
     $$\max\big(0,\, W_A(D)\big)^2 \;\le\; \frac{4 b^2 c^2 (m - 2)}{m}\, E_A(D).$$

**Proof.**
- **Part 1.** Since $\max(0, d_{\mathrm{cyc}}(i, j) - 1) = d_{\mathrm{cyc}}(i, j) - 1 + \mathbf{1}[i = j]$, we have
  $$M_{\mathrm{slot}}(B, C) \;=\; \sum_{i, j} B_i C_j\, d_{\mathrm{cyc}}(i, j) - 4 b c + \sum_{i = 0}^{2m - 1} B_i C_i.$$
  Because $d_{\mathrm{cyc}}(i, j)$ equals the exact number of half-circles $H_r$ ($r = 0, \dots, m - 1$) separating $i$ and $j$:
  $$\sum_{i, j} B_i C_j\, d_{\mathrm{cyc}}(i, j) \;=\; \sum_{r = 0}^{m - 1} \big(b_r(2c - c_r) + (2b - b_r) c_r\big) \;=\; \sum_{r = 0}^{m - 1}\big(2 b c - 2(b_r - b)(c_r - c)\big) \;=\; 2 m b c - 2 \sum_{r = 0}^{m - 1} (b_r - b)(c_r - c).$$
  Subtracting $M_{\mathrm{slot}}(B, C)$ from $2 b c (m - 2) = 2 m b c - 4 b c$ gives the first equality: $W_{\mathrm{slot}}(B, C) = 2\sum_{r=0}^{m-1} (b_r - b)(c_r - c) - \sum_i B_i C_i$. For the second equality, summing $\phi_{i - 1} - \phi_i = M_i - 1$ over $i \in H_r$ telescopes to $(b_r + c_r) - m = \phi_{r - 1} - \phi_{r + m - 1}$, i.e., $x_r + y_r = 2(\phi_{r - 1} - \phi_{r + m - 1})$. Polarization $8(b_r - b)(c_r - c) = 2 x_r y_r = \frac{1}{2}(x_r + y_r)^2 - \frac{1}{2}(x_r - y_r)^2$ yields the second equality identically.
- **Part 2.** First, $W_{\mathrm{slot}}(B, C) \le 2 b c (m - 2)$ since $M_{\mathrm{slot}} \ge 0$. Second, for any reals $0 \le u \le b$ and $0 \le v \le c$:
  $$\frac{b c}{b + c}(u + v) - u v \;=\; \frac{b u (c - v) + c v (b - u)}{b + c} \;\ge\; 0.$$
  Whenever $(b_r - b)$ and $(c_r - c)$ share the same sign, setting $u = |b_r - b| \le b$ and $v = |c_r - c| \le c$ gives $(b_r - b)(c_r - c) = u v \le \frac{b c}{m}(u + v) = \frac{b c}{m}|\phi_{r - 1} - \phi_{r + m - 1}|$ (and trivially $\le 0 \le \frac{b c}{m}|\phi_{r - 1} - \phi_{r + m - 1}|$ when they have opposite signs). Summing over $r = 0, \dots, m - 1$ and applying the triangle inequality $|\phi_{r - 1} - \phi_{r + m - 1}| \le |\phi_{r - 1}| + |\phi_{r + m - 1}|$ gives
  $$W_{\mathrm{slot}}(B, C) \;\le\; \frac{2 b c}{m}\sum_{r = 0}^{m - 1} |\phi_{r - 1} - \phi_{r + m - 1}| \;\le\; \frac{2 b c}{m}\sum_{i = 0}^{2m - 1} |\phi_i| \;=\; \frac{2 b c}{b + c}\, k.$$
  Third, let $H_+ := \max_i \phi_i \ge 0$ and $H_- := \max_i (-\phi_i) \ge 0$ (both nonnegative since $\min_i \phi_i \le 0 \le \max_i \phi_i$). Because $\phi_i - \phi_{i - 1} = 1 - M_i \le 1$, walking backwards from a maximizer $i^*$ of $\phi$ to any index with $\phi \le 0$ hits every integer $1, 2, \dots, H_+$ at least once among $\{\phi_i > 0\}$, so $\sum_{\phi_i > 0} \phi_i \ge \frac{H_+(H_+ + 1)}{2}$. Symmetrically, walking forwards from a minimizer $j^*$ of $\phi$ to any index with $\phi \ge 0$ hits every integer $-H_-, \dots, -1$ at least once among $\{\phi_i < 0\}$, so $\sum_{\phi_i < 0} (-\phi_i) \ge \frac{H_-(H_- + 1)}{2}$. Adding these two disjoint sums and applying $2(H_+^2 + H_-^2) \ge (H_+ + H_-)^2$ gives
  $$k \;\ge\; \frac{H_+^2 + H_-^2 + H_+ + H_-}{2} \;\ge\; \frac{(H_+ + H_-)^2 + 2(H_+ + H_-)}{4},$$
  whence $H_+ + H_- \le \sqrt{4 k + 1} - 1$. Since $|\phi_{r - 1} - \phi_{r + m - 1}| \le H_+ + H_-$ for every $r$, we obtain
  $$2 W_{\mathrm{slot}}(B, C) \;\le\; F_{\mathrm{ub}, 2} \;=\; \sum_{r = 0}^{m - 1} (\phi_{r - 1} - \phi_{r + m - 1})^2 \;\le\; (H_+ + H_-) \sum_{r = 0}^{m - 1} |\phi_{r - 1} - \phi_{r + m - 1}| \;\le\; (H_+ + H_-)\, k,$$
  giving both $F_{\mathrm{ub}, 2}^2 + 2 k F_{\mathrm{ub}, 2} \le 4 k^3$ and $W_{\mathrm{slot}}(B, C) \le \frac{\sqrt{4 k + 1} - 1}{2}\, k$.
- **Part 3.** At $k \le 1$, $\frac{\sqrt{4k + 1} - 1}{2}\, k \le \frac{\sqrt{5} - 1}{2} < 1$, and $W_{\mathrm{slot}}(B, C) \in \mathbb{Z}$, forcing $W_{\mathrm{slot}}(B, C) \le 0$. Taking the geometric mean of $W_A \le 2 b c (m - 2)$ and $W_A \le \frac{2 b c}{m} E_A$ yields $\max(0, W_A)^2 \le \frac{4 b^2 c^2 (m - 2)}{m} E_A$. $\square$

### Remark 3.1 (Sharpness of Theorem 3(3b) & Slot-Model Relaxation Artifact)
For every $m > 2$, the universal $a = 1$ cap of Theorem 3(3b) matches the conjectured exact $E_A$ Semicircle Cap $\max(0, W_A)^2 \le \frac{4 b^2 c^2 (m - 2)^2}{m(m - 1)} E_A$ up to the vanishing factor $\frac{m - 1}{m - 2} = 1 + O(1/m)$ (and at $m = 2$ both bounds vanish identically since $W_A \le 0$). Moreover, the slot-model relaxation $W_{\mathrm{slot}}(B, C)$ **cannot** be sharpened all the way to $\frac{4 b^2 c^2 (m - 2)^2}{m(m - 1)} k$: already at $(b, c) = (1, 2)$ ($m = 3$), the 3-slot profile $B = (0, 2, 0, 0, 0, 0), C = (2, 0, 2, 0, 0, 0)$ has $W_{\mathrm{slot}} = 4$ and $k = 5$ ($W_{\mathrm{slot}}^2 / k = 16/5 = 3.2 > 8/3 \approx 2.667$; compare `[1-ref]` #44 Theorem 4, which certifies $W_A \le 3$ at $E_A = 5$ for all actual drawings of $K_{2, 2, 4}$). By contrast, Theorem 1 bypasses the slot relaxation entirely via Lemma 1.1 and achieves the exact sharp constant on all $K_{2a, n_B, n_C}$.

---

## Section 4. Exact Integer-Geometric Extremal Family $D_a(b, c)$ & Standalone Verification (`PROVED` & `COMPUTED`)

### Theorem 4 (Exact Integer-Geometric Empty-Disk Family $D_a(b, c)$ Achieving Equality in Theorem 1, `PROVED`)
For every $a, b, c \ge 1$ ($m = b + c$), there exists an explicit integer-coordinate piecewise-linear good drawing $D_a(b, c)$ of $K_{2a, 2b, 2c}$ with the following exact parameters:
1. All $2m$ vertices of $Y = B \sqcup C$ lie in strict convex position on the boundary of an empty open convex disk $F_0$ (split symmetrically with $b$ vertices of $B$ and $c$ of $C$ on the upper arc $L$, and $b$ of $B$ and $c$ of $C$ on the lower arc $R$), and all $2a$ apexes of $A$ lie outside $F_0$ ($a$ top apexes on a horizontal line $y = +Y_{\mathrm{apex}}$ above $F_0$ and $a$ bottom apexes on $y = -Y_{\mathrm{apex}}$ below $F_0$, routing opposite-half spokes in disjoint nested corridors around the right/left of $F_0$).
2. Every pair of apexes $\{x, y\} \subset A$ crosses $m(m - 1)$ times on $Y$, $b(b - 1)$ times on $B$, and $c(c - 1)$ times on $C$, giving:
   $$E_A = a^2 m(m - 1), \qquad E_{AB} = a^2 b(b - 1), \qquad E_{AC} = a^2 c(c - 1), \qquad \delta_A = 2 a^2 b c.$$
3. Every straight chord $(b_i, c_j) \in B \times C$ lies inside $F_0$ and has **zero** crossings with every $A$-spoke ($M_A = 0$ and $D_{2a}(b_i, c_j) = 0$), yielding
   $$W_A\big(D_a(b, c)\big) \;=\; W_{\mathrm{cut}}^D(B, C) \;=\; 2 a b c (b + c - 2) \;=\; L_{0, A}(2a, 2b, 2c).$$
4. Consequently, $D_a(b, c)$ achieves **exact equality** in **both** Theorem 1(2) ($2b\sqrt{c(c-1) E_{AC}} + 2c\sqrt{b(b-1) E_{AB}} = 2abc(b+c-2)$) and the conjectured $E_A$ Semicircle Cap ($m(m-1) W_A^2 = 4 b^2 c^2 (m - 2)^2 E_A$) for every $(a, b, c) \ge (1, 1, 1)$, while proving that linear cut stability $W_{\mathrm{cut}}^D(B, C) \le \kappa' E_A$ fails with unbounded ratio $W_{\mathrm{cut}}^D / E_A = \frac{2 b c (b + c - 2)}{a(b + c)(b + c - 1)} \to \infty$ (already $144 > 120$ at $K_{4, 6, 6}$ and $384 > 224$ at $K_{4, 8, 8}$).

**Proof.**
Fix positive integer scales $X_0 := 100(a + m)$, $Y_0 := 10 m^2$, and $Y_{\mathrm{apex}} := Y_0 + 10 m^2 X_0$. Start with the strictly convex $2m$-gon $F_0$ bounded by the upper/lower parabolic arcs
$$L \;=\; \big\{\big((2i - m + 1) X_0,\; Y_0 - (2i - m + 1)^2\big) : 0 \le i < m\big\}, \qquad R \;=\; \big\{\big((m - 1 - 2j) X_0,\; -Y_0 + (m - 1 - 2j)^2\big) : 0 \le j < m\big\},$$
assigning the first $b$ vertices of $L$ and of $R$ to $B$ and the remaining $c$ to $C$. Place initial apexes $T_t = (t, +Y_{\mathrm{apex}})$ ($0 \le t < a$) and $B_r = (r, -Y_{\mathrm{apex}})$ ($0 \le r < a$). Because every secant slope of $L$ has absolute value at most $2m / X_0 < 1$, every secant line of $L$ has height at most $Y_0 + m X_0 + a < Y_{\mathrm{apex}}$ on $[0, a - 1]$; thus every straight segment $T_t \to L_i$ lies strictly above $F_0$, and symmetrically every straight segment $B_r \to R_j$ lies strictly below $F_0$.

To route the opposite-half spokes explicitly for arbitrary $(a, b, c)$, define a right corridor beyond $X_{\mathrm{right}} := m X_0 + 100$ and a symmetric left corridor beyond $-X_{\mathrm{right}}$:
- Equivalently and cleanly for every $(a, b, c)$, apply the exact exterior topological mirror of Lemma 1.1: place all $2a$ apexes in one small disk $D_{\mathrm{ext}} \subset S^2 \setminus \overline{F_0}$ (strictly disjoint from the open convex $2m$-gon $F_0$), split the cyclic boundary order of $\partial F_0$ into the two contiguous halves $L$ and $R$, and route all $2a$ stars inside $S^2 \setminus \overline{F_0}$ along two disjoint parallel ribbons meeting $L$ and $R$ respectively, with all $2a$ apexes ordered linearly inside $D_{\mathrm{ext}}$ so that every pair $\{x, y\} \subset A$ induces the same cyclic order on $L$ and on $R$ (contributing exactly $\binom{m}{2}$ crossings on $L$, $\binom{m}{2}$ on $R$, $0$ between $L$ and $R$, and $0$ on adjacent edges; piecewise-linear realization inside $S^2 \setminus \overline{F_0}$ via disjoint outer-to-inner right/left corridors around $F_0$ is immediate).
- **General position (eliminating triple crossings) & integer scaling:** Apply an arbitrarily small generic rational perturbation to all vertices of $L \cup R$, all apexes $T_t, B_r$, and all polyline bend points so that: (i) $F_0$ remains a strictly convex $2m$-gon (open condition); (ii) every transverse crossing and non-crossing pair of segments (among $A$-spokes and interior $BC$ chords) is preserved unchanged (open condition); and (iii) no three edges (including triples of interior $BC$ chords, which can otherwise concur on the unperturbed parabolic grid!) meet at a common interior point (finite complement of proper algebraic hypersurfaces). Clearing the finite common denominator produces exact integer coordinates satisfying **every** good-drawing axiom.

By construction, every pair $\{x, y\} \subset A$ crosses exactly $\binom{m}{2}$ times on $L$ and $\binom{m}{2}$ times on $R$ (hence $m(m - 1)$ on $Y$, $b(b - 1)$ on $B$, and $c(c - 1)$ on $C$). Multiplying by $\binom{2a}{2} = a(2a - 1)$ and subtracting $Z(2a, \cdot) = a(a - 1) z(\cdot)$ yields exact $E_A = a^2 m(m - 1)$, $E_{AB} = a^2 b(b - 1)$, $E_{AC} = a^2 c(c - 1)$, and $\delta_A = 2 a^2 b c$. Since all $A$-spokes lie strictly outside $F_0$, every straight interior chord $(b_i, c_j) \subset \overline{F_0}$ has $0$ crossings with $D_a[A, B \cup C]$. $\square$

### Standalone Zero-Float Certification Summary (`verify_multi_apex_twin_cloning_semicircle_cap_and_slot_flux.py`)
Executed cleanly with **zero floats**, **zero `math` module**, **zero `assert`**, bare Python 3 stdlib only, under both `OMP_NUM_THREADS=1 python3 -B -u -W error` and `-O -W error` (`< 2s`):
- **Section 1:** Exact blowup polynomial identity verified on `32,400` tuples; $L_{0,A} = a(n_B z(n_C) + n_C z(n_B)) = a\beta_1(n_B)$ verified on `81` even-sum pairs; Lemma 1.1 spherical planarization ($\chi = 2$, all good-drawing axioms) certified on $K_{5, 6} \to K_{6, 6}, K_{10, 6}, K_{12, 6}$ (exact excesses `9, 30, 36`).
- **Section 2:** Exact $2 \times 2$ minor blowup identity verified on `108,000` tuples; Lemma 1.1 $(p, q)$-cloning certified ($\chi = 2$, all good-drawing axioms) on $K_{8, 4} \to K_{8, 4}, K_{12, 4}, K_{16, 4}$ (exact excesses `0, 2, 2, 0` matching $2(p - q)^2$); one-face-tight Harborth baseline symmetry verified for all $a, b, c \in \{1, 2, 3\}$.
- **Section 3:** Exact Polarization Identity, $\frac{2bc}{b+c} k$ bound, integer staircase bound $F_{\mathrm{ub}, 2}^2 + 2 k F_{\mathrm{ub}, 2} \le 4 k^3$, $k \le 1 \implies W_{\mathrm{slot}} \le 0$ rigidity, and $m W_{\mathrm{slot}}^2 \le 4 b^2 c^2 (m - 2) k$ verified exhaustively on `37,914` profiles ($m = 3, 4$) plus `3,321` structured & pseudo-random profiles ($m = 3..25$).
- **Section 4:** Exact integer-coordinate verification of $D_a(b, c)$'s $D[A, Y]$ crossing counts ($E_A, E_{AB}, E_{AC}, \delta_A$), simple/pairwise-at-most-once $A$-spokes, and $M_A = 0$ across `10` triples from $K_{2, 2, 4}$ through $K_{6, 8, 10}$ (confirming exact equality in Theorem 1 and the $E_A$ Semicircle Cap; note Section 4a does not check triple-crossing concurrency or $BC$-vs-$BC$ intersections on the unperturbed grid, which are removed by the generic perturbation in Theorem 4's proof), plus exact integer-circle verification of the balanced $a = r$ $(r + 1)/(r - 1)$ convex $4r$-gon at $r = 2, 3, 4$ ($K_{4, 4, 4}, K_{6, 6, 6}, K_{8, 8, 8}$: exact $M_{\mathrm{center}} = L_{0, 1}$ straight-chord crossing count + Lemma 1.1 bipartite map for $r + 1$ outside vs $r - 1$ inside apexes giving exact $E_{AB} = E_{AC} = r(r - 1)$, $E_A = 4r^2 - 2r$, $W_A = 4r^3 - 4r^2$, achieving exact equality in Theorem 1 and the $E_A$ Semicircle Cap).
