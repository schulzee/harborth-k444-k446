# Good-Drawing Weighted Blow-Ups, Universal $k$-Crossing Star-Pair Deletion (All Sizes, Parities, & $k \ge 0$), and Exact Structural Obstructions for $K_{3,b,c}$, $K_{4,b,c}$, and All-Even Rays

> **AI-Provenance & Review Status:** Generated and audited by AI agents; **zero human peer review yet**. Independent human verification is encouraged.

**Date:** 2026-12-06  
**Status:** Pure-Mathematics Proof + Standalone Exact Stdlib Verification Suite (`verify_astra_global_reductions_deletion.py`, **96,831 checks passed, 0 failed**, bare Python `python3 -B -O -W error`, exact `int`/`Fraction` geometry, zero floats)  
**Scope Note (No Overclaim):** Harborth's Conjecture $\operatorname{cr}(K_{a,b,c}) = H(a,b,c)$ for general $(a,b,c)$ remains **open**. This note establishes three pure-mathematics advances building directly on and extending the global-reduction and star-pair deletion program:
1. **Theorem 1 (Good-Drawing Preservation & Exact Weighted Blow-Up):** Resolves the port-order / ribbon-transposition compatibility audit for vertex-cloning blow-ups $D[\mathbf{t}]$, proving the exact finite crossing formula and proving that **$D[\mathbf{t}]$ is a good drawing whenever $D$ is good**.
2. **Theorem 2 (Universal $k$-Crossing Star-Pair Deletion Theorem — ALL $a \ge 2$, ALL $b, c \ge 0$, ALL $k \ge 0$):** Generalizes antipodal ($k=0$) and one-crossing ($k=1$) star-pair deletion to **arbitrary** crossing count $k \ge 0$ between two complete stars $S_u, S_v$ ($u, v \in A$), handling closed loops in the orientation-preserving smoothing completely (proving $L = 0$ unconditionally for $k \le 3$, and folding arbitrary closed loops cleanly into their enclosing faces for all $k \ge 0$). Via exact BLUE–RED switch conservation and an extremal Step-1 $\ell^2$ lemma, we prove the exact cyclic flux-loss formula $Q(\phi)$ and the sharp sub-quadratic bound $Q(\phi) \le \left\lfloor \frac{2}{3} k \sqrt{4k+1} \right\rfloor$ (breaking the naive $k^2$ barrier down to $O(k^{3/2})$), together with exact small-$k$ bounds ($k=2$: $4$ even $N$, $3$ odd $N$; $k=3$: $5$ all $N$; $k=4$: $10$; $k=5$: $13$).
3. **Theorem 3 (Structural Corollaries for $K_{3,b,c}$, $K_{4,b,c}$, and All-Even Inclusion-Minimal Counterexamples):** At $a = 3$, the linear penalty $-k(a-3)$ vanishes identically, giving $d + E + \delta_w + I_{\mathrm{mix}} \le Q(\phi_{ij})$ for every pair in $A$ (including a positive cubic lower bound on $c(E_{BC}, S_u \cup S_v)$ in balanced $K_{3,N}$-optimal drawings); at $a = 4$, invoking $\operatorname{cr}(K_{2,b,c}) = H(2,b,c)$ rules out all antipodal pairs in $A$ and tightly constrains $k=1,2$ pairs; combining single-vertex deletion ($L=0$) with exact amplification rules out all-even inclusion-minimal counterexamples.

---

## §0. Notation

Let $z(n) := \lfloor n/2 \rfloor \lfloor (n-1)/2 \rfloor$, $Z(a,b) := z(a)z(b)$, and
$$H(a,b,c) \;:=\; z(a)z(b) + z(b)z(c) + z(c)z(a) + z(a)\lfloor bc/2 \rfloor + z(b)\lfloor ca/2 \rfloor + z(c)\lfloor ab/2 \rfloor$$
$$=\; z(a)z(b+c) + z(b)z(c) + z(b)\lfloor ac/2 \rfloor + z(c)\lfloor ab/2 \rfloor$$
(using $z(x+y) - z(x) - z(y) = \lfloor xy/2 \rfloor$ for all $x, y \in \mathbb{Z}_{\ge 0}$, with $H(0,b,c) = Z(b,c)$). A drawing $D$ of a simple graph $G$ on the sphere $S^2$ (or $\mathbb{R}^2$) is **good** if every edge is a simple Jordan arc avoiding non-incident vertices, no two adjacent edges cross, no two edges cross more than once, and all crossings are pairwise transverse (no triple crossings). Write $C(D)$ for the total number of crossings in $D$, and $c_D(E_1, E_2)$ for crossings between edge sets $E_1, E_2$.

---

## §1. Theorem 1: Orientation-Compatible Weighted Blow-Up & Good-Drawing Preservation

### Theorem 1 (Exact Weighted Blow-Up & Goodness Preservation)
*Let $D$ be any good drawing of a simple graph $G = (V, E)$ in $\mathbb{R}^2$, and assign every vertex $v \in V$ an integer clone weight $t_v \ge 1$. For each $v \in V$, partition the cyclic rotation of its incident edges $N(v)$ into two contiguous complementary arcs $N^+(v) \sqcup N^-(v)$. Then there exists a **good** drawing $D[\mathbf{t}]$ of the blown-up graph $G[\mathbf{t}]$ (replacing each $v$ by an independent set of $t_v$ twins and each edge $uv \in E$ by $K_{t_u, t_v}$) with exact crossing count*
$$C\big(D[\mathbf{t}]\big) \;=\; \sum_{\substack{\{uv, xy\} \in \mathrm{cr}(D)}} t_u t_v t_x t_y \;+\; \sum_{v \in V} \binom{t_v}{2} \left(\sum_{\{u, w\} \subset N^+(v)} t_u t_w + \sum_{\{u, w\} \subset N^-(v)} t_u t_w\right) \;+\; \sum_{uv \in E} \binom{t_u}{2}\binom{t_v}{2}.$$
*In particular, for uniform $t_v \equiv t$ and balanced contiguous splits $|N^+(v)| = \lfloor d_v/2 \rfloor, |N^-(v)| = \lceil d_v/2 \rceil$,*
$$C\big(D[t]\big) \;=\; t^4 C(D) \;+\; t^2 \binom{t}{2} \sum_{v \in V} z(d_v) \;+\; \binom{t}{2}^2 |E|,$$
*and $D[t]$ is a good drawing of $G[t]$.*

