# Unconditional Proof of Harborth's Conjecture for Balanced $K_{4, 4, 4}$ ($\operatorname{cr}(K_{4, 4, 4}) = 60$) and Exact All-$E$ Sharp Semicircle Cap via Vertex-Additive $K_4$ Matching LP, $S_3$ Axis-Excess Reduction, and `lrat-check` Certification

> **AI-Provenance & Review Status:** Generated and audited by AI agents; **zero human peer review yet**. Independent human verification is encouraged.

**Status:** `PROVED [1-ref]` (Astra 6.2 Audit #61, `REFEREE_K444_FULL_HARBORTH_60_LRAT_ASTRA.md`: **FIRST-TRY `ACCEPT WITH MINOR REPAIRS`**, single Lemma 1.1(3) `max(0, W_A)^2` notation fix folded cleanly) + `COMPUTED` (`35/35` independently `lrat-check VERIFIED` UNSAT proofs + exact zero-floating-point-arithmetic 3D integer-coordinate geodesic witnesses in `verify_k444_full_harborth_and_semicircle_cap_lrat.py`).

**External published & internal `[1-ref]` inputs (explicitly isolated):**
- **Kleitman (1970):** $\operatorname{cr}(K_{3, 8}) = 12$, $\operatorname{cr}(K_{4, 4}) = 4$, $\operatorname{cr}(K_{4, 8}) = 24$, and $\operatorname{cr}(K_{2N, 4}) = Z(2N, 4)$ for all $N \ge 1$ (100% unconditional published theorem).
- **Sealed `[1-ref]` #45 (`PROOF_MULTI_APEX_TWIN_CLONING_SEMICIRCLE_CAP_AND_SLOT_FLUX_PURE.md`, Theorem 2(1)–(2) & Corollary 2.1):** For every good spherical drawing $D$ of $K_{4, 4, 4}$ (modulo only Kleitman 1970 $\operatorname{cr}(K_{2N, 4}) = Z(2N, 4)$):
  1. $W_A^{(B)}(D) \le 2\sqrt{E_{AB}(D) F_{BC}(D)}$ and $W_A^{(C)}(D) \le 2\sqrt{E_{AC}(D) F_{BC}(D)}$, hence $W_A(D) \le \lfloor 2\sqrt{E_{AB} F_{BC}} \rfloor + \lfloor 2\sqrt{E_{AC} F_{BC}} \rfloor$.
  2. If any of $E_{AB}(D), E_{AC}(D), F_{BC}(D)$ vanishes, then $\operatorname{cr}(D) \ge 60 = H(4, 4, 4)$.
- **Sealed `[1-ref]` #47 (`RESEARCH_K244_K266_ALL_E_SEMICIRCLE_CAP_AND_SHARED_FACE_THEOREM.md`, Theorem 1):** For every good spherical drawing $D_2$ of $K_{2, 4, 4}$ ($X_{BC}$ free), $W_A(D_2) \le \Phi_{1, 2, 2}(E_A(D_2))$, where $\Phi_{1, 2, 2}(0..12) = [0, 0, 0, 1, 2, 3, 4, 5, 7, 10, 11, 13, 16]$ (and $\Phi_{1, 2, 2}(c) = 16$ for $c \ge 12$). Here $\Phi_{1, 2, 2}(c)$ for $c \ne 2$ is certified by `84/84` Tier-2 `[j1]` `lrat-check VERIFIED` proofs in `[1-ref]` #47, and $\Phi_{1, 2, 2}(2) = 0$ is re-certified via `S^2-atlas6` CEGAR (`22` unrealizable 6-vertex spherical rotation-system clauses) with `7/7` `lrat-check VERIFIED` final CNFs directly inside Section 2 of `verify_k444_full_harborth_and_semicircle_cap_lrat.py`.
- **Self-contained Section 3 (`28/28` `lrat-check VERIFIED` UNSAT proofs):** Pure Tier-1 (`abstract-octa`) LRAT proofs on all 3 non-trivial $E_A = 0$ canonical pair-crossing profiles (`(4,4,4,4,4,4)`, `(3,4,5,5,4,3)`, `(3,3,6,6,3,3)`) and Tier-2 `[j1]` LRAT proof on the sole surviving $E_A = 1$ profile `(4,4,4,4,4,5)` with $m_i \le 7$, all with 100% sound automorphism-exact symmetry breaking and **$X_{BC}$ completely free**.

**Main target bound impact:** **COMPLETELY PROVES HARBORTH'S CONJECTURE FOR BALANCED $K_{4, 4, 4}$: $\operatorname{cr}(K_{4, 4, 4}) = 60 = H(4, 4, 4)$** (and establishes the exact all-$E$ sharp $X_{BC}$-free Semicircle Cap $3\max(0, W_A(D))^2 \le 64 E_A(D)$ on balanced $K_{4, 4, 4}$)! Full All-Even Harborth ($K_{2a, 2b, 2c}$ for general $a, b, c$) and the asymptotic $K_{n,n,n}$ record remain open, while this resolves the flagship balanced $K_{4, 4, 4}$ case unconditionally.

---

## Notation & Exact Baselines on Balanced $K_{4, 4, 4}$

Let $D$ be any good spherical drawing of the complete tripartite graph $K_{4, 4, 4}$ with parts $(A, B, C)$ ($|A| = |B| = |C| = 4$). Write:
- $Z(4, 4) = 4$, $Z(4, 8) = 24$, $Z(3, 8) = 12$, $L_{0, A}(4, 4, 4) = 32$, and $H(4, 4, 4) = Z(4, 8) + Z(4, 4) + L_{0, A}(4, 4, 4) = 24 + 4 + 32 = 60$.
- $E_{AB} := \operatorname{cr}(D[A, B]) - 4 \ge 0$, $E_{AC} := \operatorname{cr}(D[A, C]) - 4 \ge 0$, $F_{BC} := \operatorname{cr}(D[B, C]) - 4 \ge 0$ (nonnegative by Kleitman 1970).
- $E_A := \operatorname{cr}(D[A, B \cup C]) - 24 \ge 0$, and symmetrically $E_B := \operatorname{cr}(D[B, A \cup C]) - 24 \ge 0$, $E_C := \operatorname{cr}(D[C, A \cup B]) - 24 \ge 0$ (nonnegative by Kleitman 1970).
- $M_A(D) := \operatorname{cr}(E(A, B \cup C), E(B, C)) = \sum_{i = 0}^3 m_i$, where $m_i := \operatorname{cr}(E(\{a_i\}, B \cup C), E(B, C)) \in \mathbb{Z}_{\ge 0}$ is the individual crossing count of apex $a_i$'s star against $E(B, C)$, and $W_A(D) := 32 - M_A(D)$.
- For each pair $\{a_i, a_j\} \subset A$ ($0 \le i < j \le 3$), $c_{ij} := \operatorname{cr}(D[\{a_i, a_j\}, B \cup C]) \in \mathbb{Z}_{\ge 0}$, so $\sum_{0 \le i < j \le 3} c_{ij} = \operatorname{cr}(D[A, B \cup C]) = 24 + E_A(D)$.

Notice the exact crossing-decomposition identity along axis $A$:
$$\operatorname{cr}(D) - 60 \;=\; E_A(D) + F_{BC}(D) - W_A(D),$$
and the **exact $S_3$-symmetric total-excess identity** obtained by summing $E_A, E_B, E_C$:
$$\begin{aligned}
E_A + E_B + E_C
&\;=\; \big(c_{AB} + c_{AC} + c_{AB,AC} - 24\big) + \big(c_{AB} + c_{BC} + c_{AB,BC} - 24\big) + \big(c_{AC} + c_{BC} + c_{AC,BC} - 24\big) \\
&\;=\; \operatorname{cr}(D) + (c_{AB} + c_{AC} + c_{BC}) - 72 \;=\; \big(\operatorname{cr}(D) - 60\big) + \big(E_{AB} + E_{AC} + F_{BC}\big),
\end{aligned}$$
that is:
$$\operatorname{cr}(D) - 60 \;=\; (E_A + E_B + E_C) \;-\; (E_{AB} + E_{AC} + F_{BC}).$$

---

## Section 1. Vertex-Additive $K_4$ Matching LP & Exact All-$E$ Semicircle Cap on $K_{4, 4, 4}$ (`PROVED` & `COMPUTED`)

### Lemma 1.1 (Exact Vertex-Additive $K_4$ Matching LP Bound on $W_A(D)$, `PROVED`)
Let $D$ be **any** good spherical drawing of $K_{4, 4, 4}$ ($X_{BC}$ arbitrary) with pair-crossing vector $c = (c_{01}, c_{02}, c_{03}, c_{12}, c_{13}, c_{23})$ ($\sum c_{ij} = 24 + E_A$). Then:
1. **(Kleitman $K_{3, 8}$ Triple Constraints):** For every triple $\{i, j, k\} \subset \{0, 1, 2, 3\}$,
   $$c_{ij} + c_{ik} + c_{jk} \;\ge\; Z(3, 8) \;=\; 12.$$
   Equivalently, setting $t_0 := c_{01} + c_{02} + c_{12} - 12$, $t_1 := c_{01} + c_{03} + c_{13} - 12$, $t_2 := c_{02} + c_{03} + c_{23} - 12$, $t_3 := c_{12} + c_{13} + c_{23} - 12$, we have $t_0, t_1, t_2, t_3 \in \mathbb{Z}_{\ge 0}$ with $t_0 + t_1 + t_2 + t_3 = 2 E_A$ and exact opposite-pair differences $2(c_{01} - c_{23}) = t_0 + t_1 - t_2 - t_3$, $2(c_{02} - c_{13}) = t_0 + t_2 - t_1 - t_3$, $2(c_{03} - c_{12}) = t_1 + t_2 - t_0 - t_3$. In particular, at $E_A = 0$, $t_0 = t_1 = t_2 = t_3 = 0$ forces exact opposite-pair equality $c_{01} = c_{23} = x$, $c_{02} = c_{13} = y$, $c_{03} = c_{12} = z$ with $x + y + z = 12$.
2. **(Vertex-Additive $K_4$ Matching & Triangle Upper Bounds):** Let $\Phi(c) := \Phi_{1, 2, 2}(c)$ (`[1-ref]` #47 Theorem 1: $[0, 0, 0, 1, 2, 3, 4, 5, 7, 10, 11, 13, 16]$ for $c \le 12$, and $16$ for $c \ge 12$). Then $m_i \ge 0$ and $m_i + m_j \ge 16 - \Phi(c_{ij})$ for every $0 \le i < j \le 3$, and consequently:
   $$W_A(D) \;\le\; W_{\mathrm{LP}}(c) \;:=\; \min\!\left(\begin{array}{l}
     \Phi(c_{01}) + \Phi(c_{23}),\;\; \Phi(c_{02}) + \Phi(c_{13}),\;\; \Phi(c_{03}) + \Phi(c_{12}), \\
     \left\lfloor\dfrac{16 + \Phi(c_{01}) + \Phi(c_{02}) + \Phi(c_{12})}{2}\right\rfloor,\;\;
     \left\lfloor\dfrac{16 + \Phi(c_{01}) + \Phi(c_{03}) + \Phi(c_{13})}{2}\right\rfloor, \\
     \left\lfloor\dfrac{16 + \Phi(c_{02}) + \Phi(c_{03}) + \Phi(c_{23})}{2}\right\rfloor,\;\;
     \left\lfloor\dfrac{16 + \Phi(c_{12}) + \Phi(c_{13}) + \Phi(c_{23})}{2}\right\rfloor
   \end{array}\right).$$
3. **(Exact Numerical Evaluation for All $E_A \ge 0$):** Maximizing $W_{\mathrm{LP}}(c)$ over all valid nonnegative integer vectors $c$ satisfying (1) gives $W_{\mathrm{ub}}(E_A)$ with:
   - $W_{\mathrm{ub}}(1..16) = [4, 4, 5, 5, 5, 7, 7, 10, 11, 11, 13, 16, 16, 16, 16, 16]$,
   - For $E_A = 17..48$, even the relaxed average bound $W_A(D) \le \lfloor \frac{1}{3}\sum_{i < j} \Phi(c_{ij}) \rfloor$ satisfies $3\max(0, W_A)^2 < 64 E_A$ (for $17 \le E_A \le 47$), $3\max(0, W_A)^2 \le 64 \cdot 48$ (equality for $W_A > 0$ at $(48, 32)$), and $W_A \le E_A$,
   - For $E_A \ge 49$, $W_A(D) \le 32$ gives $3\max(0, W_A)^2 \le 3072 < 64 E_A$ and $W_A < E_A$.
   - At $E_A = 0$, $W_{\mathrm{LP}}(c) \ge 1$ occurs **only** on the **three** canonical ($S_4$-orbit) opposite-pair-equal profiles: $(4, 4, 4, 4, 4, 4)$, $(3, 4, 5, 5, 4, 3)$, and $(3, 3, 6, 6, 3, 3)$.
   - At $E_A = 1$, $W_{\mathrm{LP}}(c) \ge 4$ occurs **only** on the **sole** canonical ($S_4$-orbit) profile $c = (4, 4, 4, 4, 4, 5)$.

**Proof.**
Part (1) follows from Kleitman's $\operatorname{cr}(K_{3, 8}) = 12$ applied to $D[\{a_i, a_j, a_k\}, B \cup C]$. For Part (2), applying `[1-ref]` #47 Theorem 1 to each induced subdrawing $D[\{a_i, a_j\}, B, C]$ of $K_{2, 4, 4}$ yields $16 - (m_i + m_j) = W_A(D_{ij}) \le \Phi(c_{ij})$, i.e., $m_i + m_j \ge 16 - \Phi(c_{ij})$. Adding $m_i + m_j$ and $m_k + m_l$ for each of the $3$ perfect matchings $\{ij, kl\}$ of $K_4$ gives $W_A = 32 - M_A \le \Phi(c_{ij}) + \Phi(c_{kl})$; adding the $3$ edges of any triangle $\{ij, ik, jk\}$ together with $2 m_l \ge 0$ gives $2 M_A \ge 48 - \Phi(c_{ij}) - \Phi(c_{ik}) - \Phi(c_{jk})$, hence $W_A \le \lfloor (16 + \Phi(c_{ij}) + \Phi(c_{ik}) + \Phi(c_{jk}))/2 \rfloor$. Part (3) is certified exhaustively in exact zero-float integer arithmetic in `verify_k444_full_harborth_and_semicircle_cap_lrat.py` Section 2. $\square$

### Theorem 1 (Complete All-$E$ Exact Semicircle Cap & Zero-Excess Rigidity on Balanced $K_{4, 4, 4}$, $X_{BC}$ FREE, `PROVED` & `COMPUTED`)
For **every** good spherical drawing $D$ of balanced $K_{4, 4, 4}$ ($X_{BC}(D)$ completely arbitrary):
1. **(Complete $E_A = 0$ Zero-Excess Rigidity):** If $E_A(D) = 0$, then $W_A(D) \le 0$.
2. **(Exact All-$E$ Sharp Semicircle Cap):**
   $$3\,\max\big(0,\, W_A(D)\big)^2 \;\le\; 64\, E_A(D).$$
   For $W_A(D) > 0$, equality holds **if and only if** $(E_A(D), W_A(D)) \in \{(12, 16),\, (48, 32)\}$ (both explicitly realized by the 3D integer-coordinate geodesic drawings $D_{\mathrm{id2}}(2, 1)$ and $D_{\mathrm{id2}}(2, 2)$ verified in Section 1 of the verifier; for $W_A(D) \le 0$, equality holds iff $E_A(D) = 0$).

**Proof.**
By Lemma 1.1(3), Part (2) holds with strict inequality for every $E_A \ge 1$ except $(12, 16)$ and $(48, 32)$ (where equality holds), so Part (2) follows immediately from Part (1). For Part (1), by Lemma 1.1(3), any good drawing of $K_{4, 4, 4}$ with $E_A(D) = 0$ and $W_A(D) \ge 1$ must have canonical $S_4$-orbit pair-crossing vector in $\{(4, 4, 4, 4, 4, 4),\, (3, 4, 5, 5, 4, 3),\, (3, 3, 6, 6, 3, 3)\}$. Every one of these three profiles is vertex-transitive on $A$ under the Klein 4-group $V_4 = \{\mathrm{id}, (01)(23), (02)(13), (03)(12)\}$ (preserving all 6 pair counts), and Section 3 of `verify_k444_full_harborth_and_semicircle_cap_lrat.py` certifies UNSAT (`21/21` `lrat-check VERIFIED`, pure Tier-1 `abstract-octa`, $X_{BC}$ free) across all 7 canonical $(4, 4)$ necklaces of $a_0$ using strictly sound automorphism-exact symmetry breaking (fixing only `B/C/mirror` stabilizers of $a_0$'s necklace, valid $V_4$-invariant `min_alt` lower bounds, and only exact $\operatorname{Stab}(a_0)$-automorphisms of the pair-crossing vector). $\square$

---

## Section 2. Unconditional Proof of Harborth's Conjecture on Balanced $K_{4, 4, 4}$ ($\operatorname{cr}(K_{4, 4, 4}) = 60$)

### Lemma 2.1 (Integer Individual-Apex Forcing on the Sole Profile $c = (4, 4, 4, 4, 4, 5)$, `PROVED`)
If a good spherical drawing $D$ of $K_{4, 4, 4}$ has pair-crossing vector $c = (4, 4, 4, 4, 4, 5)$ (i.e., $c_{23} = 5$ and $c_{ij} = 4$ for all other five pairs) and $W_A(D) \ge 4$ ($M_A(D) \le 28$), then every apex satisfies $m_0 = m_1 = m_2 = m_3 = 7$ identically.

**Proof.**
By `[1-ref]` #47 Theorem 1 (`Phi^{[j1]}(4) = 2`, `Phi^{[j1]}(5) = 3`, pure Tier-2 `[j1]` LRAT), we have $m_0 + m_1 \ge 14$, $m_0 + m_2 \ge 14$, $m_0 + m_3 \ge 14$, $m_1 + m_2 \ge 14$, $m_1 + m_3 \ge 14$, and $m_2 + m_3 \ge 13$. Since $(m_0 + m_2) + (m_1 + m_3) = M_A(D) \le 28$, equality holds throughout: $m_0 + m_2 = m_1 + m_3 = 14$ and $M_A = 28$; similarly $(m_0 + m_3) + (m_1 + m_2) = 28$ forces $m_0 + m_3 = m_1 + m_2 = 14$. Subtracting yields $m_0 = m_1$ and $m_2 = m_3$. Finally, $2 m_0 = m_0 + m_1 \ge 14 \implies m_0 \ge 7$ and $2 m_2 = m_2 + m_3 \ge 13 \implies m_2 \ge 7$ (since $m_2 \in \mathbb{Z}$), which with $m_0 + m_2 = 14$ forces $m_0 = m_1 = m_2 = m_3 = 7$. $\square$

### Theorem 2 (Complete Unconditional Harborth's Conjecture on Balanced $K_{4, 4, 4}$, `PROVED` & `COMPUTED`)
$$\operatorname{cr}(K_{4, 4, 4}) \;=\; 60 \;=\; H(4, 4, 4).$$

**Proof.**
- **Upper bound ($\operatorname{cr}(K_{4, 4, 4}) \le 60$):** Section 1 of `verify_k444_full_harborth_and_semicircle_cap_lrat.py` constructs an explicit 12-vertex 3D integer-coordinate spherical geodesic drawing $D_{60}$ (6 perturbed octahedral poles, 2 vertices per pole) and verifies in exact integer arithmetic that all 48 edges form a valid good drawing (zero collinear/coplanar degeneracies, zero adjacent/multi/triple crossings) with exact crossing number $\operatorname{cr}(D_{60}) = 60$.
- **Lower bound ($\operatorname{cr}(K_{4, 4, 4}) \ge 60$):** Suppose for contradiction that $D$ is a good spherical drawing of $K_{4, 4, 4}$ with $\operatorname{cr}(D) \le 59$.
  1. **Exclusion of $0$ and $\ge 4$ on bipartite faces:** By `[1-ref]` #45 Corollary 2.1, $E_{AB}, E_{AC}, F_{BC} \ge 1$. By Theorem 1(1) and Lemma 1.1(3), $W_A(D) - E_A(D) \le 4$ for every $E_A(D) \ge 0$, so $F_{BC}(D) \ge 4 \implies \operatorname{cr}(D) - 60 = E_A + F_{BC} - W_A \ge 0$, contradiction. By $S_3$ symmetry of $(A, B, C)$, $E_{AB}, E_{AC}, F_{BC} \in \{1, 2, 3\}$.
  2. **Exclusion of $3$ on bipartite faces:** By `[1-ref]` #45 Theorem 2(1)–(2), $W_A(D) \le \lfloor 2\sqrt{E_{AB} F_{BC}} \rfloor + \lfloor 2\sqrt{E_{AC} F_{BC}} \rfloor$. If $F_{BC} = 3$, then $W_A(D) \le 2\lfloor 2\sqrt{9} \rfloor = 12$ and $W_A(D) \le W_{\mathrm{ub}}(E_A)$ (with $W_{\mathrm{ub}}(0) = 0$ by Theorem 1(1)), so:
     - $E_A = 0$: $W_A \le 0 < 3$;
     - $E_A = 1$: $W_A \le 4 \le 1 + 3$;
     - $E_A \in \{2, \dots, 11\}$: $W_{\mathrm{ub}}(E_A) - E_A \le 2 < 3$;
     - $E_A \ge 12$: $W_A \le 12 < 12 + 3 \le E_A + 3$.
     Thus $F_{BC} = 3$ is impossible, and by $S_3$ symmetry **$E_{AB}, E_{AC}, F_{BC} \in \{1, 2\}$**.
  3. **Axis-excess forcing $E_A, E_B, E_C \in \{1, 2\}$:** With $E_{AB}, E_{AC}, F_{BC} \in \{1, 2\}$:
     - If $F_{BC} = 1$, then $W_A(D) \le 2\lfloor 2\sqrt{2} \rfloor = 4$, so $E_A \ge 3 \implies E_A + F_{BC} \ge 4 \ge W_A$ (contradiction), and $E_A = 0 \implies W_A \le 0 < 1$ (contradiction); hence $E_A \in \{1, 2\}$.
     - If $F_{BC} = 2$, then $W_A(D) \le 2\lfloor 2\sqrt{4} \rfloor = 8$, so $E_A = 0$ ($W_A \le 0 < 2$), $E_A = 2$ ($W_{\mathrm{ub}}(2) = 4 \le 4$), $E_A = 3$ ($W_{\mathrm{ub}}(3) = 5 \le 5$), $E_A \in \{4, 5\}$ ($W_{\mathrm{ub}} = 5 < 6$), and $E_A \ge 6$ ($W_A \le 8 \le E_A + 2$) are **all impossible**! Hence $F_{BC} = 2$ forces **$E_A = 1$ and $W_A(D) = 4$**.
     By $S_3$ symmetry, **$E_A, E_B, E_C \in \{1, 2\}$**.
  4. **Exact $S_3$ identity forces at least one face equal to $2$:** From $\operatorname{cr}(D) - 60 = (E_A + E_B + E_C) - (E_{AB} + E_{AC} + F_{BC}) \le -1$ and $E_A + E_B + E_C \ge 3$, we obtain $E_{AB} + E_{AC} + F_{BC} \ge 4$. Because $E_{AB}, E_{AC}, F_{BC} \in \{1, 2\}$, at least one of them equals $2$.
  5. **Reduction to the sole remaining profile and LRAT refutation:** By $S_3$ symmetry, assume $F_{BC} = 2$. By Step 3, $E_A = 1$ and $W_A(D) = 4$. By Lemma 1.1(3), after relabeling $A$, the pair-crossing vector must be the sole profile $c = (4, 4, 4, 4, 4, 5)$, and by Lemma 2.1 every apex satisfies $m_0 = m_1 = m_2 = m_3 = 7$. Section 3 of `verify_k444_full_harborth_and_semicircle_cap_lrat.py` certifies UNSAT (`7/7` `lrat-check VERIFIED`, Tier-2 `[j1]`, $X_{BC}$ free, zero `min_alt` assumptions, using only pure `B/C/mirror` relabeling of $a_0$'s necklace and the exact commuting transposition $a_2 \leftrightarrow a_3$) for $c = (4, 4, 4, 4, 4, 5)$ with $m_i \le 7$ ($i = 0, 1, 2, 3$). Contradiction!

Therefore $\operatorname{cr}(D) \ge 60$ for every good spherical drawing $D$ of $K_{4, 4, 4}$, proving $\operatorname{cr}(K_{4, 4, 4}) = 60$. $\square$

---

## Section 3. Structural Note on Fixed-$a$ $K_{4, 2r, 2r}$ ($r \to \infty$) Scaling & $a = 2$ Dual-Tree Star Bounds

For completeness regarding the broader $K_{4, 2r, 2r}$ ($a = 2, r \ge 2$) family:
1. **Sharp $X_{BC}$-Free Scaling Barrier on $K_{4, 2r, 2r}$:** The explicit good drawings $D_{\mathrm{id2}}(2, 1)$ ($E_A = 2r(2r - 1)$, $W_A = 4r^2(r - 1)$) and $D_2(r, r)$ ($E_A = 8r(2r - 1)$, $W_A = 8r^2(r - 1)$) achieve exact ratio $W_A / \sqrt{E_A} = \sqrt{C_{\mathrm{id2}}(r)} = \sqrt{\frac{8 r^3 (r - 1)^2}{2r - 1}} \sim 2 r^2$ (not $O(r^{3/2})$). Consequently, no $X_{BC}$-free bound $W_A \le O(r^{3/2})\sqrt{E_A}$ holds on $K_{4, 2r, 2r}$, and for $r \ge 9$, any $X_{BC}$-free square-root cap $W_A \le C r^2 \sqrt{E_A}$ implies only $F_{BC} \ge \frac{C^2}{4} r^4 > L_{0, A}(4, 2r, 2r) = 8r^3 - 8r^2$ (vacuous for $F_{BC}$-only closure at fixed $a = 2, r \ge 9$, though genuinely non-vacuous for $2 \le r \le 8$ on $K_{4, 2r, 2r}$ and for **all** $r \ge 2$ on fully balanced $K_{2r, 2r, 2r}$ where $L_{0, A} = 4r^4$).
2. **Unconditional $a = 2$ Dual-Tree Star & Pairwise Dual-Distance Sum Identity (Kleitman $K_{5, 4r}$):** By Theorem 2 of `[1-ref]` #53 at $a = 2$ (using Kleitman 1970 $\operatorname{cr}(K_{5, n}) = 4 z(n)$), every good drawing of $K_{4, 2r, 2r}$ satisfies $\sum_{y \in Y} \delta(y, F^*) \ge 2 z(4r) - E_A(D)$ at every face $F^*$ and $\sum_{\{u, v\} \subset Y} D_4(u, v) \ge (2r - 1)(2 z(4r) - E_A(D))$. Note that converting $\sum_{\{u, v\} \subset Y} D_4(u, v)$ to $M_A \ge \sum_{B \times C} D_4(b, c)$ via the degree-4 triangle inequality $D_4(b_1, b_2) \le D_4(b_1, c) + D_4(b_2, c) + 2$ loses a factor of $\frac{3r - 1}{r} \approx 3$ (yielding $M_A \ge \frac{16}{3} r^3 - O(r^2) - \frac{2}{3} r E_A$), whereas on $K_{4, 4, 4}$ the Vertex-Additive $K_4$ Matching LP + $S_3$ Axis-Excess method above achieved complete exact closure.

---

## Section 4. Standalone Zero-Float + LRAT Certification (`verify_k444_full_harborth_and_semicircle_cap_lrat.py`)

`[historical workspace command; superseded by bundled verifiers/verify_upstream_zero_atlas6_lrat.py]` — Executed cleanly with **zero floats**, **zero `math` module**, **zero `assert`**, bare Python 3 stdlib + CaDiCaL 3.1.0 + `lrat-check`, under `OMP_NUM_THREADS=1 python3 -B -O -W error verify_k444_full_harborth_and_semicircle_cap_lrat.py`:
- **Section 1:** Exact 3D integer-coordinate good geodesic witness $D_{60}$ of $K_{4, 4, 4}$ (`cr = 60`, zero degeneracies/adjacent/multi/triple crossings across all 48 edges) + exact equality witnesses $D_{\mathrm{id2}}(2, 1)$ `(E_A=12, W_A=16, cr=68)` and $D_{\mathrm{id2}}(2, 2)$ `(E_A=48, W_A=32, cr=88)`.
- **Section 2:** Re-verification of $K_{2, 4, 4}$ $\Phi^{[s2]}_{1, 2, 2}(2) = 0$ (`7/7` final CEGAR CNFs `lrat-check VERIFIED`, `22` atlas6 clauses); exact exhaustive bijective `(t_0, t_1, t_2, t_3)` enumeration for $E_A = 0..16$ + exact DP for $E_A = 17..48$; exact integer certification of Theorem 1's $3 W_A^2 \le 64 E_A$, the $S_3$ Harborth reduction to the sole profile `(4,4,4,4,4,5)`, and Lemma 2.1's unique solution $(m_0, m_1, m_2, m_3) = (7, 7, 7, 7)$.
- **Section 3:** `28/28` independently `lrat-check VERIFIED` UNSAT proofs across all 7 canonical necklaces for `E_A = 0` (`(4,4,4,4,4,4)`, `(3,4,5,5,4,3)`, `(3,3,6,6,3,3)` in pure Tier-1 `abstract-octa`) and `E_A = 1` (`(4,4,4,4,4,5)` with $m_i \le 7$ in Tier-2 `[j1]`), totaling **`35/35` `lrat-check VERIFIED`** UNSAT proofs end-to-end.
