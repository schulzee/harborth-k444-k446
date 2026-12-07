#!/usr/bin/env python3
"""
AI-Provenance & Review Status: Generated and audited by AI agents; zero human peer review yet. Independent human verification is encouraged.

Standalone Zero-Floating-Point-Math, Zero-Division, Zero-Assert, lrat-check VERIFIED Verifier for:

  UNCONDITIONAL EXACT CLASSICAL cr(K_{4,4,5}) = 92 = H(4,4,5)
  (ZERO [SS] 2026, ZERO atlas6, ZERO Zarankiewicz Conjecture!)

Combined with the companion F = 6 (X_{AB} = 10) lrat-check verifier (verify_k445_f6_lrat.py,
1,823/1,823 LRAT proofs across all 1,816 orbits of w_1 in {4, 6, 8, 10}) and the sealed
[1-ref] #107 base K_{3,4,4} certificates (verify_k446_exact_classical_124_unconditional_lrat.py,
4,774/4,774 LRAT proofs across all 945 orbits of w_1 = 4..9), this script establishes
unconditional exact classical cr(K_{4,4,5}) = 92 across EVERY layer F >= 0:

  Sec 1: Exact 3D integer spherical geodesic witness of K_{4,4,5} with cr == 92 (all 286
         vertex triples non-coplanar, all 56 arcs shorter than pi, all 92 crossing rays
         pairwise distinct), PLUS positive SAT calibration of the K_{2,4,4}, K_{3,4,4},
         K_{4,4,4}, and K_{4,4,5} pure s2-j1 encoders on true subdrawings of this witness.
  Sec 2: Self-contained exhaustive F_2-parity classification of K_{4,4} across all 875
         rotation orbits under G = ((S_4 x S_4) |x C_2) x C_2 (|G| = 2,304; exact orbit
         sum == 6^8 = 1,679,616), proving w_1 <= 3 empty and deduplicating w_1 = 4..9
         to [5, 5, 29, 83, 241, 582] unique orbits (945 total; w_2 == 0 identically by
         the C_4 Single-Crossing Lemma).
  Sec 3: Pure s2-j1 (ZERO atlas6) lrat-check-verified DELTA certificates on w_1 = 5, 6, 7, 8, 9
         (on top of [1-ref] #107 base K_{3,4,4} bounds):
           - Dynamic self-certified K_{1,4,4} w_max classification + branch classification;
           - w_1 = 5 (F = 1, 5 orbits): K_{4,4,4} (1,1,1,0)<=35 + direct K_{4,4,5}
             (1,1,1,0,-1) with Cr_5<=48, deg(4)<=12, c_{ij}>=1 (10 LRAT proofs);
           - w_1 = 6 (F = 2, 29 orbits): K_{1,4,4} w_max + universal (2,1,-1)<=14,
             (2,2,-1)<=15 + Case A / Case C / Case B1 (K_{2,4,4}+K_{3,4,4}) / Case B2
             (K_{3,4,4}+K_{4,4,4}) closure;
           - w_1 = 7 (F = 3, 83 orbits): K_{1,4,4} w_max + minimal K_{3,4,4} deltas for
             normal, special, and orb#1 branches;
           - w_1 = 8 (F = 4, 241 orbits): K_{1,4,4} w_max + (2,2,1)<=18 on wmax>=2 and
             (3,1,0)<=15, (3,1,1)<=17, (3,2,0)<=17 on wmax>=3 (closing up to wmax=4!);
           - w_1 = 9 (F = 5, 582 orbits): K_{1,4,4} w_max + (2,1,0)<=14, (2,2,1)<=17 on
             wmax>=2 and (3,2,0)<=16 on wmax>=3 (closing up to wmax=4!).
         Every UNSAT deduction is independently verified by lrat-check (exact line
         "c VERIFIED" or "s VERIFIED", exit code 0, "NOT VERIFIED" absent).
  Sec 4: Exact pure-integer primal-dual closure across ALL F in {0..5} U {7..infty}:
           - 4A: Self-contained Planar-K_{2,8} Lune Bound (70-partition exact min == 16 =>
                 c_{01}=0 implies m_0+m_1>=16) + self-contained cr(K_{3,4,4}) >= 40 for
                 all F in {1..5} (zero external citation) => Reversed-Pair Peeling
                 40 + 16 + 3*12 = 92 => c_{ij} >= 1 for F in {1..5};
           - 4B: Exact rational simplex + independent pure-integer dual verification
                 (A^T y <= D, b^T y > D*(target - 1)) closing every weight 5-tuple across
                 F = 0 and every branch of F = 1, 2, 3, 4, 5 (with F = 1's sole LP
                 survivor (1,1,1,0,-1) closed by Sec 3 direct K_{4,4,5} LRAT);
           - 4C: Exact pure-integer primal-dual closure of F = 7 (w_i <= 7, Phi_free,
                 min_c = 0, 3,509 tuples) AND ALL F >= 8 (w_i <= 8, Phi_free, min_c = 0,
                 6,074 lossless tuples proving max(W_5 - E_5) <= 8).

Explicit Dependencies:
  - Helper module: run_cegar_cadical_harborth.py
  - External binaries: cadical (3.1.0+) and lrat-check
  - Upstream unconditional results (ZERO atlas6, ZERO [SS], ZERO Zarankiewicz):
      * Kleitman (1970): Z(3,3)=1, Z(4,4)=4, Z(4,5)=8, Z(3,8)=12, Z(4,8)=24, Z(4,9)=32, Z(5,8)=48.
      * [1-ref] #61: unconditional cr(K_{4,4,4}) = 60, min_cr_S[0..16], and
        W_4 >= 17 => E_4 >= max(17, ceil(3*W_4^2/64)).
      * [1-ref] #47 / #79: unconditional pure s2-j1 LRAT Phi_j1[0..6], Phi_free[0..12],
        and cr(K_{1,4,4}) >= 12 (=> w_i <= F at F = 7).
      * [1-ref] #107 (verify_k446_exact_classical_124_unconditional_lrat.py): unconditional
        pure s2-j1 LRAT w_max caps {4:0, 5:1, 6:2, 7:3, 8:4, 9:4} and base K_{3,4,4} bounds
        K344_SPECS_BY_W1 across all 945 orbits of w_1 = 4..9.
      * Companion F = 6 verifier (verify_k445_f6_lrat.py): closes F = 6 (X_{AB} = 10)
        unconditionally across all 1,816 orbits of w_1 in {4, 6, 8, 10}.

Safe under:
    OMP_NUM_THREADS=1 python3 -B -O -W error verify_k445_exact_classical_92_unconditional_lrat.py --jobs 2
"""
import argparse
import concurrent.futures
import itertools
import os
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))
import run_cegar_cadical_harborth as rcc