*Proof.*
By ambient isotopy, take $D$ to be piecewise-linear and choose pairwise disjoint closed disks $D_v$ ($v \in V$) avoiding all non-incident edges and crossings, pairwise disjoint crossing disks $\Delta_c$ around every crossing $c \in \mathrm{cr}(D)$, and narrow orientable ribbons (edge tubes) $T_{uv}$ around each edge $uv \in E$ outside $\bigcup_v D_v$ meeting only inside $\Delta_c$ for crossings $c$ involving $uv$.

1. **Vertex-disk fan routing inside $D_v$:** Identify $D_v$ orientation-preservingly with the square $[-1, 1]^2$ so that the $d_v$ ports on $\partial D_v$ corresponding to $N^+(v)$ lie in contiguous order along the top edge $y = +1$, and those of $N^-(v)$ lie in contiguous order along the bottom edge $y = -1$ (preserving the exact cyclic order around $\partial D_v$). Place the $t_v$ clones $v_0, \dots, v_{t_v-1}$ strictly left-to-right along $y = 0$: $-1 < x(v_0) < \dots < x(v_{t_v-1}) < 1$.
   - Partition each port interval $I_{v, w} \subset \partial D_v$ into $t_v$ disjoint sub-intervals ordered left-to-right by $i = 0, \dots, t_v-1$ (on both top and bottom boundaries).
   - Inside sub-interval $i$ of $I_{v, w}$, place $t_w$ distinct points in **any** chosen permutation of the far clones $j \in \{0, \dots, t_w-1\}$, and connect each point to $v_i$ by a straight line segment inside the top half-square $[-1,1]\times[0,1]$ (for $w \in N^+(v)$) or bottom half-square $[-1,1]\times[-1,0]$ (for $w \in N^-(v)$).
   - **Zero intra-bundle and same-port crossings:** All $t_w$ segments in bundle $(v_i, w)$ share the single apex $v_i$ and end at distinct points on $y = \pm 1$, so they never cross each other regardless of the chosen inner permutation of $j$. For $i_1 < i_2$ in the same port $w$, bundle $i_1$ lies strictly left of bundle $i_2$ at both $y = 0$ and $y = \pm 1$, so they are disjoint.
   - **Exact cross-port count:** Top and bottom half-squares meet only at the clones $v_i$ on $y=0$, giving zero crossings between $N^+(v)$ and $N^-(v)$. Within the same half-square, for distinct ports $w_1, w_2$ with $x(I_{v, w_1}) < x(I_{v, w_2})$ and distinct clones $i_1 < i_2$, cone $(v_{i_1}, w_1)$ and cone $(v_{i_2}, w_2)$ are disjoint, whereas every segment of cone $(v_{i_1}, w_2)$ crosses every segment of cone $(v_{i_2}, w_1)$ exactly once ($t_{w_1} t_{w_2}$ crossings). Summing over $\binom{t_v}{2}$ pairs $\{i_1, i_2\}$ and all same-side unordered pairs $\{w_1, w_2\}$ yields the middle term. All crossings inside $D_v$ are between **independent** edges ($v_{i_1} \ne v_{i_2}$ and $w_1 \ne w_2$).

2. **Orientation-compatible edge-tube transposition inside $T_{uv}$:** Parameterize the orientable ribbon $T_{uv} \cong [-1, 1] \times [0, 1]$ with $s = 0$ at $I_{u, v} \subset \partial D_u$, $s = 1$ at $I_{v, u} \subset \partial D_v$, and transverse coordinate $\xi \in [-1, 1]$ increasing from left to right when looking from $u$ toward $v$.
   - At $s = 0$, looking outward from $D_u$, increasing $\xi$ runs **clockwise** around $\partial D_u$: left-to-right on the top edge ($y = +1$) and right-to-left on the bottom edge ($y = -1$). Define $\tilde{i} := i$ if $v \in N^+(u)$ and $\tilde{i} := t_u - 1 - i$ if $v \in N^-(u)$; then the outer bundle order along increasing $\xi$ at $s = 0$ is $\tilde{i} = 0, \dots, t_u - 1$.
   - At $s = 1$, looking inward into $D_v$, increasing $\xi$ runs **counterclockwise** around $\partial D_v$: left-to-right on the bottom edge ($y = -1$) and right-to-left on the top edge ($y = +1$). Define $\tilde{j} := j$ if $u \in N^-(v)$ and $\tilde{j} := t_v - 1 - j$ if $u \in N^+(v)$; then the outer bundle order along increasing $\xi$ at $s = 1$ is $\tilde{j} = 0, \dots, t_v - 1$.
   - Exploiting the free inner-order choice from Step 1, order the inner strands along increasing $\xi$ at $s = 0$ by $\tilde{j} = 0, \dots, t_v - 1$ (giving $\mathrm{pos}_0(\tilde{i}, \tilde{j}) = t_v \tilde{i} + \tilde{j}$) and at $s = 1$ by $\tilde{i} = 0, \dots, t_u - 1$ (giving $\mathrm{pos}_1(\tilde{i}, \tilde{j}) = t_u \tilde{j} + \tilde{i}$).
   - Pick a crossing-free sub-interval $[s_1, s_2] \subset (0, 1)$ of $T_{uv}$ disjoint from all $\Delta_c$. Run all $t_u t_v$ strands strictly parallel on $[0, s_1]$ (in order $\mathrm{pos}_0$) and on $[s_2, 1]$ (in order $\mathrm{pos}_1$), and connect $\mathrm{pos}_0$ at $s_1$ to $\mathrm{pos}_1$ at $s_2$ by straight segments (perturbed slightly while preserving strict orders at $s_1, s_2$ to remove triple crossings). Two strands $(\tilde{i}_1, \tilde{j}_1)$ and $(\tilde{i}_2, \tilde{j}_2)$ cross in $T_{uv}$ if and only if they form an inversion between $\mathrm{pos}_0$ and $\mathrm{pos}_1$, i.e., $(\tilde{i}_1 - \tilde{i}_2)(\tilde{j}_1 - \tilde{j}_2) < 0$. This yields **zero** adjacent crossings ($\tilde{i}_1 = \tilde{i}_2$ or $\tilde{j}_1 = \tilde{j}_2$ are never inverted) and **exactly** $\binom{t_u}{2}\binom{t_v}{2}$ crossings, all between independent edges.

