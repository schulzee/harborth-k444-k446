# Literature Novelty Check: Unconditional Classical $\operatorname{cr}(K_{3,3,n})$, $\operatorname{cr}(K_{4,4,4}) = 60$, $\operatorname{cr}(K_{4,4,5}) = 92$, $\operatorname{cr}(K_{4,4,6}) = 124$, and Balanced Asymptotics

> **AI-Provenance & Review Status:** Generated and audited by AI agents; **zero human peer review yet**. Independent human verification is encouraged.

- **Date:** 2026-12-07 (supplementing `NOVELTY_SEARCH_ASTRA.md`, dated 2026-12-01)
- **Scope:** Literature comparison only (not a proof review). "No prior proof located" reflects the sources checked below and is not an exhaustive guarantee against unindexed or paywalled articles.

## 1. Exact Classical Crossing Numbers: $K_{3,3,n}$, $K_{4,4,4}$, $K_{4,4,5}$, $K_{4,4,6}$

1. **$K_{3,3,n}$ (all $n \ge 1$):**
   - **Known prior work (from `NOVELTY_SEARCH_ASTRA.md` + 2026-12-07 check):**
     - Asano (1986) / Ho / Huang–Zhao settled smaller tripartite families ($K_{1,3,n}$, $K_{2,3,n}$, $K_{1,4,n}$, $K_{2,4,n}$, $K_{1,5,n}$).
     - Pak-Tung Ho (2004, *IJPAM*, Zbl 1060.05026) reduced $K_{3,3,n}$ conditionally to Zarankiewicz for $K_{7,n}$ plus finite tripartite base cases $n \le 20$.
     - The 2025 paper (*Bull. Malays. Math. Sci. Soc.* 48, Art. 84; DS21, 9th ed., 2026-07-17, p. 48) proved exact ordinary $\operatorname{cr}(K_{3,3,3}) = 15$ and the general ordinary lower bound $\operatorname{cr}(K_{3,3,n}) \ge Z(6,n) + 2n + 1$.
     - Neither DS21 (9th ed., 2026-07-17) nor Clancy–Haythorpe–Newcombe (*Survey of Graphs with Known or Bounded Crossing Numbers*, arXiv:1901.05155 v5) records an unconditional exact formula for $\operatorname{cr}(K_{3,3,n})$ for all $n \ge 1$ (nor exact finite values for $n = 4, 5, 6, 7$).
   - **Our status:** `release_k33n/` (`v1.1.1`) claims unconditional classical $\operatorname{cr}(K_{3,3,n}) = H(3, 3, n)$ for all $n \ge 1$ using Kleitman (1970) + Tutte (1970) only (AI-generated and AI-refereed; **zero human expert review yet**).
2. **$K_{4,4,4} = 60$, $K_{4,4,5} = 92$, $K_{4,4,6} = 124$ (Unconditional Classical `cr`, Zero `[SS]` 2026, Zero `atlas6`, Zero Zarankiewicz):**
   - **Known prior work:** Harborth (1971) / Gethner et al. (2017) give the construction upper bounds $H(4,4,4) = 60$, $H(4,4,5) = 92$, $H(4,4,6) = 124$. Neither DS21 (2026-07-17) nor Clancy–Haythorpe–Newcombe (arXiv:1901.05155 v5) lists exact unconditional classical crossing numbers for $K_{4,4,4}$, $K_{4,4,5}$, or $K_{4,4,6}$ (exact tripartite classification tables stop at smaller parts such as $K_{1,m,n}$, $K_{2,4,n}$, and $K_{3,3,3} = 15$).
   - **Why our results are distinct from our own earlier `iocr` claims:** Our earlier finite `iocr` values for $K_{4,4,4..10}$ were **conditional on `[SS]` (`arXiv:2611.21516`) Theorem 2**. Our `#61`, `#107`, and `#111` results establish unconditional classical $\operatorname{cr}(K_{4,4,4}) = 60$, $\operatorname{cr}(K_{4,4,5}) = 92$, and $\operatorname{cr}(K_{4,4,6}) = 124$ without `[SS]`, `atlas6`, or Zarankiewicz's Conjecture (AI-generated and AI-refereed; **zero human expert review yet**).
   - **Recommended wording for any public release:** "We establish unconditional classical lower bounds matching Harborth's construction for $K_{4,4,4}$, $K_{4,4,5}$, and $K_{4,4,6}$ using only Kleitman (1970) and `lrat-check`-verified rotation-system SAT proofs; we found no prior unconditional proofs for these three values in DS21 (2026-07-17) or Clancy–Haythorpe–Newcombe (arXiv:1901.05155 v5)."

## 2. Balanced Asymptotic $K_{n,n,n}$ (`v3` Flag-Algebra Bounds)

- **Gethner–Hogben–Lidický–Pfender–Ruiz–Young (JGT 2017, arXiv:1410.0720):** Proved $\liminf \operatorname{cr}(K_{n,n,n})/A(n,n,n) \ge 2/3 \approx 0.666$ for **general topological drawings**, and separately $\ge 0.973$ for **rectilinear (straight-line) drawings** only. (In `NOVELTY_SEARCH_ASTRA.md`, combining Gethner et al. with $\operatorname{cr}(K_{3,3,3}) = 15$ already implies $56/81 \approx 0.691358$ for general drawings.)
- **Balogh et al. (`arXiv:2610.25204`, 2026-10-18):** Proved $\lim \operatorname{cr}(K_{n,n})/Z(n,n) > 0.96936$ for **bipartite** graphs (not tripartite).
- **Important presentation rule (per 2026-12-07 3-model review):** Always distinguish general topological drawings (`0.666` published baseline) from rectilinear drawings (`0.973`), state our `v3` bounds as ratio lower bounds on $\liminf \operatorname{cr}(K_{n,n,n})/A(n,n,n)$ (`> 0.956282` pure, `> 0.958889` via Balogh et al., `> 0.966121` conditional on global $K_{n,2n}$ Zarankiewicz) rather than "% of Harborth's Conjecture", and note explicitly that all proofs await human expert review.