def check(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILURE: " + msg)


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b:
        a, b = b, a % b
    return a


def ceil_div(a, b):
    return (a + b - 1) // b


# ---------------------------------------------------------------------------
# Section 1: Explicit 3D Integer Geodesic Witness (cr == 92) + SAT Calibration
# ---------------------------------------------------------------------------
def cross3(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def det3(a, b, c):
    return dot3(a, cross3(b, c))


def in_open_arc(p, u, v, n):
    return dot3(cross3(u, p), n) > 0 and dot3(cross3(p, v), n) > 0


def witness_points_k445():
    M = 100000
    A = [
        (M, 100, 1),
        (M, 300, 7),
        (-M, -100, 3),
        (-M, -300, 11),
    ]
    B = [
        (2, M, 100),
        (13, M, 300),
        (5, -M, 100),
        (17, -M, 300),
    ]
    C = [
        (100, 3, M),
        (300, 19, M),
        (500, 31, M),
        (-100, 7, -M),
        (-300, 23, -M),
    ]
    return A, B, C


def verify_section_1(cad=None):
    t0 = time.monotonic_ns()
    print("=== Section 1: Exact 3D Integer Spherical Geodesic Witness cr(K_{4,4,5}) <= 92 ===", flush=True)
    A, B, C = witness_points_k445()
    pts = A + B + C
    parts = [0] * 4 + [1] * 4 + [2] * 5
    check(len(pts) == 13, "Expected 13 vertices")

    # Verify exact Harborth formula H(4,4,5) = 2*Z(4,9) + Z(5,8) - Z(4,4) - 2*Z(4,5) == 92
    check(2 * 32 + 48 - 4 - 2 * 8 == 92, "Harborth formula arithmetic check failed")

    triples_checked = 0
    for i, j, k in itertools.combinations(range(13), 3):
        check(det3(pts[i], pts[j], pts[k]) != 0, "Coplanar triple: " + str((i, j, k)))
        triples_checked += 1
    check(triples_checked == 286, "Expected 286 triples")

    edges = [
        (i, j)
        for i in range(13)
        for j in range(i + 1, 13)
        if parts[i] != parts[j]
    ]
    check(len(edges) == 56, "Expected 56 edges in K_{4,4,5}")
    normals = {e: cross3(pts[e[0]], pts[e[1]]) for e in edges}
    for e, n in normals.items():
        check(n != (0, 0, 0), "Zero normal on edge " + str(e))

    cr = 0
    cross_pairs = []
    cross_rays = set()
    disjoint_pairs = 0
    for e1, e2 in itertools.combinations(edges, 2):
        if e1[0] in e2 or e1[1] in e2:
            continue
        disjoint_pairs += 1
        n1, n2 = normals[e1], normals[e2]
        L = cross3(n1, n2)
        check(L != (0, 0, 0), "Collinear great circles on " + str((e1, e2)))
        negL = (-L[0], -L[1], -L[2])
        p_pos = in_open_arc(L, pts[e1[0]], pts[e1[1]], n1) and in_open_arc(L, pts[e2[0]], pts[e2[1]], n2)
        p_neg = in_open_arc(negL, pts[e1[0]], pts[e1[1]], n1) and in_open_arc(negL, pts[e2[0]], pts[e2[1]], n2)
        check(not (p_pos and p_neg), "Both antipodal points in open arcs")
        if p_pos or p_neg:
            cr += 1
            cross_pairs.append((e1, e2))
            ray = L if p_pos else negL
            g = gcd_int(ray[0], gcd_int(ray[1], ray[2]))
            rn = (ray[0] // g, ray[1] // g, ray[2] // g)
            check(rn not in cross_rays, "Triple edge crossing detected at ray " + str(rn))
            cross_rays.add(rn)

    check(cr == 92, "Expected exactly 92 crossings, got " + str(cr))
    check(len(cross_rays) == 92, "Expected 92 distinct crossing rays")

    # Compute exact witness invariants (X_AB, m_i, c_{ij}, rA, rB, x_mask) for positive SAT calibration
    if cad is not None:
        # Vertex ordering in pts: A = 0..3, B = 4..7, C = 8..12
        cross_set = set()
        for e1, e2 in cross_pairs:
            cross_set.add((e1, e2))
            cross_set.add((e2, e1))

        x_mask = 0
        x_ab = 0
        for idx, (a1, a2, b1, b2) in enumerate(K22_LIST):
            c_pair = (
                (((a1, 4 + b1), (a2, 4 + b2)) in cross_set)
                or (((a1, 4 + b2), (a2, 4 + b1)) in cross_set)
            )
            if c_pair:
                x_mask |= 1 << idx
                x_ab += 1
        check(x_ab == 4, "Witness K_{4,4} core expected X_AB == 4, got " + str(x_ab))

        # Cyclic order of neighbors around each vertex of A and B (via spherical orientation det3(v, u1, u2) > 0)
        def cyc4_of(v_pt, nbr_pts):
            # Fix nbr 0 first; sort remaining 3 by cyclic order around v_pt
            # p_i comes before p_j (after p_0) iff triple (p_0, p_i, p_j) is positively oriented around v_pt:
            # In spherical projection from v_pt, tangent vector from v_pt to u is cross3(v_pt, u).
            # Positive cyclic order (0, i, j) <=> det3(v_pt, p_0, p_i) & det3(v_pt, p_i, p_j) & det3(v_pt, p_j, p_0)
            # Equivalently, cyclic triple orientation of (u1, u2, u3) around v_pt:
            # sign of dot(cross(t1, t2), v_pt) where t_k = u_k - (u_k.v)v -> proportional to det3(v_pt, u1, u2) * ...
            # Use exact geodesic spherical angle ordering: project to tangent plane orthogonal to v_pt:
            # e1 = cross(v_pt, p0), e2 = cross(v_pt, e1); angle of u has cos ~ dot(u, e2)? Wait:
            # Simpler exact test: (a, b, c) is CCW around v_pt iff the oriented triangle (a, b, c)
            # viewed from +v_pt has positive sign. Since det3(a, b, c) is invariant, test all 6 perms:
            for ci, perm in enumerate(CYC4):
                ok = True
                for i1, i2, i3 in itertools.combinations(range(4), 3):
                    u1, u2, u3 = nbr_pts[perm[i1]], nbr_pts[perm[i2]], nbr_pts[perm[i3]]
                    # Geodesic rays from v_pt to u_k have tangent vectors T_k = cross(v_pt, cross(u_k, v_pt))
                    # Actually cross(v_pt, u_k) is rotated 90 deg CCW from tangent vector T_k,
                    # so (T_1, T_2, T_3) CCW around v_pt <=> (N_1, N_2, N_3) CCW around v_pt
                    # where N_k = cross(v_pt, u_k) lies in the plane v_pt^perp!
                    # Three vectors N1, N2, N3 in plane v_pt^perp are in cyclic CCW order (N1, N2, N3)
                    # iff the number of negative values among dot(cross(N1,N2),v), dot(cross(N2,N3),v), dot(cross(N3,N1),v) is <= 1!
                    N1 = cross3(v_pt, u1)
                    N2 = cross3(v_pt, u2)
                    N3 = cross3(v_pt, u3)
                    s12 = dot3(cross3(N1, N2), v_pt)
                    s23 = dot3(cross3(N2, N3), v_pt)
                    s31 = dot3(cross3(N3, N1), v_pt)
                    check(s12 != 0 and s23 != 0 and s31 != 0, "Degenerate tangent triple")
                    neg = (1 if s12 < 0 else 0) + (1 if s23 < 0 else 0) + (1 if s31 < 0 else 0)
                    if neg > 1:
                        ok = False
                        break
                if ok:
                    return ci
            raise RuntimeError("VERIFICATION FAILURE: Failed to classify cyclic order")

        rA = tuple(cyc4_of(A[i], B) for i in range(4))
        rB = tuple(cyc4_of(B[j], A) for j in range(4))

        # Exact m_i and c_{ij} for C = 8..12
        m_list = []
        for ic in range(5):
            vc = 8 + ic
            mc = 0
            for e1, e2 in cross_pairs:
                if (vc in e1 and e2[0] < 8 and e2[1] < 8) or (vc in e2 and e1[0] < 8 and e1[1] < 8):
                    mc += 1
            m_list.append(mc)
        w_list = [8 - m for m in m_list]
        c_pair_cnt = {}
        for i in range(5):
            for j in range(i + 1, 5):
                vi, vj = 8 + i, 8 + j
                cc = 0
                for e1, e2 in cross_pairs:
                    if (vi in e1 and vj in e2) or (vj in e1 and vi in e2):
                        cc += 1
                c_pair_cnt[(i, j)] = cc
        check(sum(m_list) + sum(c_pair_cnt.values()) + x_ab == 92, "Witness crossing decomposition mismatch")

        # Positive SAT calibration of K_{2,4,4}, K_{3,4,4}, K_{4,4,4}, and K_{4,4,5} encoders!
        with tempfile.TemporaryDirectory() as td:
            # 1) K_{2,4,4} on (c_0, c_1)
            ws2 = tuple(sorted((w_list[0], w_list[1]), reverse=True))
            enc2 = build_k244_enc(x_ab, rA, rB, x_mask, ws2, c_pair_cnt[(0, 1)])
            check(solve_sat_status(enc2, td, cad, timeout=30) == 10, "Calibration FAIL: K_{2,4,4} witness should be SAT")
            # 2) K_{3,4,4} on (c_0, c_1, c_2)
            cr3 = c_pair_cnt[(0, 1)] + c_pair_cnt[(0, 2)] + c_pair_cnt[(1, 2)]
            ws3 = tuple(sorted((w_list[0], w_list[1], w_list[2]), reverse=True))
            enc3 = build_k344_enc(x_ab, rA, rB, x_mask, ws3, cr3)
            check(solve_sat_status(enc3, td, cad, timeout=30) == 10, "Calibration FAIL: K_{3,4,4} witness should be SAT")
            # 3) K_{4,4,4} on (c_0, c_1, c_2, c_3)
            cr4 = sum(c_pair_cnt[(i, j)] for i in range(4) for j in range(i + 1, 4))
            ws4 = tuple(sorted((w_list[0], w_list[1], w_list[2], w_list[3]), reverse=True))
            enc4 = build_k444_enc(x_ab, rA, rB, x_mask, ws4, cr4)
            check(solve_sat_status(enc4, td, cad, timeout=30) == 10, "Calibration FAIL: K_{4,4,4} witness should be SAT")
            # 4) K_{4,4,5} on all 5 vertices of C (with min_c_pair=1 and deg4_max exact!)
            cr5 = sum(c_pair_cnt.values())
            order_c = sorted(range(5), key=lambda i: -w_list[i])
            ws5 = tuple(w_list[i] for i in order_c)
            last_v = order_c[4]
            deg_last = sum(c_pair_cnt[(min(i, last_v), max(i, last_v))] for i in range(5) if i != last_v)
            min_cp = min(c_pair_cnt.values())
            enc5 = build_k445_enc(x_ab, rA, rB, x_mask, ws5, cr5, deg4_max=deg_last, enforce_c_ge1=(min_cp >= 1))
            check(solve_sat_status(enc5, td, cad, timeout=60) == 10, "Calibration FAIL: K_{4,4,5} witness should be SAT")
        cal_msg = " + 4/4 positive SAT calibrations (K_{2,4,4}/K_{3,4,4}/K_{4,4,4}/K_{4,4,5})"
    else:
        cal_msg = ""

    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        "  [PASS] Explicit 3D integer spherical geodesic K_{4,4,5}: cr == %d (%d triples, %d disjoint pairs, %d distinct rays)%s (%d ms)"
        % (cr, triples_checked, disjoint_pairs, len(cross_rays), cal_msg, dt_ms),
        flush=True,
    )


# ---------------------------------------------------------------------------
# Section 2: Exhaustive F_2-Parity Classification of K_{4,4} (w_1 = 4..9)
# ---------------------------------------------------------------------------
CYC4 = [
    (0, 1, 2, 3),
    (0, 1, 3, 2),
    (0, 2, 1, 3),
    (0, 2, 3, 1),
    (0, 3, 1, 2),
    (0, 3, 2, 1),
]
CYC4_MAP = {c: i for i, c in enumerate(CYC4)}
S4 = list(itertools.permutations(range(4)))
S4_IDX = {p: i for i, p in enumerate(S4)}
K22_LIST = [
    (a1, a2, b1, b2)
    for a1 in range(4)
    for a2 in range(a1 + 1, 4)
    for b1 in range(4)
    for b2 in range(b1 + 1, 4)
]
K22_IDX = {t: i for i, t in enumerate(K22_LIST)}


def canon_cyc4(seq):
    i = seq.index(min(seq))
    return seq[i:] + seq[:i]


ACT_CYC = [[0] * 6 for _ in range(24)]
ACT_CYC_REV = [[0] * 6 for _ in range(24)]
for _pi, _p in enumerate(S4):
    for _ci, _c in enumerate(CYC4):
        ACT_CYC[_pi][_ci] = CYC4_MAP[canon_cyc4(tuple(_p[x] for x in _c))]
        ACT_CYC_REV[_pi][_ci] = CYC4_MAP[canon_cyc4(tuple(_p[x] for x in reversed(_c)))]


def triple_ori_1(ci, x, y, z):
    """Returns 1 iff (x, y, z) is in positive cyclic order CYC4[ci]."""
    c = CYC4[ci]
    pos = {v: i for i, v in enumerate(c)}
    return 1 if ((pos[y] - pos[x]) % 4) < ((pos[z] - pos[x]) % 4) else 0


def map_x_mask(x, pi_a, pi_b, swap):
    pA = S4[pi_a]
    pB = S4[pi_b]
    nx = 0
    cur = x
    while cur:
        lsb = cur & -cur
        idx = lsb.bit_length() - 1
        cur ^= lsb
        a1, a2, b1, b2 = K22_LIST[idx]
        na1, na2 = pA[a1], pA[a2]
        nb1, nb2 = pB[b1], pB[b2]
        if na1 > na2:
            na1, na2 = na2, na1
        if nb1 > nb2:
            nb1, nb2 = nb2, nb1
        nidx = K22_IDX[(nb1, nb2, na1, na2) if swap else (na1, na2, nb1, nb2)]
        nx |= 1 << nidx
    return nx


def canon_rot_full(rA, rB):
    best_sA = None
    cands_A = []
    for rev in (0, 1):
        act = ACT_CYC_REV if rev else ACT_CYC
        for pi_b in range(24):
            mapped = [act[pi_b][c] for c in rA]
            sA = tuple(sorted(mapped))
            if best_sA is None or sA < best_sA:
                best_sA = sA
                cands_A = [(pi_b, rev, mapped)]
            elif sA == best_sA:
                cands_A.append((pi_b, rev, mapped))
    best = None
    for pi_b, rev, mapped in cands_A:
        act = ACT_CYC_REV if rev else ACT_CYC
        pos = defaultdict(list)
        for a, val in enumerate(mapped):
            pos[val].append(a)
        vals = sorted(pos.keys())
        groups = [list(itertools.permutations(pos[v])) for v in vals]
        pB = S4[pi_b]
        for prod in itertools.product(*groups):
            old_order = [a for g in prod for a in g]
            pA = [0] * 4
            for new_a, old_a in enumerate(old_order):
                pA[old_a] = new_a
            pi_a = S4_IDX[tuple(pA)]
            new_rB = [0] * 4
            for b in range(4):
                new_rB[pB[b]] = act[pi_a][rB[b]]
            cand = (best_sA, tuple(new_rB))
            if best is None or cand < best:
                best = cand
    return best


def get_rot_aut(rA, rB):
    """Full stabilizer of (rA, rB) in G = ((S_4 x S_4) |x C_2) x C_2 (|G| = 2304)."""
    auts = []
    for swap in (0, 1):
        srcA, srcB = (rB, rA) if swap else (rA, rB)
        for rev in (0, 1):
            act = ACT_CYC_REV if rev else ACT_CYC
            for pi_b in range(24):
                mappedA = [act[pi_b][c] for c in srcA]
                if tuple(sorted(mappedA)) != rA:
                    continue
                pos = defaultdict(list)
                for a, val in enumerate(mappedA):
                    pos[val].append(a)
                vals = sorted(pos.keys())
                groups = [list(itertools.permutations(pos[v])) for v in vals]
                pB = S4[pi_b]
                for prod in itertools.product(*groups):
                    old_order = [a for g in prod for a in g]
                    pA = [0] * 4
                    for new_a, old_a in enumerate(old_order):
                        pA[old_a] = new_a
                    pi_a = S4_IDX[tuple(pA)]
                    new_rB = [0] * 4
                    for b in range(4):
                        new_rB[pB[b]] = act[pi_a][srcB[b]]
                    if tuple(new_rB) == rB:
                        auts.append((pi_a, pi_b, 0) if swap == 0 else (pi_b, pi_a, 1))
    return auts


def verify_section_2():
    t0 = time.monotonic_ns()
    print("=== Section 2: Exhaustive F_2-Parity Classification of K_{4,4} (w_1 = 4..9) ===", flush=True)

    rotA_reps = set()
    for mult in itertools.combinations_with_replacement(range(6), 4):
        best = None
        for pi_b in range(24):
            t1 = tuple(sorted(ACT_CYC[pi_b][c] for c in mult))
            t2 = tuple(sorted(ACT_CYC_REV[pi_b][c] for c in mult))
            if best is None or t1 < best:
                best = t1
            if t2 < best:
                best = t2
        rotA_reps.add(best)
    check(len(rotA_reps) == 10, "Expected 10 rotA reps")

    seen = set()
    for rA in sorted(rotA_reps):
        stab = []
        for rev in (0, 1):
            act = ACT_CYC_REV if rev else ACT_CYC
            for pi_b in range(24):
                mapped = [act[pi_b][c] for c in rA]
                if tuple(sorted(mapped)) != rA:
                    continue
                pos = defaultdict(list)
                for a, val in enumerate(mapped):
                    pos[val].append(a)
                vals = sorted(pos.keys())
                groups = [list(itertools.permutations(pos[v])) for v in vals]
                for prod in itertools.product(*groups):
                    old_order = [a for g in prod for a in g]
                    pA = [0] * 4
                    for new_a, old_a in enumerate(old_order):
                        pA[old_a] = new_a
                    stab.append((S4_IDX[tuple(pA)], pi_b, rev))
        visited_rB = set()
        for rB in itertools.product(range(6), repeat=4):
            if rB in visited_rB:
                continue
            orb = set()
            for pi_a, pi_b, rev in stab:
                act = ACT_CYC_REV if rev else ACT_CYC
                pB = S4[pi_b]
                nrB = [0] * 4
                for b in range(4):
                    nrB[pB[b]] = act[pi_a][rB[b]]
                orb.add(tuple(nrB))
            visited_rB.update(orb)
            repB = min(orb)
            c1 = canon_rot_full(rA, repB)
            c2 = canon_rot_full(repB, rA)
            seen.add(c1 if c1 < c2 else c2)

    rot_orbits = sorted(seen)
    check(len(rot_orbits) == 875, "Expected 875 K_{4,4} rotation orbits, got " + str(len(rot_orbits)))

    G_SIZE = 24 * 24 * 2 * 2
    total_rot_systems = 0
    auts_map = {}
    for rA, rB in rot_orbits:
        auts = get_rot_aut(rA, rB)
        check(G_SIZE % len(auts) == 0, "Stabilizer order must divide |G|")
        total_rot_systems += G_SIZE // len(auts)
        auts_map[(rA, rB)] = auts
    check(total_rot_systems == 6 ** 8, "Orbit-stabilizer sum mismatch: " + str(total_rot_systems))

    eqs = []
    for a1 in range(4):
        for a2 in range(a1 + 1, 4):
            for b1, b2, b3 in itertools.combinations(range(4), 3):
                mask = (
                    (1 << K22_IDX[(a1, a2, b1, b2)])
                    | (1 << K22_IDX[(a1, a2, b1, b3)])
                    | (1 << K22_IDX[(a1, a2, b2, b3)])
                )
                eqs.append(("A", a1, a2, b1, b2, b3, mask))
    for b1 in range(4):
        for b2 in range(b1 + 1, 4):
            for a1, a2, a3 in itertools.combinations(range(4), 3):
                mask = (
                    (1 << K22_IDX[(a1, a2, b1, b2)])
                    | (1 << K22_IDX[(a1, a3, b1, b2)])
                    | (1 << K22_IDX[(a2, a3, b1, b2)])
                )
                eqs.append(("B", b1, b2, a1, a2, a3, mask))
    k33_masks = []
    for A3 in itertools.combinations(range(4), 3):
        for B3 in itertools.combinations(range(4), 3):
            m = 0
            for a1, a2 in itertools.combinations(A3, 2):
                for b1, b2 in itertools.combinations(B3, 2):
                    m |= 1 << K22_IDX[(a1, a2, b1, b2)]
            k33_masks.append(m)
    check(len(eqs) == 48 and len(k33_masks) == 16, "Expected 48 + 16 parity eqs")

    all_masks = [e[6] for e in eqs] + k33_masks
    pivots = {}
    zero_combs = []
    for ei, m in enumerate(all_masks):
        comb = 1 << ei
        cur = m
        while cur:
            p = cur.bit_length() - 1
            if p in pivots:
                pm, pc = pivots[p]
                cur ^= pm
                comb ^= pc
            else:
                pivots[p] = (cur, comb)
                break
        else:
            zero_combs.append(comb)
    piv_cols = sorted(pivots.keys(), reverse=True)
    for c in piv_cols:
        m, comb = pivots[c]
        for c2 in piv_cols:
            if c2 < c and ((m >> c2) & 1):
                m2, comb2 = pivots[c2]
                m ^= m2
                comb ^= comb2
        pivots[c] = (m, comb)
    free_cols = [c for c in range(36) if c not in pivots]
    check(len(pivots) == 27 and len(free_cols) == 9, "Expected rank 27, nullity 9")

    null_basis = []
    for fc in free_cols:
        v = 1 << fc
        for pc, (pm, _) in pivots.items():
            if (pm >> fc) & 1:
                v |= 1 << pc
        null_basis.append(v)
    null_vecs = [0]
    for b in null_basis:
        null_vecs = null_vecs + [v ^ b for v in null_vecs]
    check(len(null_vecs) == 512, "Expected 512 nullspace vectors")
    for b in null_basis:
        for m in all_masks:
            check(((b & m).bit_count() & 1) == 0, "Nullspace basis failed parity check")

    orbits_by_w = {w: [] for w in range(4, 10)}
    raw_counts = defaultdict(int)
    covered_counts = defaultdict(int)
    for rA, rB in rot_orbits:
        rhs = 0
        for ei, e in enumerate(eqs):
            if e[0] == "A":
                _, a1, a2, b1, b2, b3, _ = e
                bit = 1 ^ (triple_ori_1(rA[a1], b1, b2, b3) ^ triple_ori_1(rA[a2], b1, b2, b3))
            else:
                _, b1, b2, a1, a2, a3, _ = e
                bit = 1 ^ (triple_ori_1(rB[b1], a1, a2, a3) ^ triple_ori_1(rB[b2], a1, a2, a3))
            if bit:
                rhs |= 1 << ei
        rhs |= ((1 << 16) - 1) << 48
        for zc in zero_combs:
            check(((rhs & zc).bit_count() & 1) == 0, "Unexpected F_2 inconsistency")
        x0 = 0
        for pc, (_, comb) in pivots.items():
            if (rhs & comb).bit_count() & 1:
                x0 |= 1 << pc
        for ei, m in enumerate(all_masks):
            check(((x0 & m).bit_count() & 1) == ((rhs >> ei) & 1), "Particular solution x0 failed eq")

        xs_by_w = defaultdict(list)
        for nv in null_vecs:
            x = x0 ^ nv
            w = x.bit_count()
            check(w >= 4, "Impossible w_1 <= 3 found!")
            if w <= 9:
                xs_by_w[w].append(x)
                raw_counts[w] += 1
        if xs_by_w:
            auts = auts_map[(rA, rB)]
            for w, xs in xs_by_w.items():
                xs_set = set(xs)
                seen_x = set()
                for x in xs:
                    if x in seen_x:
                        continue
                    orbits_by_w[w].append((rA, rB, x))
                    orb_x = set()
                    for pi_a, pi_b, sw in auts:
                        nx = map_x_mask(x, pi_a, pi_b, sw)
                        check(nx in xs_set, "Automorphism mapped x outside solution set")
                        orb_x.add(nx)
                    seen_x.update(orb_x)
                    covered_counts[w] += len(orb_x)
                check(len(seen_x) == len(xs_set), "Orbit partition mismatch on x")

    expected_unique = {4: 5, 5: 5, 6: 29, 7: 83, 8: 241, 9: 582}
    expected_raw = {4: 5, 5: 5, 6: 29, 7: 83, 8: 274, 9: 621}
    for w in range(4, 10):
        check(len(orbits_by_w[w]) == expected_unique[w], "Unique orbit count mismatch at w1=" + str(w))
        check(raw_counts[w] == expected_raw[w], "Raw count mismatch at w1=" + str(w))
        check(covered_counts[w] == raw_counts[w], "Covered count mismatch at w1=" + str(w))

    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        "  [PASS] All 875 K_{4,4} rotation orbits (orbit sum == 6^8 = %d) classified; w_1<=3 empty; unique orbits w_1=4..9: %s (%d ms)"
        % (total_rot_systems, str([len(orbits_by_w[w]) for w in range(4, 10)]), dt_ms),
        flush=True,
    )
    return orbits_by_w


# ---------------------------------------------------------------------------
# Section 3: Pure s2-j1 Encoders & lrat-check-Verified Delta Certificates
# ---------------------------------------------------------------------------
# Exact [1-ref] #107 base K_{3,4,4} bounds (already lrat-check verified across all 945 orbits):
WMAX_CAP_BY_W1_107 = {4: 0, 5: 1, 6: 2, 7: 3, 8: 4, 9: 4}
K344_SPECS_BY_W1_107 = {
    4: ([], []),
    5: ([(1, 1, 1, 21), (1, 1, 0, 15), (1, 0, 0, 14), (0, 0, 0, 14)], []),
    6: ([(1, 1, 1, 18), (1, 1, 0, 14)], [(2, 1, 0, 16), (2, 1, 1, 19), (2, 2, 0, 19), (2, 2, 1, 21), (2, 2, 2, 23)]),
    7: ([(1, 1, 1, 15), (1, 1, 0, 13)], [(2, 1, 0, 14), (2, 1, 1, 16), (2, 2, 0, 16), (2, 2, 1, 18), (2, 2, 2, 20)]),
    8: ([(1, 1, 1, 15)], [(2, 1, 0, 14), (2, 1, 1, 16), (2, 2, 0, 16), (2, 2, 1, 17), (2, 2, 2, 19)]),
    9: ([(1, 1, 1, 14)], [(2, 1, 1, 15), (2, 2, 0, 15), (2, 2, 1, 16), (2, 2, 2, 18)]),
}


def pin_ab_orbit(enc, rA, rB, x_mask):
    A = enc.parts[1]
    B = enc.parts[2]
    for ia, a in enumerate(A):
        for b1, b2, b3 in itertools.combinations(range(4), 3):
            lit = enc.ori_lit(a, B[b1], B[b2], B[b3])
            val = triple_ori_1(rA[ia], b1, b2, b3)
            enc.cnf.add((lit if val == 1 else -lit,))
    for ib, b in enumerate(B):
        for a1, a2, a3 in itertools.combinations(range(4), 3):
            lit = enc.ori_lit(b, A[a1], A[a2], A[a3])
            val = triple_ori_1(rB[ib], a1, a2, a3)
            enc.cnf.add((lit if val == 1 else -lit,))
    for idx, (a1, a2, b1, b2) in enumerate(K22_LIST):
        qv = enc.q_pure[(1, 2, A[a1], A[a2], B[b1], B[b2])]
        enc.cnf.add((qv if ((x_mask >> idx) & 1) else -qv,))


def add_s2_j1_constraints(enc):
    for p1 in range(3):
        for p2 in range(p1 + 1, 3):
            p3 = 3 - p1 - p2
            for w in enc.parts[p3][1:]:
                for x1, x2 in itertools.combinations(enc.parts[p1], 2):
                    for y1, y2 in itertools.combinations(enc.parts[p2], 2):
                        enc.add_witness_eq(p1, p2, x1, x2, y1, y2, w)
    enc.add_lemma_j1_all()


def build_k144_enc(w1, rA, rB, x_mask, w_req):
    k_tot = w1 + (8 - w_req)
    enc = rcc.RotationEncoder((1, 4, 4), k_tot)
    pin_ab_orbit(enc, rA, rB, x_mask)
    q_m0 = [qv for k, qv in enc.q_mix.items() if k[0] in (1, 2)]
    enc.cnf.add_atmost_totalizer(q_m0, 8 - w_req)
    return enc


def build_k244_enc(w1, rA, rB, x_mask, ws, cr_max):
    k_tot = cr_max + w1 + sum(8 - w for w in ws)
    enc = rcc.RotationEncoder((2, 4, 4), k_tot)
    pin_ab_orbit(enc, rA, rB, x_mask)
    if ws[0] == ws[1]:
        enc.cnf.add_lex_le(enc.v_ovars[0], enc.v_ovars[1])
    add_s2_j1_constraints(enc)
    q_C = (
        [qv for k, qv in enc.q_pure.items() if 0 in (k[0], k[1])]
        + [qv for k, qv in enc.q_mix.items() if k[0] == 0]
    )
    enc.cnf.add_atmost_totalizer(q_C, cr_max)
    for i, w in enumerate(ws):
        v = enc.parts[0][i]
        q_mv = [qv for k, qv in enc.q_mix.items() if k[0] in (1, 2) and v in (k[3], k[4])]
        enc.cnf.add_atmost_totalizer(q_mv, 8 - w)
    return enc


def build_k344_enc(w1, rA, rB, x_mask, ws, cr_max):
    k_tot = cr_max + w1 + sum(8 - w for w in ws)
    enc = rcc.RotationEncoder((3, 4, 4), k_tot)
    pin_ab_orbit(enc, rA, rB, x_mask)
    if ws[0] == ws[1]:
        enc.cnf.add_lex_le(enc.v_ovars[0], enc.v_ovars[1])
    if ws[1] == ws[2]:
        enc.cnf.add_lex_le(enc.v_ovars[1], enc.v_ovars[2])
    add_s2_j1_constraints(enc)
    q_C = (
        [qv for k, qv in enc.q_pure.items() if 0 in (k[0], k[1])]
        + [qv for k, qv in enc.q_mix.items() if k[0] == 0]
    )
    enc.cnf.add_atmost_totalizer(q_C, cr_max)
    for i, w in enumerate(ws):
        v = enc.parts[0][i]
        q_mv = [qv for k, qv in enc.q_mix.items() if k[0] in (1, 2) and v in (k[3], k[4])]
        enc.cnf.add_atmost_totalizer(q_mv, 8 - w)
    return enc


def build_k444_enc(w1, rA, rB, x_mask, ws, cr_max):
    k_tot = cr_max + w1 + sum(8 - w for w in ws)
    enc = rcc.RotationEncoder((4, 4, 4), k_tot)
    pin_ab_orbit(enc, rA, rB, x_mask)
    for i in range(3):
        if ws[i] == ws[i + 1]:
            enc.cnf.add_lex_le(enc.v_ovars[i], enc.v_ovars[i + 1])
    add_s2_j1_constraints(enc)
    q_C = (
        [qv for k, qv in enc.q_pure.items() if 0 in (k[0], k[1])]
        + [qv for k, qv in enc.q_mix.items() if k[0] == 0]
    )
    enc.cnf.add_atmost_totalizer(q_C, cr_max)
    for i, w in enumerate(ws):
        v = enc.parts[0][i]
        q_mv = [qv for k, qv in enc.q_mix.items() if k[0] in (1, 2) and v in (k[3], k[4])]
        enc.cnf.add_atmost_totalizer(q_mv, 8 - w)
    return enc


def build_k445_enc(w1, rA, rB, x_mask, ws, cr_max, deg4_max=None, enforce_c_ge1=True):
    k_tot = cr_max + w1 + sum(8 - w for w in ws)
    enc = rcc.RotationEncoder((5, 4, 4), k_tot)
    pin_ab_orbit(enc, rA, rB, x_mask)
    # Symmetry break ONLY among indices with identical weight AND identical role (never involving vertex 4 if deg4_max is set)
    lim_sym = 3 if deg4_max is not None else 4
    for i in range(lim_sym):
        if ws[i] == ws[i + 1]:
            enc.cnf.add_lex_le(enc.v_ovars[i], enc.v_ovars[i + 1])
    add_s2_j1_constraints(enc)
    q_C = (
        [qv for k, qv in enc.q_pure.items() if 0 in (k[0], k[1])]
        + [qv for k, qv in enc.q_mix.items() if k[0] == 0]
    )
    enc.cnf.add_atmost_totalizer(q_C, cr_max)
    for i, w in enumerate(ws):
        v = enc.parts[0][i]
        q_mv = [qv for k, qv in enc.q_mix.items() if k[0] in (1, 2) and v in (k[3], k[4])]
        enc.cnf.add_atmost_totalizer(q_mv, 8 - w)
    if enforce_c_ge1:
        for i in range(5):
            for j in range(i + 1, 5):
                u, v = enc.parts[0][i], enc.parts[0][j]
                q_pair = (
                    [qv for k, qv in enc.q_pure.items() if k[0] == 0 and k[2] == u and k[3] == v]
                    + [qv for k, qv in enc.q_mix.items() if k[0] == 0 and k[1] == u and k[2] == v]
                )
                check(len(q_pair) == 28, "Expected 28 pair crossing vars")
                enc.cnf.add(tuple(q_pair))
    if deg4_max is not None:
        v4 = enc.parts[0][4]
        q_deg4 = (
            [qv for k, qv in enc.q_pure.items() if k[0] == 0 and (k[2] == v4 or k[3] == v4)]
            + [qv for k, qv in enc.q_mix.items() if k[0] == 0 and (k[1] == v4 or k[2] == v4)]
        )
        check(len(q_deg4) == 112, "Expected 112 degree-4 crossing vars")
        enc.cnf.add_atmost_totalizer(q_deg4, deg4_max)
    return enc


def solve_sat_status(enc, scratch, cad, timeout=180):
    cnf_path = os.path.join(scratch, "cal.cnf")
    with open(cnf_path, "w", encoding="utf-8") as f:
        f.write("p cnf %d %d\n" % (enc.cnf.nvars, len(enc.cnf.clauses)))
        for cl in enc.cnf.clauses:
            f.write(" ".join(str(x) for x in cl) + " 0\n")
    env = os.environ.copy()
    env["OMP_NUM_THREADS"] = "1"
    proc = subprocess.run([cad, "-q", cnf_path], capture_output=True, text=True, timeout=timeout, env=env)
    return proc.returncode


def run_maybe_unsat_lrat(enc, scratch, cad, lrat_bin, timeout=240):
    """Run CaDiCaL with LRAT logging. If UNSAT (rc==20), verify via lrat-check and return (True, lrat_bytes).
    If SAT (rc==10), return (False, 0). Any other exit code raises RuntimeError."""
    cnf_path = os.path.join(scratch, "f.cnf")
    lrat_path = os.path.join(scratch, "f.lrat")
    with open(cnf_path, "w", encoding="utf-8") as f:
        f.write("p cnf %d %d\n" % (enc.cnf.nvars, len(enc.cnf.clauses)))
        for cl in enc.cnf.clauses:
            f.write(" ".join(str(x) for x in cl) + " 0\n")
    env = os.environ.copy()
    env["OMP_NUM_THREADS"] = "1"
    proc = subprocess.run(
        [cad, "-q", "--lrat=true", "--binary=false", cnf_path, lrat_path],
        capture_output=True,
        text=True,
        timeout=timeout,
        env=env,
    )
    if proc.returncode == 10:
        if os.path.exists(lrat_path):
            os.remove(lrat_path)
        return False, 0
    check(proc.returncode == 20, "Unexpected CaDiCaL exit code: " + str(proc.returncode))
    lrat_bytes = os.path.getsize(lrat_path)
    chk = subprocess.run([lrat_bin, cnf_path, lrat_path], capture_output=True, text=True, timeout=600)
    lines = [line.strip() for line in chk.stdout.splitlines()]
    lrat_ok = (
        chk.returncode == 0
        and ("c VERIFIED" in lines or "s VERIFIED" in lines)
        and ("NOT VERIFIED" not in chk.stdout)
    )
    check(lrat_ok, "lrat-check FAILED (rc=%d): %s" % (chk.returncode, chk.stdout + chk.stderr))
    os.remove(lrat_path)
    return True, lrat_bytes


def run_unsat_lrat(enc, scratch, cad, lrat_bin, label, timeout=240):
    is_unsat, lrat_bytes = run_maybe_unsat_lrat(enc, scratch, cad, lrat_bin, timeout=timeout)
    check(is_unsat, "Expected UNSAT for " + label + " but got SAT")
    return lrat_bytes


# Exact branch delta specifications (shared identically between Sec 3 LRAT prover & Sec 4 LP verifier!):
F2_UNIV_W2 = [(2, 1, -1, 14), (2, 2, -1, 15)]
F2_CASE_A = [(2, 0, 0, 14), (2, 2, 2, 24)]
F2_CASE_C_K3 = [(2, 0, 0, 14)]
F2_CASE_C_K4 = [(2, 2, 2, -1, 36), (2, 2, 2, -2, 29)]
F2_CASE_B1_K2 = [(2, 2, 9), (2, 1, 6), (2, 0, 5)]
F2_CASE_B1_K3 = [(2, 2, 2, 31), (2, 1, 0, 19)]
F2_CASE_B2_K3 = [(2, 2, 2, 24)]
F2_CASE_B2_K4 = [(2, 2, 0, 0, 32), (2, 2, 0, -1, 30), (2, 1, 0, 0, 31)]

F3_NORM_W2 = [(2, 1, -1, 13), (2, 0, 0, 14), (2, 1, 1, 17), (2, 2, -1, 15), (2, 2, 2, 21)]
F3_NORM_W3 = [(3, 1, -1, 14), (3, 1, 0, 16), (3, 1, 1, 18), (3, 2, 0, 18), (3, 3, -2, 15), (3, 3, -1, 17), (3, 3, 0, 20)]
F3_SP_W2 = [(2, 2, -1, 15), (2, 0, 0, 14), (2, 1, 1, 18), (2, 2, 0, 17), (2, 2, 1, 20)]
F3_SP_W3 = [(3, 1, -1, 14), (3, 1, 0, 16), (3, 2, 0, 18), (3, 3, -2, 15), (3, 3, -1, 17), (3, 3, 0, 20)]
F3_ORB1_W2 = [(2, 2, -1, 14), (2, 0, 0, 14), (2, 1, 0, 15), (2, 1, 1, 18), (2, 2, 0, 17), (2, 2, 1, 20), (2, 2, 2, 22)]
F3_ORB1_W3 = [
    (3, 0, 0, 15), (3, 1, -1, 14), (3, 1, 0, 16), (3, 1, 1, 18),
    (3, 2, -2, 14), (3, 2, -1, 16), (3, 2, 0, 18), (3, 2, 1, 20),
    (3, 3, -2, 15), (3, 3, -1, 17), (3, 3, 0, 20), (3, 3, 1, 20), (3, 3, 3, 24),
]

F4_W2 = [(2, 2, 1, 18)]
F4_W3 = [(3, 1, 0, 15), (3, 1, 1, 17), (3, 2, 0, 17)]

F5_W2 = [(2, 1, 0, 14), (2, 2, 1, 17)]
F5_W3 = [(3, 2, 0, 16)]


def verify_orbit_worker(task):
    w1, idx, rA, rB, x_mask, cad, lrat_bin = task
    n_lrat = 0
    tot_bytes = 0
    branch = None

    with tempfile.TemporaryDirectory() as td:
        if w1 == 5:
            # F = 1: certify K_{4,4,4} (1,1,1,0)<=35 => Cr_4(0,1,2,3)>=36 => deg(4)<=12 when Cr_5<=48,
            # then certify direct K_{4,4,5} (1,1,1,0,-1) with Cr_5<=48, deg(4)<=12, c_{ij}>=1 UNSAT!
            enc4 = build_k444_enc(w1, rA, rB, x_mask, (1, 1, 1, 0), 35)
            tot_bytes += run_unsat_lrat(enc4, td, cad, lrat_bin, "w1=5 orb#%d K444 (1,1,1,0)<=35" % idx, timeout=300)
            n_lrat += 1
            enc5 = build_k445_enc(w1, rA, rB, x_mask, (1, 1, 1, 0, -1), 48, deg4_max=12, enforce_c_ge1=True)
            tot_bytes += run_unsat_lrat(enc5, td, cad, lrat_bin, "w1=5 orb#%d K445 (1,1,1,0,-1)<=48" % idx, timeout=600)
            n_lrat += 1
            branch = "F1_direct_k445"

        elif w1 == 6:
            # F = 2: first certify w_max <= 1 via K_{1,4,4} w_req=2 if applicable
            u2, b2 = run_maybe_unsat_lrat(build_k144_enc(w1, rA, rB, x_mask, 2), td, cad, lrat_bin)
            if u2:
                n_lrat += 1
                tot_bytes += b2
                branch = "F2_wmax1"
            else:
                # Universal w_max == 2 bounds (also certifying cr(K_{3,4,4}) >= 40!)
                for a, b, c, cr in F2_UNIV_W2:
                    tot_bytes += run_unsat_lrat(
                        build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                        td, cad, lrat_bin, "w1=6 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                    )
                    n_lrat += 1
                u_200, b_200 = run_maybe_unsat_lrat(build_k344_enc(w1, rA, rB, x_mask, (2, 0, 0), 14), td, cad, lrat_bin)
                if u_200:
                    n_lrat += 1
                    tot_bytes += b_200
                    u_222, b_222 = run_maybe_unsat_lrat(build_k344_enc(w1, rA, rB, x_mask, (2, 2, 2), 24), td, cad, lrat_bin)
                    if u_222:
                        n_lrat += 1
                        tot_bytes += b_222
                        branch = "F2_CaseA"
                    else:
                        for a, b, c, d, cr4 in F2_CASE_C_K4:
                            tot_bytes += run_unsat_lrat(
                                build_k444_enc(w1, rA, rB, x_mask, (a, b, c, d), cr4),
                                td, cad, lrat_bin, "w1=6 orb#%d K444 %s<=%d" % (idx, str((a, b, c, d)), cr4),
                                timeout=300,
                            )
                            n_lrat += 1
                        branch = "F2_CaseC"
                else:
                    u_p20, b_p20 = run_maybe_unsat_lrat(build_k244_enc(w1, rA, rB, x_mask, (2, 0), 5), td, cad, lrat_bin)
                    if u_p20:
                        n_lrat += 1
                        tot_bytes += b_p20
                        for a, b, cr2 in F2_CASE_B1_K2[:-1]:
                            tot_bytes += run_unsat_lrat(
                                build_k244_enc(w1, rA, rB, x_mask, (a, b), cr2),
                                td, cad, lrat_bin, "w1=6 orb#%d K244 %s<=%d" % (idx, str((a, b)), cr2),
                            )
                            n_lrat += 1
                        for a, b, c, cr3 in F2_CASE_B1_K3:
                            tot_bytes += run_unsat_lrat(
                                build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr3),
                                td, cad, lrat_bin, "w1=6 orb#%d K344 %s<=%d" % (idx, str((a, b, c)), cr3),
                            )
                            n_lrat += 1
                        branch = "F2_CaseB1"
                    else:
                        for a, b, c, cr3 in F2_CASE_B2_K3:
                            tot_bytes += run_unsat_lrat(
                                build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr3),
                                td, cad, lrat_bin, "w1=6 orb#%d K344 %s<=%d" % (idx, str((a, b, c)), cr3),
                            )
                            n_lrat += 1
                        for a, b, c, d, cr4 in F2_CASE_B2_K4:
                            tot_bytes += run_unsat_lrat(
                                build_k444_enc(w1, rA, rB, x_mask, (a, b, c, d), cr4),
                                td, cad, lrat_bin, "w1=6 orb#%d K444 %s<=%d" % (idx, str((a, b, c, d)), cr4),
                                timeout=300,
                            )
                            n_lrat += 1
                        branch = "F2_CaseB2"

        elif w1 == 7:
            # F = 3: K_{1,4,4} w_max classification + minimal delta queries
            u2, b2 = run_maybe_unsat_lrat(build_k144_enc(w1, rA, rB, x_mask, 2), td, cad, lrat_bin)
            if u2:
                n_lrat += 1
                tot_bytes += b2
                branch = "F3_wmax1"
            else:
                u3, b3 = run_maybe_unsat_lrat(build_k144_enc(w1, rA, rB, x_mask, 3), td, cad, lrat_bin)
                if u3:
                    n_lrat += 1
                    tot_bytes += b3
                is_w3 = not u3
                u_21m1, b_21m1 = run_maybe_unsat_lrat(build_k344_enc(w1, rA, rB, x_mask, (2, 1, -1), 13), td, cad, lrat_bin)
                if u_21m1:
                    n_lrat += 1
                    tot_bytes += b_21m1
                    for a, b, c, cr in F3_NORM_W2[1:]:
                        tot_bytes += run_unsat_lrat(
                            build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                            td, cad, lrat_bin, "w1=7 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                        )
                        n_lrat += 1
                    if is_w3:
                        for a, b, c, cr in F3_NORM_W3:
                            tot_bytes += run_unsat_lrat(
                                build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                                td, cad, lrat_bin, "w1=7 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                            )
                            n_lrat += 1
                        branch = "F3_norm_w3"
                    else:
                        branch = "F3_norm_w2"
                else:
                    u_22m1, b_22m1 = run_maybe_unsat_lrat(build_k344_enc(w1, rA, rB, x_mask, (2, 2, -1), 15), td, cad, lrat_bin)
                    if u_22m1:
                        n_lrat += 1
                        tot_bytes += b_22m1
                        for a, b, c, cr in F3_SP_W2[1:]:
                            tot_bytes += run_unsat_lrat(
                                build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                                td, cad, lrat_bin, "w1=7 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                            )
                            n_lrat += 1
                        if is_w3:
                            for a, b, c, cr in F3_SP_W3:
                                tot_bytes += run_unsat_lrat(
                                    build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                                    td, cad, lrat_bin, "w1=7 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                                )
                                n_lrat += 1
                            branch = "F3_sp_w3"
                        else:
                            branch = "F3_sp_w2"
                    else:
                        for a, b, c, cr in F3_ORB1_W2:
                            tot_bytes += run_unsat_lrat(
                                build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                                td, cad, lrat_bin, "w1=7 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                            )
                            n_lrat += 1
                        if is_w3:
                            for a, b, c, cr in F3_ORB1_W3:
                                tot_bytes += run_unsat_lrat(
                                    build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                                    td, cad, lrat_bin, "w1=7 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                                )
                                n_lrat += 1
                            branch = "F3_orb1_w3"
                        else:
                            branch = "F3_orb1_w2"

        elif w1 == 8:
            # F = 4: K_{1,4,4} w_max + delta queries (note F4_W3 closes BOTH wmax=3 and wmax=4!)
            u2, b2 = run_maybe_unsat_lrat(build_k144_enc(w1, rA, rB, x_mask, 2), td, cad, lrat_bin)
            if u2:
                n_lrat += 1
                tot_bytes += b2
                branch = "F4_wmax1"
            else:
                for a, b, c, cr in F4_W2:
                    tot_bytes += run_unsat_lrat(
                        build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                        td, cad, lrat_bin, "w1=8 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                    )
                    n_lrat += 1
                u3, b3 = run_maybe_unsat_lrat(build_k144_enc(w1, rA, rB, x_mask, 3), td, cad, lrat_bin)
                if u3:
                    n_lrat += 1
                    tot_bytes += b3
                    branch = "F4_wmax2"
                else:
                    for a, b, c, cr in F4_W3:
                        tot_bytes += run_unsat_lrat(
                            build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                            td, cad, lrat_bin, "w1=8 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                        )
                        n_lrat += 1
                    branch = "F4_wmax4"

        elif w1 == 9:
            # F = 5: K_{1,4,4} w_max + delta queries (note F5_W3 closes BOTH wmax=3 and wmax=4!)
            u2, b2 = run_maybe_unsat_lrat(build_k144_enc(w1, rA, rB, x_mask, 2), td, cad, lrat_bin)
            if u2:
                n_lrat += 1
                tot_bytes += b2
                branch = "F5_wmax1"
            else:
                for a, b, c, cr in F5_W2:
                    tot_bytes += run_unsat_lrat(
                        build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                        td, cad, lrat_bin, "w1=9 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                    )
                    n_lrat += 1
                u3, b3 = run_maybe_unsat_lrat(build_k144_enc(w1, rA, rB, x_mask, 3), td, cad, lrat_bin)
                if u3:
                    n_lrat += 1
                    tot_bytes += b3
                    branch = "F5_wmax2"
                else:
                    for a, b, c, cr in F5_W3:
                        tot_bytes += run_unsat_lrat(
                            build_k344_enc(w1, rA, rB, x_mask, (a, b, c), cr),
                            td, cad, lrat_bin, "w1=9 orb#%d %s<=%d" % (idx, str((a, b, c)), cr),
                        )
                        n_lrat += 1
                    branch = "F5_wmax4"
        else:
            raise RuntimeError("VERIFICATION FAILURE: Unsupported w1=" + str(w1))

    return w1, idx, branch, n_lrat, tot_bytes


def verify_section_3(orbits_by_w, w1_list, jobs, cad, lrat_bin):
    t0 = time.monotonic_ns()
    print(
        "=== Section 3: Pure s2-j1 lrat-check-Verified Delta Certificates (w_1 in %s, jobs=%d) ==="
        % (str(w1_list), jobs),
        flush=True,
    )
    total_lrat = 0
    total_bytes = 0
    branches_seen = defaultdict(int)

    for w1 in w1_list:
        tw = time.monotonic_ns()
        orbs = orbits_by_w[w1]
        tasks = [(w1, i, rA, rB, x, cad, lrat_bin) for i, (rA, rB, x) in enumerate(orbs)]
        w_lrat = 0
        w_bytes = 0
        w_branches = defaultdict(int)
        if jobs <= 1:
            for t in tasks:
                _, _, br, nl, nb = verify_orbit_worker(t)
                w_lrat += nl
                w_bytes += nb
                w_branches[br] += 1
                branches_seen[br] += 1
        else:
            with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
                for _, _, br, nl, nb in ex.map(verify_orbit_worker, tasks):
                    w_lrat += nl
                    w_bytes += nb
                    w_branches[br] += 1
                    branches_seen[br] += 1
        total_lrat += w_lrat
        total_bytes += w_bytes
        dt_w = (time.monotonic_ns() - tw) // 1_000_000
        print(
            "  [PASS] w_1=%d (F=%d): %d/%d orbits CLOSED, %d LRAT proofs VERIFIED (%d KB, %d ms) branches=%s"
            % (w1, w1 - 4, len(orbs), len(orbs), w_lrat, w_bytes // 1024, dt_w, str(dict(sorted(w_branches.items())))),
            flush=True,
        )

    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        "  [PASS] Section 3 complete: %d LRAT proofs verified (%d KB total, %d ms)"
        % (total_lrat, total_bytes // 1024, dt_ms),
        flush=True,
    )
    return total_lrat, total_bytes, dict(branches_seen)


# ---------------------------------------------------------------------------
# Section 4: Pure-Integer Exact Primal-Dual Closure (ZERO floats, ZERO '/')
# ---------------------------------------------------------------------------
def q_norm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = gcd_int(n, d)
    return (n // g, d // g)


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    check(b[0] != 0, "Zero pivot in exact rational simplex")
    return q_norm(a[0] * b[1], a[1] * b[0])


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def solve_dual_cert_k5_exact(rows, rhs):
    """Exact rational simplex (Bland's rule) for max b^T y s.t. A^T y <= 1, y >= 0 on K_5 (10 edges).
    Returns integer (D, y_int) with D > 0 and y_int[j] >= 0."""
    m = 10
    n = len(rows)
    tot_cols = n + m
    tab = []
    for e in range(m):
        row = [(rows[j][e], 1) for j in range(n)]
        for i in range(m):
            row.append((1 if i == e else 0, 1))
        row.append((1, 1))
        tab.append(row)
    obj = [(-rhs[j], 1) for j in range(n)] + [(0, 1)] * (m + 1)
    tab.append(obj)
    basis = list(range(n, n + m))

    while True:
        enter = -1
        for j in range(tot_cols):
            if tab[m][j][0] < 0:
                enter = j
                break
        if enter == -1:
            break
        leave = -1
        best_ratio = None
        for i in range(m):
            aij = tab[i][enter]
            if aij[0] > 0:
                ratio = q_div(tab[i][tot_cols], aij)
                if best_ratio is None or q_lt(ratio, best_ratio) or (ratio == best_ratio and basis[i] < basis[leave]):
                    best_ratio = ratio
                    leave = i
        check(leave != -1, "Unbounded dual LP")
        piv = tab[leave][enter]
        row_l = tab[leave]
        for j in range(tot_cols + 1):
            row_l[j] = q_div(row_l[j], piv)
        for i in range(m + 1):
            if i == leave:
                continue
            fac = tab[i][enter]
            if fac[0] != 0:
                ri = tab[i]
                for j in range(tot_cols + 1):
                    if row_l[j][0] != 0:
                        ri[j] = q_sub(ri[j], q_mul(fac, row_l[j]))
        basis[leave] = enter

    y_rat = [(0, 1)] * n
    for i in range(m):
        if basis[i] < n:
            y_rat[basis[i]] = tab[i][tot_cols]
    D = 1
    for num, den in y_rat:
        if num != 0:
            g = gcd_int(D, den)
            D = (D // g) * den
    y_int = [num * (D // den) for num, den in y_rat]
    return D, y_int


def verify_dual_cert_k5_integer(rows, rhs, D, y_int, target_sum_c):
    """Independent 6-line pure-integer primal-dual certificate verification (ZERO division, ZERO floats)."""
    check(D > 0, "Dual denominator must be positive")
    for yj in y_int:
        check(yj >= 0, "Negative dual multiplier")
    for e in range(10):
        lhs = 0
        for j in range(len(rows)):
            if y_int[j] != 0 and rows[j][e] != 0:
                lhs += rows[j][e] * y_int[j]
        check(lhs <= D, "Dual feasibility violated on edge " + str(e))
    obj_num = 0
    for j in range(len(rhs)):
        if y_int[j] != 0:
            obj_num += rhs[j] * y_int[j]
    check(
        obj_num > D * (target_sum_c - 1),
        "Dual objective insufficient: %d <= %d * %d" % (obj_num, D, target_sum_c - 1),
    )


EDGES5 = list(itertools.combinations(range(5), 2))
E_IDX5 = {e: i for i, e in enumerate(EDGES5)}
MIN_CR_S = [24, 25, 25, 25, 26, 27, 30, 30, 32, 32, 32, 33, 35, 35, 36, 36, 36]
PHI_J1 = {
    0: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    1: [0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2],
    2: [0, 0, 0, 1, 2, 3, 4, 4, 4, 4, 4, 4, 4],
    3: [0, 0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 6],
    4: [0, 0, 0, 1, 2, 3, 4, 4, 5, 6, 7, 7, 8],
    5: [0, 0, 0, 1, 2, 3, 4, 5, 7, 8, 8, 8, 8],
    6: [0, 0, 0, 1, 2, 3, 4, 5, 7, 8, 8, 8, 8],
}
PHI_FREE = [0, 0, 0, 1, 2, 3, 4, 5, 7, 10, 11, 13, 16]


def cr4_uncoupled_min(W4):
    if W4 <= 0:
        return 24
    if W4 <= 16:
        return MIN_CR_S[W4]
    e_u = ceil_div(3 * W4 * W4, 64)
    if e_u < 17:
        e_u = 17
    return 24 + e_u


def base107_tmap(w1, wmax):
    q1, q2 = K344_SPECS_BY_W1_107[w1]
    tmap = {}
    if wmax >= 1:
        for a, b, c, cr in q1:
            tmap[(a, b, c)] = cr + 1
    if wmax >= 2:
        for a, b, c, cr in q2:
            tmap[(a, b, c)] = cr + 1
    return tmap


def build_k5_lp(F, ws, phi, tmap, p_extra=None, q4_extra=None, min_c=1, use_f_k4=True):
    pair_lbs = []
    rows = []
    rhs = []
    for ei, (i, j) in enumerate(EDGES5):
        s = ws[i] + ws[j]
        lb = min_c
        if s > 0:
            found = 13
            for e in range(13):
                if phi[e] >= s:
                    found = e
                    break
            if found > lb:
                lb = found
        if p_extra:
            for (pa, pb), val in p_extra.items():
                if ws[i] >= pa and ws[j] >= pb and val > lb:
                    lb = val
        pair_lbs.append(lb)
        r = [0] * 10
        r[ei] = 1
        rows.append(r)
        rhs.append(lb)

    for i, j, k in itertools.combinations(range(5), 3):
        a, b, c = ws[i], ws[j], ws[k]
        lb = 12
        for (ta, tb2, tc), val in tmap.items():
            if a >= ta and b >= tb2 and c >= tc and val > lb:
                lb = val
        r = [0] * 10
        r[E_IDX5[(i, j)]] = 1
        r[E_IDX5[(i, k)]] = 1
        r[E_IDX5[(j, k)]] = 1
        rows.append(r)
        rhs.append(lb)

    for S in itertools.combinations(range(5), 4):
        W4 = sum(ws[v] for v in S)
        lb4 = cr4_uncoupled_min(W4)
        if use_f_k4 and W4 > F:
            h4 = 24 + (W4 - F)
            if h4 > lb4:
                lb4 = h4
        if q4_extra:
            s4 = tuple(ws[v] for v in S)
            for k4, v4 in q4_extra.items():
                if (
                    s4[0] >= k4[0]
                    and s4[1] >= k4[1]
                    and s4[2] >= k4[2]
                    and s4[3] >= k4[3]
                    and v4 > lb4
                ):
                    lb4 = v4
        r = [0] * 10
        for u, v in itertools.combinations(S, 2):
            r[E_IDX5[(u, v)]] = 1
        rows.append(r)
        rhs.append(lb4)

    rows.append([1] * 10)
    rhs.append(48)
    return pair_lbs, rows, rhs


def enum_lossless_tuples5(F_thresh, wmax):
    """Exact lossless enumeration of w_0 >= w_1 >= w_2 >= w_3 >= w_4 with w_0 <= wmax and sum(w) > F_thresh.
    Because w_0 + w_1 + w_2 + w_3 + w_4 >= F_thresh + 1 and w_i <= w_0, necessarily
    w_4 >= F_thresh + 1 - 4*w_0 (EXACT lossless lower bound; no truncation assumption)."""
    res = []
    for w0 in range(1, wmax + 1):
        wmin = F_thresh + 1 - 4 * w0
        for w1 in range(w0, wmin - 1, -1):
            for w2 in range(w1, wmin - 1, -1):
                for w3 in range(w2, wmin - 1, -1):
                    lo4 = F_thresh + 1 - (w0 + w1 + w2 + w3)
                    if wmin > lo4:
                        lo4 = wmin
                    for w4 in range(w3, lo4 - 1, -1):
                        if w0 + w1 + w2 + w3 + w4 > F_thresh:
                            res.append((w0, w1, w2, w3, w4))
    return res


def specs_to_tmap(specs):
    return {(a, b, c): cr + 1 for (a, b, c, cr) in specs}


def verify_section_4(branches_seen=None):
    t0 = time.monotonic_ns()
    print("=== Section 4: Pure-Integer Exact Primal-Dual Closure (F=0..5 & F>=7, ZERO floats, ZERO '/') ===", flush=True)

    # 4A. Self-contained Planar-K_{2,8} Lune Bound + self-contained cr(K_{3,4,4}) >= 40 for F in {1..5}
    min_lune = 999
    part_cnt = 0
    for A_set in itertools.combinations(range(8), 4):
        part_cnt += 1
        B_set = [x for x in range(8) if x not in A_set]
        val = 0
        for a in A_set:
            for b in B_set:
                d = a - b if a >= b else b - a
                if 8 - d < d:
                    d = 8 - d
                val += d - 1
        if val < min_lune:
            min_lune = val
    check(part_cnt == 70 and min_lune == 16, "Planar-K_{2,8} lune minimum expected 16 over 70 partitions")

    # Verify cr(K_{3,4,4}) >= 40 for EVERY F in {1, 2, 3, 4, 5} (both wmax<=1 and wmax>=2 branches)
    k344_checked = 0
    k344_min_all = 999
    for F in range(1, 6):
        w1 = F + 4
        wcap = WMAX_CAP_BY_W1_107[w1]
        phi = PHI_J1[F]
        for wm_branch in ([1] if wcap == 1 else [1, wcap]):
            tmap = base107_tmap(w1, min(wm_branch, 2))
            if F == 2 and wm_branch >= 2:
                # Uses our Sec 3 universal F=2 wmax=2 LRAT bound (2,2,-1) <= 15 => >= 16!
                tmap[(2, 2, -1)] = 16
            for w0 in range(1, wm_branch + 1):
                wmin3 = F + 1 - 2 * w0
                for w1v in range(w0, wmin3 - 1, -1):
                    lo2 = F + 1 - (w0 + w1v)
                    if wmin3 > lo2:
                        lo2 = wmin3
                    for w2v in range(w1v, lo2 - 1, -1):
                        W3 = w0 + w1v + w2v
                        if W3 <= F:
                            continue
                        k344_checked += 1
                        psum = 0
                        for a, b in ((w0, w1v), (w0, w2v), (w1v, w2v)):
                            s = a + b
                            lb = 0
                            if s > 0:
                                lb = 13
                                for e in range(13):
                                    if phi[e] >= s:
                                        lb = e
                                        break
                            psum += lb
                        tlb = 12
                        for (ta, tb2, tc), val in tmap.items():
                            if w0 >= ta and w1v >= tb2 and w2v >= tc and val > tlb:
                                tlb = val
                        cr3 = 28 + F - W3 + (psum if psum > tlb else tlb)
                        if cr3 < k344_min_all:
                            k344_min_all = cr3
                        check(cr3 >= 40, "K_{3,4,4} fell below 40 at F=%d ws=%s" % (F, str((w0, w1v, w2v))))
    check(40 + 16 + 3 * 12 == 92, "Reversed-pair peeling arithmetic check failed")
    print(
        "  [PASS] 4A Self-contained Reversed-Pair Peeling (F=1..5): 70-partition lune min==16, K_{3,4,4} min cr==%d >= 40 (%d triples) => 40+16+36==92 => c_{ij}>=1"
        % (k344_min_all, k344_checked),
        flush=True,
    )

    # 4B. Exact Pure-Integer Primal-Dual K_5 LP Closure for ALL branches of F = 0, 1, 2, 3, 4, 5!
    # F = 0: w_max == 0 (#107) => W_5 <= 0 = F => cr(D) >= 92 trivially.
    check(WMAX_CAP_BY_W1_107[4] == 0, "Expected F=0 wmax cap == 0")

    def merge_tmap(base, delta_specs):
        out = dict(base)
        for a, b, c, cr in delta_specs:
            v = cr + 1
            if v > out.get((a, b, c), 12):
                out[(a, b, c)] = v
        return out

    # Complete branch registry mapping every Sec 3 branch name -> (F, wmax, tmap, p_extra, q4_extra, allowed_survs)
    branch_specs = {
        "F1_direct_k445": (1, 1, base107_tmap(5, 1), None, None, [(1, 1, 1, 0, -1)]),
        "F2_wmax1": (2, 1, base107_tmap(6, 1), None, None, []),
        "F2_CaseA": (2, 2, merge_tmap(base107_tmap(6, 2), F2_UNIV_W2 + F2_CASE_A), None, None, []),
        "F2_CaseC": (
            2, 2,
            merge_tmap(base107_tmap(6, 2), F2_UNIV_W2 + F2_CASE_C_K3),
            None,
            {(a, b, c, d): cr4 + 1 for (a, b, c, d, cr4) in F2_CASE_C_K4},
            [],
        ),
        "F2_CaseB1": (
            2, 2,
            merge_tmap(base107_tmap(6, 2), F2_UNIV_W2 + F2_CASE_B1_K3),
            {(a, b): cr2 + 1 for (a, b, cr2) in F2_CASE_B1_K2},
            None,
            [],
        ),
        "F2_CaseB2": (
            2, 2,
            merge_tmap(base107_tmap(6, 2), F2_UNIV_W2 + F2_CASE_B2_K3),
            None,
            {(a, b, c, d): cr4 + 1 for (a, b, c, d, cr4) in F2_CASE_B2_K4},
            [],
        ),
        "F3_wmax1": (3, 1, base107_tmap(7, 1), None, None, []),
        "F3_norm_w2": (3, 2, merge_tmap(base107_tmap(7, 2), F3_NORM_W2), None, None, []),
        "F3_norm_w3": (3, 3, merge_tmap(base107_tmap(7, 2), F3_NORM_W2 + F3_NORM_W3), None, None, []),
        "F3_sp_w2": (3, 2, merge_tmap(base107_tmap(7, 2), F3_SP_W2), None, None, []),
        "F3_sp_w3": (3, 3, merge_tmap(base107_tmap(7, 2), F3_SP_W2 + F3_SP_W3), None, None, []),
        "F3_orb1_w2": (3, 2, merge_tmap(base107_tmap(7, 2), F3_ORB1_W2), None, None, []),
        "F3_orb1_w3": (3, 3, merge_tmap(base107_tmap(7, 2), F3_ORB1_W2 + F3_ORB1_W3), None, None, []),
        "F4_wmax1": (4, 1, base107_tmap(8, 1), None, None, []),
        "F4_wmax2": (4, 2, merge_tmap(base107_tmap(8, 2), F4_W2), None, None, []),
        "F4_wmax4": (4, 4, merge_tmap(base107_tmap(8, 2), F4_W2 + F4_W3), None, None, []),
        "F5_wmax1": (5, 1, base107_tmap(9, 1), None, None, []),
        "F5_wmax2": (5, 2, merge_tmap(base107_tmap(9, 2), F5_W2), None, None, []),
        "F5_wmax4": (5, 4, merge_tmap(base107_tmap(9, 2), F5_W2 + F5_W3), None, None, []),
    }

    if branches_seen is not None:
        for br in branches_seen:
            check(br in branch_specs, "Sec 3 produced unverified branch: " + str(br))

    total_lp_certs = 0
    total_tuples_15 = 0
    for br_name, (F, wmax, tmap, p_extra, q4_extra, allowed_survs) in branch_specs.items():
        tups = enum_lossless_tuples5(F, wmax)
        lp_solved = 0
        survs = []
        for ws in tups:
            total_tuples_15 += 1
            W = sum(ws)
            target_sum_c = 48 + W - F
            pair_lbs, rows, rhs = build_k5_lp(F, ws, PHI_J1[F], tmap, p_extra=p_extra, q4_extra=q4_extra, min_c=1)
            if sum(pair_lbs) >= target_sum_c or 48 >= target_sum_c:
                continue
            D, y_int = solve_dual_cert_k5_exact(rows, rhs)
            obj_num = sum(rhs[j] * y_int[j] for j in range(len(rhs)))
            if obj_num <= D * (target_sum_c - 1):
                survs.append(ws)
            else:
                verify_dual_cert_k5_integer(rows, rhs, D, y_int, target_sum_c)
                lp_solved += 1
        check(
            sorted(survs) == sorted(allowed_survs),
            "Branch %s survivors mismatch: expected %s, got %s" % (br_name, str(allowed_survs), str(survs)),
        )
        total_lp_certs += lp_solved

    print(
        "  [PASS] 4B F=0..5 K_5 LP closure: ALL 19 branches verified (%d tuples, %d exact integer dual LP certs; sole F=1 LP survivor (1,1,1,0,-1) closed by Sec 3 direct K_{4,4,5} LRAT)"
        % (total_tuples_15, total_lp_certs),
        flush=True,
    )

    # 4C. Exact Pure-Integer Primal-Dual Closure of F = 7 (w_i <= 7, Phi_free, min_c = 0)
    #     AND ALL F >= 8 (w_i <= 8 unconditionally, Phi_free, min_c = 0, proving W_5 - E_5 <= 8)!
    tups_f7 = enum_lossless_tuples5(7, 7)
    lp_f7 = 0
    for ws in tups_f7:
        W = sum(ws)
        target_sum_c = 48 + W - 7
        pair_lbs, rows, rhs = build_k5_lp(7, ws, PHI_FREE, {}, min_c=0, use_f_k4=True)
        if sum(pair_lbs) >= target_sum_c or 48 >= target_sum_c:
            continue
        D, y_int = solve_dual_cert_k5_exact(rows, rhs)
        verify_dual_cert_k5_integer(rows, rhs, D, y_int, target_sum_c)
        lp_f7 += 1
    total_lp_certs += lp_f7

    tups_f8p = enum_lossless_tuples5(8, 8)
    lp_f8p = 0
    for ws in tups_f8p:
        W = sum(ws)
        target_sum_c = 48 + W - 8
        # Fast uncoupled check: 3 * Cr_5 >= sum_{S} Cr_4(S)
        s4 = sum(cr4_uncoupled_min(W - w) for w in ws)
        if ceil_div(s4, 3) >= target_sum_c:
            continue
        pair_lbs, rows, rhs = build_k5_lp(8, ws, PHI_FREE, {}, min_c=0, use_f_k4=False)
        if sum(pair_lbs) >= target_sum_c or 48 >= target_sum_c:
            continue
        D, y_int = solve_dual_cert_k5_exact(rows, rhs)
        verify_dual_cert_k5_integer(rows, rhs, D, y_int, target_sum_c)
        lp_f8p += 1
    total_lp_certs += lp_f8p

    print(
        "  [PASS] 4C F=7 (%d tuples, %d dual LP certs) & ALL F>=8 (%d lossless tuples, %d dual LP certs; max(W_5-E_5)<=8) CLOSED with min_c=0 & Phi_free"
        % (len(tups_f7), lp_f7, len(tups_f8p), lp_f8p),
        flush=True,
    )

    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        "  [PASS] Section 4 complete: %d exact integer dual LP certificates verified (%d ms)"
        % (total_lp_certs, dt_ms),
        flush=True,
    )
    return total_lp_certs


def main():
    parser = argparse.ArgumentParser(
        description="Verify unconditional exact classical cr(K_{4,4,5}) = 92 (F=0..5 & F>=7) via lrat-check."
    )
    parser.add_argument("--jobs", type=int, default=1, help="Parallel worker count for Section 3 (default 1).")
    parser.add_argument("--w1", type=str, default="5,6,7,8,9", help="Comma-separated w1 weights to verify in Sec 3.")
    parser.add_argument("--skip-sec3", action="store_true", help="Skip Section 3 LRAT run (verify Secs 1, 2, 4 only).")
    args = parser.parse_args()

    t_all = time.monotonic_ns()
    cad = None
    lrat_bin = None
    if not args.skip_sec3:
        cad = rcc.find_cadical()
        lrat_bin = rcc.find_lrat_check()
        check(cad is not None and lrat_bin is not None, "cadical or lrat-check binary not found")
    verify_section_1(cad=cad)
    orbits_by_w = verify_section_2()

    total_lrat = 0
    total_bytes = 0
    w1_list = []
    branches_seen = None
    if not args.skip_sec3:
        w1_list = [int(tok.strip()) for tok in args.w1.split(",") if tok.strip()]
        check(len(w1_list) > 0, "Empty --w1 list is not allowed")
        check(len(w1_list) == len(set(w1_list)), "Duplicate entries in --w1 list")
        for w1 in w1_list:
            check(w1 in (5, 6, 7, 8, 9), "Invalid w1 value: " + str(w1))
        total_lrat, total_bytes, branches_seen = verify_section_3(orbits_by_w, w1_list, args.jobs, cad, lrat_bin)

    lp_certs = verify_section_4(branches_seen=branches_seen)
    dt_ms = (time.monotonic_ns() - t_all) // 1_000_000
    print("", flush=True)
    is_full = (not args.skip_sec3) and (set(w1_list) == {5, 6, 7, 8, 9})
    if is_full:
        print(
            "ALL SECTIONS PASSED 100%%! UNCONDITIONAL EXACT CLASSICAL cr(K_{4,4,5}) = 92 = H(4,4,5) (F=0..5 & F>=7; combine with verify_k445_f6_lrat.py for F=6) VERIFIED (%d LRAT proofs, %d KB LRAT, %d exact integer dual LP certs, %d ms)"
            % (total_lrat, total_bytes // 1024, lp_certs, dt_ms),
            flush=True,
        )
    else:
        mode = "skip-sec3" if args.skip_sec3 else ("subset w1=" + str(w1_list))
        print(
            "PARTIAL CHECK PASSED (%s; NOT a full unconditional F=0..5 & F>=7 verification) (%d LRAT proofs, %d KB LRAT, %d exact integer dual LP certs, %d ms)"
            % (mode, total_lrat, total_bytes // 1024, lp_certs, dt_ms),
            flush=True,
        )


if __name__ == "__main__":
    main()