3. **Old crossing disks & goodness verification:** At each old crossing $c = \{uv, xy\} \in \mathrm{cr}(D)$, tubes $T_{uv}$ and $T_{xy}$ cross transversely in a $t_u t_v \times t_x t_y$ grid, contributing $t_u t_v t_x t_y$ crossings. Small generic perturbations of port/tube endpoints eliminate all triple crossings without altering pairwise crossings. To verify goodness of $D[\mathbf{t}]$:
   - Every edge is a simple Jordan arc avoiding non-incident vertices (monotone inside $D_u, T_{uv}, D_v$).
   - Every crossing in $D[\mathbf{t}]$ is between independent edges.
   - Two edges $e_1 = u_{i_1} v_{j_1}$ and $e_2 = x_{i_2} y_{j_2}$ of $G[\mathbf{t}]$ project to old edges $\bar{e}_1 = uv, \bar{e}_2 = xy \in E(G)$:
     - If $\bar{e}_1 = \bar{e}_2$: they can cross **only** in $T_{uv}$ (at most once; $D$ has no self-crossings, and same-port bundles do not cross in $D_u, D_v$).
     - If $\bar{e}_1, \bar{e}_2$ share a single vertex $w \in V(G)$: they can cross **only** in $D_w$ (at most once; $D$ is good so $\bar{e}_1, \bar{e}_2$ do not cross in $D$).
     - If $\bar{e}_1, \bar{e}_2$ are vertex-disjoint: they can cross **only** in $\Delta_c$ if $\bar{e}_1, \bar{e}_2$ cross at $c$ in $D$ (at most once since $D$ is good).
   Hence no pair of edges crosses more than once, and $D[\mathbf{t}]$ is a good drawing. $\square$

---

## §2. Theorem 2: Universal $k$-Crossing Star-Pair Deletion Theorem (All $k \ge 0$)

### Lemma 2a (Orientation-Preserving Smoothing, Loop-Tolerant Slot Projection, & Exact Face-Flux Telescoping)
*Let $D$ be any good drawing of $K_{a, b, c}$ ($a \ge 2$, $N := b + c \ge 2$) on $S^2$, and let $u, v \in A$ be two vertices whose complete stars $S_u$ and $S_v$ cross each other exactly $k$ times ($k \ge 0$). Orient every edge $ux$ ($x \in B \cup C$) from $u$ to $x$ (color **BLUE**) and every edge $xv$ from $x$ to $v$ (color **RED**). Smooth all $k$ crossings inside pairwise disjoint tiny disks $\Delta_{p_1}, \dots, \Delta_{p_k}$ in the orientation-preserving way (`in_B -> out_R` as **Strand 1**, `in_R -> out_B` as **Strand 2**). Then:*
1. *The resulting embedded planar $1$-manifold $\widetilde{\Gamma} \subset S^2$ decomposes into $N$ pairwise internally-disjoint simple directed $u$-$v$ paths $\widetilde{P}_0, \dots, \widetilde{P}_{N-1}$ (bounding $N$ open disk faces $F_0, \dots, F_{N-1}$ in cyclic order around $S^2$, where $F_r$ lies between $\widetilde{P}_r$ and $\widetilde{P}_{r+1}$, indices mod $N$) together with $L \ge 0$ pairwise disjoint simple closed loops $\widetilde{O}_1, \dots, \widetilde{O}_L$, each contained in a unique face $F_r$. Moreover, for $k \le 3$, $L = 0$ unconditionally.*
2. *For every leaf $x \in B \cup C$, define its cyclic slot $\mathrm{slot}(x) := r \in \mathbb{Z}_N$ if $x \in \widetilde{P}_r$ or $x \in \widetilde{O}_\ell \subset F_r$, and let $M_r := \#\{x \in B \cup C : \mathrm{slot}(x) = r\} \ge 0$ ($\sum_{r=0}^{N-1} M_r = N$). Then every $BC$ edge $bc$ crosses $S_u \cup S_v$ at least $\max\big(0,\, \operatorname{dist}_{C_N}(\mathrm{slot}(b), \mathrm{slot}(c)) - 1\big)$ times.*
3. *Let $c_r$ be the number of smoothing disks $\Delta_p$ lying in face $F_r$ ($\sum_{r=0}^{N-1} c_r = k$), and define the signed boundary flux onto $\widetilde{P}_{r+1}$:*
   $$\phi_r \;:=\; \sum_{\Delta_p \subset F_r} \Big(\mathbf{1}\big[\mathrm{Strand\,2}(p) \in \widetilde{P}_{r+1}\big] - \mathbf{1}\big[\mathrm{Strand\,1}(p) \in \widetilde{P}_{r+1}\big]\Big) \;\in\; \mathbb{Z}.$$
   *Then for every $r \in \mathbb{Z}_N$:*
   $$|\phi_r| \le c_r, \qquad \sum_{r=0}^{N-1} |\phi_r| \le k, \qquad M_r - 1 = \phi_{r-1} - \phi_r, \qquad \text{and} \qquad \phi_r - \phi_{r-1} \le 1.$$

*Proof.*
**1. Decomposition & $L = 0$ for $k \le 3$.** Since $D$ is good, no edge of $S_u$ crosses another edge of $S_u$, no edge of $S_v$ crosses another edge of $S_v$, and every crossing $p$ is transverse between a BLUE edge $u x$ and a RED edge $y v$ with $x \ne y$ (and each pair crosses at most once). Around each crossing $p$, the cyclic order of rays alternates incoming and outgoing pairs so the unique planar orientation-preserving smoothing joins `in_B -> out_R` (Strand 1, switching BLUE $\to$ RED) and `in_R -> out_B` (Strand 2, switching RED $\to$ BLUE) inside $\Delta_p$ without crossings. Every vertex of $\widetilde{\Gamma} \setminus \{u, v\}$ has $\deg^- = \deg^+ = 1$, $u$ has $\deg^+ = N, \deg^- = 0$, and $v$ has $\deg^- = N, \deg^+ = 0$, giving the decomposition into $N$ simple $u$-$v$ paths and $L \ge 0$ closed loops disjoint from $\widetilde{\mathcal{F}} := \bigcup_r \widetilde{P}_r$.

To verify $L = 0$ for $k \le 3$: any closed loop $\widetilde{O}$ alternates BLUE and RED arcs, so it contains at least one RED $\to$ BLUE switch (a Strand 2 of some crossing $p$).
- $1$ crossing on $\widetilde{O}$: forces `p -> x -> p`, so adjacent edges $ux, xv$ cross — impossible.
- $2$ crossings on $\widetilde{O}$: either two Strand-2 crossings with two leaves $x_1, x_2$ (a 2-crossing $K_{2,2} = C_4$: the Jordan curve $p_1 \to x_1 \to p_2 \to v \to p_1$ has both remaining rays at $p_1$ on the same side, forcing an even number of crossings with $p_1 \to x_2 \to p_2 \to u \to p_1$, contradicting a single crossing at $p_2$!), or one Strand-2 and one Strand-1 crossing with zero leaves (forces a double crossing between the same pair $ux$ and $yv$ — impossible).
- $3$ crossings on $\widetilde{O}$ (so $k = 3$ and all 3 crossings lie on $\widetilde{O}$): either 3 Strand-2 crossings (3 leaves) or 2 Strand-2 and 1 Strand-1 crossing (1 leaf). In both cases, checking the complementary strands at the 3 crossings shows they lie on **three distinct** $u$-$v$ paths $\widetilde{P}_{i_1}, \widetilde{P}_{i_2}, \widetilde{P}_{i_3}$ of $\widetilde{\mathcal{F}}$. Since $\widetilde{O}$ lies inside a single open face $F_r$ of $\widetilde{\mathcal{F}}$ whose boundary touches only two paths ($\widetilde{P}_r$ and $\widetilde{P}_{r+1}$), $\widetilde{O}$ cannot touch three distinct paths — contradiction.

**2. Dual distance lower bound (including loops).** Fix any $b \in B, c \in C$ with $i = \mathrm{slot}(b), j = \mathrm{slot}(c)$, and $d = \operatorname{dist}_{C_N}(i, j)$. The open arc $bc$ misses all vertices and all smoothing disks $\Delta_p$. If $b \in \widetilde{P}_i$, $bc$ enters one of $\{F_{i-1}, F_i\}$ near $b$; if $b \in \widetilde{O}_\ell \subset F_i$, $bc$ starts directly inside the open face $F_i \in \{F_{i-1}, F_i\}$. Symmetrically, $bc$ finishes in $\{F_{j-1}, F_j\}$. Every transition between adjacent faces of $\widetilde{\mathcal{F}}$ crosses a path $\widetilde{P}_t$ away from all vertices and $\Delta_p$, hence at a distinct crossing of $bc$ with $S_u \cup S_v$. The dual-cycle distance between $\{i-1, i\}$ and $\{j-1, j\}$ is $\max(0, d - 1)$.

**3. Exact BLUE–RED switch conservation & telescoping.** Along every path $\widetilde{P}_r$ (starting BLUE at $u$, ending RED at $v$), the net number of BLUE $\to$ RED minus RED $\to$ BLUE switches is $+1$. Since each leaf is a BLUE $\to$ RED switch, each Strand 1 is BLUE $\to$ RED, and each Strand 2 is RED $\to$ BLUE:
$$m(\widetilde{P}_r) + \#(\text{Strand 1 on } \widetilde{P}_r) - \#(\text{Strand 2 on } \widetilde{P}_r) = 1.$$
Similarly, along every closed loop $\widetilde{O}_\ell$:
$$m(\widetilde{O}_\ell) + \#(\text{Strand 1 on } \widetilde{O}_\ell) - \#(\text{Strand 2 on } \widetilde{O}_\ell) = 0.$$
Summing over $\mathcal{C}(r) := \{\widetilde{P}_r\} \cup \{\widetilde{O}_\ell \subset F_r\}$ gives
$$M_r - 1 = \sum_{C \in \mathcal{C}(r)} \Big(\#(\text{Strand 2 on } C) - \#(\text{Strand 1 on } C)\Big).$$
Every smoothing disk $\Delta_p$ lies in a unique face $F_t$ and touches only components in $\{\widetilde{P}_t, \widetilde{P}_{t+1}\} \cup \{\widetilde{O}_\ell \subset F_t\}$:
- If $t = r - 1$: $\Delta_p$ can touch $\widetilde{P}_r$ (and no loop in $F_r$), contributing $\mathbf{1}[\mathrm{Strand\,2}(p) \in \widetilde{P}_r] - \mathbf{1}[\mathrm{Strand\,1}(p) \in \widetilde{P}_r]$; summing over $\Delta_p \subset F_{r-1}$ gives $+\phi_{r-1}$.
- If $t = r$: both strands of $\Delta_p$ lie in $\mathcal{C}(r) \sqcup \{\widetilde{P}_{r+1}\}$, where Strand 2 minus Strand 1 sums to $1 - 1 = 0$; hence $\Delta_p$'s contribution to $\mathcal{C}(r)$ is minus its contribution to $\widetilde{P}_{r+1}$, summing over $\Delta_p \subset F_r$ to $-\phi_r$.
- If $t \notin \{r-1, r\}$: contribution is $0$.

Thus $M_r - 1 = \phi_{r-1} - \phi_r$. Since $M_r \ge 0$, $\phi_r - \phi_{r-1} = 1 - M_r \le 1$. Finally, each term in $\phi_r$ lies in $\{-1, 0, +1\}$, so $|\phi_r| \le c_r$ and $\sum_r |\phi_r| \le \sum_r c_r = k$. $\square$

---

### Lemma 2b (Exact Cyclic Distance-Loss Quadratic Form)
*For any integer $N \ge 2$ ($s := \lfloor N/2 \rfloor$) and any multiplicity vector $\mathbf{M} = (M_0, \dots, M_{N-1}) \in \mathbb{Z}_{\ge 0}^N$ with $M_r - 1 = \phi_{r-1} - \phi_r$ ($\phi \in \mathbb{Z}^N$, indices mod $N$), let $\Sigma(\mathbf{M}) := \sum_{0 \le r < t < N} M_r M_t \operatorname{dist}_{C_N}(r, t)$. Then for BOTH even and odd $N$:*
$$\Sigma(\mathbf{1}) - \Sigma(\mathbf{M}) \;=\; Q(\phi) \;:=\; \frac{1}{2} \sum_{j=0}^{N-1} \big(\phi_j - \phi_{j+s}\big)^2 \;=\; \sum_{r=0}^{N-1} \phi_r^2 \;-\; \sum_{r=0}^{N-1} \phi_r \phi_{r+s}.$$

*Proof.*
Let $I_j := \{j, j+1, \dots, j+s-1\} \pmod N$ be the $N$ cyclic intervals of length $s$, and let $X_j := \sum_{r \in I_j} M_r$. Every unordered pair of marks at cyclic distance $d \in \{0, \dots, s\}$ is separated by **exact** count $2d$ of the $N$ intervals $I_j$ (for even $N = 2s$, each of the $s$ unordered semicircle splits appears twice as $I_j$ and $I_{j+s}$; for odd $N = 2s+1$, $d$ intervals contain the first mark only and $d$ contain the second mark only). Hence $\Sigma(\mathbf{M}) = \frac{1}{2} \sum_{j=0}^{N-1} X_j(N - X_j)$.
- For even $N = 2s$: $s^2 - X_j(2s - X_j) = (X_j - s)^2$.
- For odd $N = 2s+1$: $s(s+1) - X_j(2s+1 - X_j) = (X_j - s)^2 - (X_j - s)$, and $\sum_{j=0}^{N-1} (X_j - s) = s N - s N = 0$.

Thus in **both** parities, $\Sigma(\mathbf{1}) - \Sigma(\mathbf{M}) = \frac{1}{2}\sum_{j=0}^{N-1} (X_j - s)^2$. Telescoping $X_j - s = \sum_{r=j}^{j+s-1} (M_r - 1) = \sum_{r=j}^{j+s-1} (\phi_{r-1} - \phi_r) = \phi_{j-1} - \phi_{j+s-1}$ and re-indexing $j \mapsto j+1$ gives $Q(\phi)$. $\square$

---

### Lemma 2c (Exact Step-1 $\ell^2$ Extremal Lemma)
*For every integer $m \ge 0$, let $h := \lfloor (\sqrt{8m+1} - 1)/2 \rfloor$ and $r := m - \frac{h(h+1)}{2} \in \{0, \dots, h\}$, and define*
$$S(m) \;:=\; \frac{h(h+1)(2h+1)}{6} + r^2.$$
*Then for any sequence $x_0, x_1, \dots, x_N \in \mathbb{Z}_{\ge 0}$ with $x_0 = 0$, $x_j \le x_{j-1} + 1$ ($1 \le j \le N$), and $\sum_{j=1}^N x_j = m$:*
$$\sum_{j=1}^N x_j^2 \;\le\; S(m) \;\le\; \frac{m\sqrt{8m+1}}{3},$$
*with equality in the second inequality at every triangular number $m = \frac{h(h+1)}{2}$.*

*Proof.*
For $m = 0$ both sides vanish; let $m \ge 1$. For each integer $t \ge 1$, set $c_t := \#\{j \in \{1, \dots, N\} : x_j \ge t\}$. Then $\sum_{t \ge 1} c_t = m$ and $\sum_{j=1}^N x_j^2 = \sum_{t \ge 1} (2t - 1) c_t$. Let $h' := \max_j x_j \ge 1$. Because $x_0 = 0$ and $x$ increases by at most $+1$ per step, for every $2 \le t \le h'$ the first index achieving $x_j \ge t$ is preceded by an index with $x_{j'} = t - 1$; hence $c_{t-1} \ge c_t + 1$. Thus $c_1 > c_2 > \dots > c_{h'} \ge 1$, so $\frac{h'(h'+1)}{2} \le m$ and $h' \le h$.

Write $d_t := c_t - (h' + 1 - t)$, so $d_1 \ge d_2 \ge \dots \ge d_{h'} \ge 0$ with $\sum_{t=1}^{h'} d_t = r' := m - \frac{h'(h'+1)}{2} \ge 0$.
- If $h' = h$ (so $0 \le r' = r \le h$): among non-increasing nonnegative integer vectors $(d_1, \dots, d_h)$ summing to $r \le h$, any entry $d_i \ge 2$ can be decremented while incrementing the first zero entry $d_j = 0$ ($j > i$), strictly increasing $\sum (2t-1) d_t$ by $2(j-i) > 0$. The unique maximizer is $d = (1^r, 0^{h-r})$, giving $\sum (2t-1)d_t \le r^2$, hence $\sum x_j^2 \le \frac{h(h+1)(2h+1)}{6} + r^2 = S(m)$.
- If $h' \le h - 1$: by Chebyshev's sum inequality (since $2t - 1$ is increasing and $d_t$ is non-increasing),
  $$\sum_{t=1}^{h'} (2t - 1) d_t \;\le\; \frac{1}{h'} \left(\sum_{t=1}^{h'} (2t - 1)\right) r' \;=\; h' r'.$$
  Hence $\sum x_j^2 \le G(h') := \frac{h'(h'+1)(2h'+1)}{6} + h'\big(m - \frac{h'(h'+1)}{2}\big) = h' m - \frac{h'^3 - h'}{6}$. Observe that for every $1 \le j \le h - 1$, $G(j+1) - G(j) = m - \frac{j(j+1)}{2} > 0$, so $G(h') \le G(h - 1)$. Moreover, comparing $G(h-1)$ directly with $S(m)$ (using $m = \frac{h(h+1)}{2} + r$):
  $$S(m) - G(h - 1) \;=\; \left(\frac{h(h+1)(2h+1)}{6} + r^2\right) - \left((h-1)\left(\frac{h(h+1)}{2} + r\right) - \frac{(h-1)h(h-2)}{6}\right)$$
  $$=\; r^2 - (h-1)r + \frac{h(h-1)}{2} \;=\; \left(r - \frac{h-1}{2}\right)^2 + \frac{h^2 - 1}{4} \;\ge\; 0$$
  for all $h \ge 1$! Thus $\sum x_j^2 \le S(m)$ for all $h' \le h$.

Finally, to prove $S(m) \le \frac{m\sqrt{8m+1}}{3}$: set $t := h + \frac{1}{2}$, so $m = \frac{t^2 - 1/4}{2} + r$, $8m + 1 = 4(t^2 + 2r)$, and $3 S(m) = t^3 - \frac{t}{4} + 3r^2$. Since $2r \le 2h = 2t - 1 < 2t + 1$, we have $\sqrt{t^2 + 2r} < t + 1$, whence
$$\sqrt{t^2 + 2r} \;=\; t + \frac{2r}{t + \sqrt{t^2 + 2r}} \;\ge\; t + \frac{2r}{2t + 1}.$$
Therefore,
$$m\sqrt{8m+1} - 3 S(m) \;\ge\; \left(t^2 + 2r - \frac{1}{4}\right)\left(t + \frac{2r}{2t+1}\right) - \left(t^3 - \frac{t}{4} + 3r^2\right) \;=\; \frac{r\big(6t^2 + 2t - \tfrac{1}{2} - r(6t - 1)\big)}{2t + 1}.$$
Since $r \le t - \frac{1}{2}$, the numerator factor is $\ge 6t^2 + 2t - \frac{1}{2} - (t - \frac{1}{2})(6t - 1) = 6t - 1 > 0$. Equality holds iff $r = 0$. $\square$

---

### Corollary 2d (Universal $O(k^{3/2})$ Closed-Form & Sharp Small-$k$ Flux Bounds)
*For every $N \ge 2$, $k \ge 0$, and every $\phi \in \mathbb{Z}^N$ satisfying $\sum_{r=0}^{N-1} |\phi_r| \le k$ and $\phi_r - \phi_{r-1} \le 1$:*
1. *Universal bound:*
   $$Q(\phi) \;\le\; \max_{0 \le j \le k} \left\lfloor \Big(\sqrt{S(j)} + \sqrt{S(k - j)}\Big)^2 \right\rfloor \;\le\; \left\lfloor \frac{2}{3}\, k \sqrt{4k + 1} \right\rfloor.$$
2. *Sharp small-$k$ bounds:*
   - $k = 0$: $Q(\phi) = 0$;
   - $k = 1$: $Q(\phi) \le 1$;
   - $k = 2$: $Q(\phi) \le 4$ (even $N$), $Q(\phi) \le 3$ (odd $N$);
   - $k = 3$: $Q(\phi) \le 5$ (all $N \ge 2$);
   - $k = 4$: $Q(\phi) \le 10$ (all $N \ge 2$);
   - $k = 5$: $Q(\phi) \le 13$ (all $N \ge 2$).

*Proof.*
If $\min_r \phi_r > 0$, replace $\phi$ by $\phi - (\min \phi)\mathbf{1}$; if $\max_r \phi_r < 0$, replace $\phi$ by $\phi - (\max \phi)\mathbf{1}$. This preserves $Q(\phi)$ and $\phi_r - \phi_{r-1} \le 1$, does not increase $\sum |\phi_r| \le k$, and ensures $\min_r \phi_r \le 0 \le \max_r \phi_r$. Write $\phi = \phi^+ - \phi^-$ with $\phi^+_r := \max(\phi_r, 0)$, $\phi^-_r := \max(-\phi_r, 0)$, $k_+ := \sum \phi^+_r$, $k_- := \sum \phi^-_r$ ($k_+ + k_- \le k$). Then $\min \phi^+ = \min \phi^- = 0$, $\phi^+_r \le \phi^+_{r-1} + 1$, and $\phi^-_r \le \phi^-_{r+1} + 1$. Cutting each circle at a zero entry and applying Lemma 2c (reversing index order for $\phi^-$) yields $\|\phi^+\|_2^2 \le S(k_+)$ and $\|\phi^-\|_2^2 \le S(k_-)$. Expanding $Q(\phi) = \sum \phi_r^2 - \sum \phi_r \phi_{r+s}$, dropping $-\sum \phi^+_r \phi^+_{r+s} - \sum \phi^-_r \phi^-_{r+s} \le 0$, and applying Cauchy–Schwarz to $\sum \phi^+_r \phi^-_{r+s} + \sum \phi^-_r \phi^+_{r+s} \le 2\|\phi^+\|_2 \|\phi^-\|_2$ gives
$$Q(\phi) \;\le\; \big(\|\phi^+\|_2 + \|\phi^-\|_2\big)^2 \;\le\; \big(\sqrt{S(k_+)} + \sqrt{S(k_-)}\big)^2.$$
Since $Q(\phi) \in \mathbb{Z}$ and $S$ is non-decreasing, taking the floor gives the first bound. Next, $f(x) := \sqrt{\frac{x\sqrt{8x+1}}{3}}$ satisfies $(\ln f)''(x) + ((\ln f)'(x))^2 = \frac{-48x^2 - 8x - 1}{4x^2(8x+1)^2} < 0$ on $x > 0$, so $f$ is strictly concave. By Lemma 2c and Jensen's inequality,
$$\sqrt{S(k_+)} + \sqrt{S(k_-)} \;\le\; f(k_+) + f(k_-) \;\le\; 2 f(k/2) \;=\; \sqrt{\frac{2}{3}\, k\sqrt{4k+1}},$$
and squaring gives $Q(\phi) \le \lfloor \frac{2}{3} k \sqrt{4k+1} \rfloor$.

For the sharp small-$k$ values:
- $k=0, 1$: immediate ($S(0)=0, S(1)=1$).
- $k=2$: height $\ge 2$ needs mass $\ge 3$, so $|\phi_r| \in \{0, 1\}$ with at most 2 nonzero entries ($\sum \phi_r^2 \le 2$). For even $N=2s$, at most 2 terms of $-\sum \phi_r \phi_{r+s}$ are nonzero ($Q \le 4$); for odd $N=2s+1$, $a+s \equiv b$ and $b+s \equiv a$ cannot both hold ($2s \equiv -1 \not\equiv 0 \pmod N$), so at most 1 term is nonzero ($Q \le 3$).
- $k=3$: $S(3) = 5$ (if $k_+ k_- = 0$), and $\lfloor (\sqrt{S(2)} + \sqrt{S(1)})^2 \rfloor = \lfloor 3 + 2\sqrt{2} \rfloor = 5$.
- $k=4$: $S(4) = 6$, $\lfloor (\sqrt{S(3)}+\sqrt{S(1)})^2 \rfloor = \lfloor 6 + 2\sqrt{5} \rfloor = 10$, $(2\sqrt{S(2)})^2 = 8 \implies Q \le 10$.
- $k=5$: $S(5) = 9$, $\lfloor (\sqrt{S(4)}+\sqrt{S(1)})^2 \rfloor = 11$, $\lfloor (\sqrt{S(3)}+\sqrt{S(2)})^2 \rfloor = \lfloor 7 + 2\sqrt{10} \rfloor = 13 \implies Q \le 13$. $\square$

---

### Theorem 2 (Universal $k$-Crossing Star-Pair Deletion Theorem — All Sizes, All Parities, All $k \ge 0$)
*Let $D$ be any good drawing of $K_{a, b, c}$ with $a \ge 2$ and $b, c \ge 0$ ($N := b + c$). Fix two vertices $u, v \in A$ whose complete stars $S_u, S_v$ cross each other exactly $k$ times ($k \ge 0$), and put $D' := D - \{u, v\}$. Let*
$$E \;:=\; \sum_{w \in A \setminus \{u, v\}} \Big(c_D\big(K_{3, N}(u, v, w)\big) - z(N)\Big) \;\ge\; 0$$
*be the total $K_{3, N}$ excess, and let $I_{\mathrm{mix}} := \sum_{r=0}^{N-1} b_r c_r \ge 0$ be the number of mixed $B \times C$ leaf pairs sharing a slot in Lemma 2a (with $I_{\mathrm{mix}} = 0$ if $b=0$ or $c=0$). Then*
$$C(D) - C(D') \;\ge\; H(a, b, c) - H(a - 2, b, c) \;-\; k(a - 3) \;-\; Q(\phi) \;+\; I_{\mathrm{mix}} \;+\; E,$$
*and consequently, for all $a \ge 2$, $b, c \ge 0$, and $k \ge 0$:*
$$C(D) - C(D') \;\ge\; H(a, b, c) - H(a - 2, b, c) \;-\; k(a - 3) \;-\; \left\lfloor \frac{2}{3}\, k\sqrt{4k+1} \right\rfloor \;+\; I_{\mathrm{mix}} \;+\; E.$$
*In particular:*
- *$k = 0$: $C(D) - C(D') \ge H(a,b,c) - H(a-2,b,c) + E$ (exact antipodal deletion);*
- *$k = 1$: $C(D) - C(D') \ge H(a,b,c) - H(a-2,b,c) - (a-2) + I_{\mathrm{mix}} + E$ (exact 1-crossing deletion);*
- *$k = 2$: $C(D) - C(D') \ge H(a,b,c) - H(a-2,b,c) - (2a - 2 - \mathbf{1}[N\text{ odd}]) + I_{\mathrm{mix}} + E$;*
- *$k = 3$: $C(D) - C(D') \ge H(a,b,c) - H(a-2,b,c) - (3a - 4) + I_{\mathrm{mix}} + E$.*

*Proof.*
Partition the crossings removed upon deleting $\{u, v\}$ into three pairwise disjoint subsets:
1. **Internal crossings $c_D(S_u, S_v) = k$.**
2. **Other $A$-stars:** For each $w \in A \setminus \{u, v\}$, since $D$ is good, no star self-crosses, so $c_D(S_w, S_u \cup S_v) = c_D(K_{3, N}(u, v, w)) - k = z(N) - k + E_w$ with $E_w \ge 0$. Summing over $a - 2$ choices of $w$ gives $(a - 2)(z(N) - k) + E$.
3. **$BC$ edges:** If $b = 0$ or $c = 0$, $c z(b) + b z(c) = I_{\mathrm{mix}} = 0$ and $c_D(E_{BC}, S_u \cup S_v) = 0 \ge -Q(\phi)$ trivially. Otherwise $b, c \ge 1$ ($N \ge 2$). By Lemma 2a(2),
   $$c_D(E_{BC}, S_u \cup S_v) \;\ge\; \sum_{x \in B,\, y \in C} \max\big(0,\, \operatorname{dist}_{C_N}(\mathrm{slot}(x), \mathrm{slot}(y)) - 1\big) \;=\; \sum_{x \in B,\, y \in C} \big(\operatorname{dist}_{C_N}(\mathrm{slot}(x), \mathrm{slot}(y)) - 1\big) + I_{\mathrm{mix}}.$$
   Because the semicircle/interval within-color distance upper bounds $U_N(b)$ and $U_N(c)$ hold for **arbitrary** multislot placements of $b$ blue and $c$ red marks on $C_N$ (for odd $N = 2s+1$, every mark still sits in exactly $s$ length-$s$ intervals, preserving $\sum x_j = sb$ and hence $\sum (x_j - b/2)^2 \ge b/2$ for even $b$), and $\Sigma(\mathbf{1}) - U_N(b) - U_N(c) - bc = c z(b) + b z(c)$ across all parities, Lemma 2b yields
   $$c_D(E_{BC}, S_u \cup S_v) \;\ge\; \Sigma(\mathbf{M}) - U_N(b) - U_N(c) - bc + I_{\mathrm{mix}} \;=\; c z(b) + b z(c) - Q(\phi) + I_{\mathrm{mix}}.$$

Summing (1), (2), and (3) gives
$$C(D) - C(D') \;\ge\; k + (a - 2)(z(N) - k) + E + c z(b) + b z(c) - Q(\phi) + I_{\mathrm{mix}}$$
$$=\; \big((a - 2)z(N) + c z(b) + b z(c)\big) - k(a - 3) - Q(\phi) + I_{\mathrm{mix}} + E.$$
Substituting $(a-2)z(N) + c z(b) + b z(c) = H(a,b,c) - H(a-2,b,c)$ and applying Corollary 2d finishes the proof. $\square$

---

## §3. Theorem 3: Structural Consequences for $K_{3,b,c}$, $K_{4,b,c}$, and All-Even Rays

*(Scope note: Neither Theorem 1 nor Lemma 2a—the sole results from this document consumed by `#45`, `#47`, `#61`, and `#79`—depends on §3.)*

### Theorem 3 (Exact Structural Obstructions from Combining Deletion, Known Base Cases, & Amplification)
1. **($K_{3, b, c}$ Vanishing-Linear-Penalty Rigidity):** *Let $(b, c)$ be any pair for which $\operatorname{cr}(K_{1, b, c}) = H(1, b, c)$ holds (for instance, $b \le 2$ elementary/Kleitman, $b = 3$ by Asano 1986, or $b = 4$ by Huang–Zhao 2008 / Ho 2009), and let $D$ be any good drawing of $K_{3, b, c}$ ($A = \{u_1, u_2, u_3\}$, $N = b + c \ge 2$) with $C(D) = H(3, b, c) - d$, $K_{3, N}$ excess $E := c_D(K_{3, N}) - z(N) \ge 0$, pairwise star-crossing counts $k_{ij} := c_D(S_{u_i}, S_{u_j})$, and remaining $K_{1,b,c}$ excess $\delta_w := C(D - \{u_i, u_j\}) - H(1, b, c) \ge 0$. Then for every pair $\{i, j\} \subset \{1, 2, 3\}$:*
   $$d \;+\; E \;+\; \delta_w \;+\; I_{\mathrm{mix}}(i, j) \;\le\; Q(\phi_{ij}) \;\le\; \left\lfloor \frac{2}{3}\, k_{ij}\sqrt{4 k_{ij} + 1} \right\rfloor.$$
   *In particular, in any counterexample ($d \ge 1$) to Harborth's Conjecture for such $K_{3, b, c}$:*
   - *$k_{\min} := \min_{i < j} k_{ij} \ge 1$ (no antipodal pair in $A$);*
   - *if $k_{\min} = 1$, then $d = 1$, $E = 0$, $\delta_w = 0$, and $I_{\mathrm{mix}} = 0$ (pure crossing, optimal $K_{3,N}$, optimal $K_{1,b,c}$);*
   - *if $k_{\min} = 2$, then $d + E + \delta_w + I_{\mathrm{mix}} \le 3$ (odd $N$) or $\le 4$ (even $N$);*
   - *independently of $\operatorname{cr}(K_{1, b, c}) = H(1, b, c)$, in every balanced ($b = c = N/2$) good drawing of $K_{3, b, c}$ whose $K_{3, N}$ restriction has excess $E = o(N^2)$, choosing the minimum-crossing pair $k_{\min} \le (z(N) + E)/3 = N^2/12 + o(N^2)$ directly yields a positive cubic lower bound on mixed $BC$ crossings via Lemma 2a–2b:*
     $$c_D(E_{BC}, S_{u_i} \cup S_{u_j}) \;\ge\; \left(\frac{1}{16} - \frac{1}{18\sqrt{3}}\right) N^3 - o(N^3) \;>\; 0.0304\, N^3.$$
2. **($K_{4, b, c}$ Antipodal Exclusion & Low-Crossing Bounds):** *Let $(b, c)$ be any pair for which $\operatorname{cr}(K_{2, b, c}) = H(2, b, c)$ holds (for instance, $b = 2$ by Kleitman 1970 via $K_{4, c} \subset K_{2, 2, c}$, $b = 3$ by Asano 1986, or $b = 4$ by Ho 2013), and let $D$ be any good drawing of $K_{4, b, c}$ with deficit $d := H(4,b,c) - C(D) \ge 1$. Then no two stars in $A$ can cross $0$ times ($k_{ij} \ge 1$ for all $6$ pairs in $A$); if some pair has $k_{ij} = 1$, then $d + E + \delta' + I_{\mathrm{mix}} \le 2$ (forcing $d = 1, E = \delta' = 0$ when $I_{\mathrm{mix}} = 1$); and if $k_{ij} = 2$, then $d + E + \delta' + I_{\mathrm{mix}} \le 5$ (odd $N$) or $\le 6$ (even $N$).*
3. **(All-Even Parity & Amplification Dichotomy):** *By single-vertex deletion ($L = 0$ for all-even triples), **no all-even triple $(2\alpha, 2\beta, 2\gamma)$ can be an inclusion-minimal counterexample** to Harborth's Conjecture: every counterexample to $K_{2\alpha, 2\beta, 2\gamma}$ must contain a strictly smaller counterexample with at least one odd part (and no antipodal pair in any part). Conversely, by Theorem 1, any single counterexample to $K_{2\alpha, 2\beta, 2\gamma}$ produces an infinite family of good drawings $D[t]$ of $K_{2\alpha t, 2\beta t, 2\gamma t}$ with exact deficit $t^4 d = \Theta(H(2\alpha t, 2\beta t, 2\gamma t))$.*

*Proof.*
**1.** Put $a = 3$ in Theorem 2: the term $-k(a - 3)$ vanishes identically. Since $C(D) = H(3, b, c) - d$ and $C(D') = H(1, b, c) + \delta_w$, rearranging gives $d + E + \delta_w + I_{\mathrm{mix}}(i, j) \le Q(\phi_{ij})$. For the cubic $BC$ bound at $b = c = N/2$: $c z(b) + b z(c) = N^3/16 - O(N^2)$, while $k_{12} + k_{13} + k_{23} = z(N) + E = N^2/4 + o(N^2)$ implies $k_{\min} \le N^2/12 + o(N^2)$, so $Q(\phi_{\min}) \le \frac{4}{3} k_{\min}^{3/2} + O(k_{\min}^{1/2}) \le \frac{4}{3}(12)^{-3/2} N^3 + o(N^3) = \frac{1}{18\sqrt{3}} N^3 + o(N^3)$. Subtracting yields $\left(\frac{1}{16} - \frac{1}{18\sqrt{3}}\right) N^3 - o(N^3)$.

**2.** Put $a = 4$ in Theorem 2 (so $-k(a-3) = -k$) and use $C(D') = H(2,b,c) + \delta'$ with $\delta' \ge 0$: $d + E + \delta' + I_{\mathrm{mix}} \le k + Q(\phi)$, giving $0$ at $k=0$, $2$ at $k=1$, and $5$ (odd $N$) or $6$ (even $N$) at $k=2$.

**3.** For all-even $(a,b,c)$ ($S = a+b+c \ge 6$), every crossing survives $S - 4$ single-vertex deletions, so $(S-4)C(D) = \sum_v C(D-v)$. If all single-vertex deletions satisfy Harborth's Conjecture, then $(S-4)C(D) \ge \sum_i n_i H(n - e_i) = (S-4)H(n) - L = (S-4)H(n)$, forcing $C(D) \ge H(n)$. The amplification statement follows immediately from Theorem 1 and the exact identity $H(ta,tb,tc) - t^4 H(a,b,c) = t^2\binom{t}{2}\sum_v z(d_v) + \binom{t}{2}^2 e$. $\square$

---

## §4. Summary of Independent Exact Verification (`verify_astra_global_reductions_deletion.py`)

Executed with `OMP_NUM_THREADS=1 python3 -B -O -W error verify_astra_global_reductions_deletion.py`: **96,831 passed, 0 failed** (pure stdlib `int`/`Fraction`, zero floats, zero `assert`):
- **§1 (Theorem 1 — Exact $\mathbb{Q}^2$ 2D Realizations):** `Planar K_{2,2,2}[2]` ($C=60=H$), `Planar K_{2,2,2}[3]` ($C=432=H$), `2-crossing K_{2,2,2}[2]` ($C=92, C-H=32=2^4\cdot 2$), `2-crossing K_{2,2,2}[3]` ($C=594, C-H=162=3^4\cdot 2$), `Weighted K_{2,2,2} -> K_{3,5,3}` ($C=64$), and `Mixed-parity K_{2,2,3}[2] -> K_{4,4,6}` ($C=136$) — all certified **generic GOOD drawings** (`self=0, vertex_hits=0, adj=0, multi=0, bad_touches=0, triple=0`).
- **§2–§4 (Astra Notes 1–4):** All 2,197 triples ($1..13$) for $H$, parity gaps $G$, deletion loss $L$; balanced odd duplication surplus; cut surplus & mixed nullity identities; exact $\mathbb{Q}^2$ 3-line stress test ($r=2,3,4$: $\Delta=0$, separated rotations, surpluses `32, 162, 512`); fixed-shore algebraic identities and explicit $\mathbb{Q}^2$ two-spoke routing $K_{4,4} \to K_{2,2,4}$; exhaustive colored-cycle checks ($k=0$: 8,166 words; $k=1$: 4,072 configs).
- **§5 (Theorem 2 — Universal $k$-Crossing Deletion):** Exact Step-1 $\ell^2$ Lemma $9 S(m)^2 \le m^2(8m+1)$ for $m = 0..2000$ + exhaustive DFS over all step-1 sequences for $m = 0..14$; exhaustive verification of $\Sigma(\mathbf{1}) - \Sigma(\mathbf{M}) = Q(\phi)$, $9 Q(\phi)^2 \le 4k^2(4k+1)$, and sharp small-$k$ bounds over 8,859 flux vectors ($k=0..5$); exhaustive colored multislot bound over 17,700 configurations ($k=0..3$); and 320 exact $\mathbb{Q}^2$ topological drawings of $K_{2,N}$ ($N=4..7$, up to $k=21$ crossings) verifying the full smoothing pipeline, BLUE–RED switch identity, face-flux telescoping, and actual $BC$ crossing lower bounds.
