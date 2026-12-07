#!/usr/bin/env python3
"""
AI-Provenance & Review Status: Generated and audited by AI agents; zero human peer review yet. Independent human verification is encouraged.

Standalone Zero-Floating-Point-Math, Zero-Division, Zero-Assert, lrat-check VERIFIED Verifier for:

  UNCONDITIONAL F = 6 (X_{AB} = 10) CLOSURE OF cr(K_{4,4,5}) = 92 = H(4,4,5)
  (ZERO [SS] 2026, ZERO atlas6, ZERO Zarankiewicz Conjecture, ZERO Reversed-Pair Peeling!)

Sections:
  Sec 1: Explicit 13-point integer 3D spherical geodesic witness of K_{4,4,5} with
         exact crossing count 92 (all 286 vertex triples non-coplanar, all 56 arcs
         strictly shorter than pi, all 92 crossing points strictly distinct), PLUS
         positive SAT calibration of K_{2,4,4} encoder on a true subdrawing.
  Sec 2: Exact exhaustive F_2-parity classification of K_{4,4} across all 875
         rotation orbits under G = ((S_4 x S_4) |x C_2) x C_2 (|G| = 2,304;
         exact orbit-size sum == 6^8 = 1,679,616), solving the 48 K_{2,3}/K_{3,2}
         + 16 K_{3,3}-odd parity system over F_2 (rank 27, nullity 9, 512 solutions
         per rotation orbit), proving w_1 <= 3 empty, and deduplicating ALL parity
         classes w_1 in {4, 6, 8, 10} (covering every (w_1, w_2) with w_1 + 2*w_2 = 10!)
         to exactly (5, 29, 241, 1541) unique symmetry-reduced orbits (sum = 1,816;
         with exact raw-count orbit partition checks (5, 29, 274, 1684)).
  Sec 3: Pure s2-j1 (ZERO atlas6) lrat-check-verified closure of ALL 1,816 orbits
         across w_1 in {4, 6, 8, 10} via a 3-tier cascade:
           - Tier 0 (K_{1,4,4}, w_req = 2 UNSAT => w_i <= 1): closes 744 orbits;
           - Tier 1 (K_{2,4,4}, ws = (2, 2), cr_max = 6 UNSAT => c_{uv} >= 7 on
             every (2, 2) pair): closes 1,065 orbits;
           - Tier 2 (K_{3,4,4}, (2, 2, 2, cr_max = 18) UNSAT AND (2, 1, 1, cr_max = 14)
             UNSAT): closes all remaining 7 orbits (3 at w_1 = 6, 3 at w_1 = 8,
             1 at w_1 = 10).
         Every single UNSAT deduction is independently verified by lrat-check
         (exact line "c VERIFIED" or "s VERIFIED", exit code 0).
  Sec 4: Exact pure-integer primal-dual K_5 LP closure of ALL F = 6 weight 5-tuples
         (1 <= w_0 <= 6, lossless truncation w_i >= -3*w_0, W > 6, min_c = 0):
           - Confirms baseline (without Tier 0/1/2) leaves strictly the 3 survivors
             ((2, 2, 2, 2, -1), (2, 2, 2, 1, 0), (2, 2, 1, 1, 1)) (all at W = 7,
             sum(pair_lbs) = 48 < 49);
           - Certifies 100% closure to cr >= 92 under Tier 0 (trivially W <= 5 < 6),
             Tier 1 (c_{uv} >= 7 on (2, 2) pairs), and Tier 2 ((2, 2, 2) >= 19 and
             (2, 1, 1) >= 15), producing an explicit integer dual certificate (D, y)
             for every LP instance and verifying it by pure integer multiplication.

Explicit Dependencies:
  - Helper module: run_cegar_cadical_harborth.py
  - External binaries: cadical (3.1.0+) and lrat-check
  - Upstream results (all unconditional, ZERO atlas6, ZERO [SS]):
      * Kleitman (1970): Z(3,3)=1, Z(4,4)=4, Z(3,8)=12, Z(4,8)=24, Z(5,8)=48.
      * [1-ref] #61: unconditional cr(K_{4,4,4}) = 60, min_cr_S[0..16], and
        W_4 >= 17 => E_4 >= max(17, ceil(3*W_4^2/64)).
      * [1-ref] #79: unconditional pure s2-j1 LRAT cr(K_{1,4,4}) >= 12 (=> w_i <= 6
        at F = 6) and Phi_j1[6][0..12] = [0,0,0,1,2,3,4,5,7,8,8,8,8].

Safe under:
    OMP_NUM_THREADS=1 python3 -B -O -W error verify_k445_f6_lrat.py --jobs 2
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


# ---------------------------------------------------------------------------
# Section 1: Explicit Zero-Float 3D Integer Spherical Geodesic Witness (92)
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


def verify_section_1():
    t0 = time.monotonic_ns()
    print("=== Section 1: Exact 3D Integer Spherical Geodesic Witness cr(K_{4,4,5}) <= 92 ===", flush=True)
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
    pts = A + B + C
    parts = [0] * 4 + [1] * 4 + [2] * 5
    check(len(pts) == 13, "Expected 13 vertices")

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
            ray = L if p_pos else negL
            g = gcd_int(ray[0], gcd_int(ray[1], ray[2]))
            rn = (ray[0] // g, ray[1] // g, ray[2] // g)
            check(rn not in cross_rays, "Triple edge crossing detected at ray " + str(rn))
            cross_rays.add(rn)

    check(cr == 92, "Expected exactly 92 crossings, got " + str(cr))
    check(len(cross_rays) == 92, "Expected 92 distinct crossing rays")
    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        "  [PASS] Explicit 3D integer spherical geodesic K_{4,4,5}: cr == %d (%d triples, %d disjoint pairs, %d distinct rays, %d ms)"
        % (cr, triples_checked, disjoint_pairs, len(cross_rays), dt_ms),
        flush=True,
    )


# ---------------------------------------------------------------------------
# Section 2: Exhaustive F_2-Parity Classification of K_{4,4} (w_1 in {4,6,8,10})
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
K22_IDX = {k: i for i, k in enumerate(K22_LIST)}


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
    print("=== Section 2: Exhaustive F_2-Parity Classification of K_{4,4} (w_1 in {4, 6, 8, 10}) ===", flush=True)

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
    check(len(rot_orbits) == 875, "Expected 875 K_{4,4} rotation orbits")

    G_SIZE = 24 * 24 * 2 * 2
    total_rot_systems = 0
    auts_map = {}
    for rA, rB in rot_orbits:
        auts = get_rot_aut(rA, rB)
        check(G_SIZE % len(auts) == 0, "Stabilizer order must divide |G|")
        total_rot_systems += G_SIZE // len(auts)
        auts_map[(rA, rB)] = auts
    check(total_rot_systems == 6 ** 8, "Orbit-stabilizer sum mismatch")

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

    target_ws = (4, 6, 8, 10)
    orbits_by_w = {w: [] for w in target_ws}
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
            if w in orbits_by_w:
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

    expected_unique = {4: 5, 6: 29, 8: 241, 10: 1541}
    expected_raw = {4: 5, 6: 29, 8: 274, 10: 1684}
    for w in target_ws:
        check(len(orbits_by_w[w]) == expected_unique[w], "Unique orbit count mismatch at w1=" + str(w))
        check(raw_counts[w] == expected_raw[w], "Raw count mismatch at w1=" + str(w))
        check(covered_counts[w] == raw_counts[w], "Covered count mismatch at w1=" + str(w))

    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        "  [PASS] All 875 K_{4,4} rotation orbits (orbit sum == 6^8 = %d) classified; w_1<=3 empty; unique orbits w_1 in {4,6,8,10}: %s (sum=%d, %d ms)"
        % (
            total_rot_systems,
            str([len(orbits_by_w[w]) for w in target_ws]),
            sum(len(orbits_by_w[w]) for w in target_ws),
            dt_ms,
        ),
        flush=True,
    )
    return orbits_by_w


# ---------------------------------------------------------------------------
# Section 3: Pure s2-j1 lrat-check-Verified 3-Tier Cascade (ALL 1,816 Orbits)
# ---------------------------------------------------------------------------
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


def build_k144_enc(w1, rA, rB, x_mask, w_req):
    k_tot = w1 + (8 - w_req)
    enc = rcc.RotationEncoder((1, 4, 4), k_tot)
    pin_ab_orbit(enc, rA, rB, x_mask)
    q_m0 = [qv for k, qv in enc.q_mix.items() if k[0] in (1, 2)]
    enc.cnf.add_atmost_totalizer(q_m0, 8 - w_req)
    return enc


def build_k244_enc(w1, rA, rB, x_mask, ws, cr_max):
    k_tot = cr_max + w1 + (8 - ws[0]) + (8 - ws[1])
    enc = rcc.RotationEncoder((2, 4, 4), k_tot)
    pin_ab_orbit(enc, rA, rB, x_mask)
    if ws[0] == ws[1]:
        enc.cnf.add_lex_le(enc.v_ovars[0], enc.v_ovars[1])
    for p1 in range(3):
        for p2 in range(p1 + 1, 3):
            p3 = 3 - p1 - p2
            for w in enc.parts[p3][1:]:
                for x1, x2 in itertools.combinations(enc.parts[p1], 2):
                    for y1, y2 in itertools.combinations(enc.parts[p2], 2):
                        enc.add_witness_eq(p1, p2, x1, x2, y1, y2, w)
    enc.add_lemma_j1_all()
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
    for p1 in range(3):
        for p2 in range(p1 + 1, 3):
            p3 = 3 - p1 - p2
            for w in enc.parts[p3][1:]:
                for x1, x2 in itertools.combinations(enc.parts[p1], 2):
                    for y1, y2 in itertools.combinations(enc.parts[p2], 2):
                        enc.add_witness_eq(p1, p2, x1, x2, y1, y2, w)
    enc.add_lemma_j1_all()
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


def run_unsat_lrat(enc, scratch, cad, lrat_bin, timeout=180):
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
    check(proc.returncode == 20, "Expected UNSAT (rc=20), got rc=" + str(proc.returncode))
    lrat_bytes = os.path.getsize(lrat_path)
    chk = subprocess.run([lrat_bin, cnf_path, lrat_path], capture_output=True, text=True, timeout=300)
    lines = [line.strip() for line in chk.stdout.splitlines()]
    lrat_ok = (
        chk.returncode == 0
        and ("c VERIFIED" in lines or "s VERIFIED" in lines)
        and "NOT VERIFIED" not in chk.stdout
    )
    check(lrat_ok, "lrat-check did not return exact VERIFIED line: " + chk.stdout + " " + chk.stderr)
    return lrat_bytes


def verify_single_orbit_f6_worker(args):
    w1, oi, rA, rB, x_mask, cad, lrat_bin = args
    with tempfile.TemporaryDirectory(prefix="k445_f6_lrat_") as td:
        # Tier 0: K_{1,4,4} w_req = 2 (if UNSAT, proves w_i <= 1 => ALL 3 survivors die!)
        enc0 = build_k144_enc(w1, rA, rB, x_mask, 2)
        st0, _, _, _ = rcc.run_cadical(enc0.cnf, td, cad, verify_lrat=False, timeout=60)
        if st0 == "UNSAT":
            lb = run_unsat_lrat(enc0, td, cad, lrat_bin, timeout=60)
            return oi, 0, 1, lb
        check(st0 == "SAT", "Unexpected K_{1,4,4} status: " + str(st0))

        # Tier 1: K_{2,4,4} ws = (2, 2), cr_max = 6 (if UNSAT, proves c_{uv} >= 7 on (2,2) pairs => ALL 3 survivors die!)
        enc1 = build_k244_enc(w1, rA, rB, x_mask, (2, 2), 6)
        st1, _, _, _ = rcc.run_cadical(enc1.cnf, td, cad, verify_lrat=False, timeout=60)
        if st1 == "UNSAT":
            lb = run_unsat_lrat(enc1, td, cad, lrat_bin, timeout=120)
            return oi, 1, 1, lb
        check(st1 == "SAT", "Unexpected K_{2,4,4} status: " + str(st1))

        # Tier 2: K_{3,4,4} (2, 2, 2, cr_max = 18) AND (2, 1, 1, cr_max = 14) UNSAT => ALL 3 survivors die!
        enc2a = build_k344_enc(w1, rA, rB, x_mask, (2, 2, 2), 18)
        lb2a = run_unsat_lrat(enc2a, td, cad, lrat_bin, timeout=180)
        enc2b = build_k344_enc(w1, rA, rB, x_mask, (2, 1, 1), 14)
        lb2b = run_unsat_lrat(enc2b, td, cad, lrat_bin, timeout=180)
        return oi, 2, 2, lb2a + lb2b


def verify_section_3(orbits_by_w, w1_list, jobs, cad, lrat_bin):
    t0 = time.monotonic_ns()
    print(
        "=== Section 3: Pure s2-j1 lrat-check-Verified F = 6 Closure (w_1 in %s, jobs=%d) ==="
        % (str(w1_list), jobs),
        flush=True,
    )
    # 3A. Positive SAT calibration on K_{2,4,4} encoder (Harborth w_1=4 orbit: ws=(0,0), cr_max=0 MUST be SAT!)
    with tempfile.TemporaryDirectory(prefix="k445_f6_cal_") as td:
        sat_any = False
        for rA, rB, x in orbits_by_w[4]:
            enc_cal = build_k244_enc(4, rA, rB, x, (0, 0), 0)
            st_cal, _, _, _ = rcc.run_cadical(enc_cal.cnf, td, cad, verify_lrat=False, timeout=30)
            if st_cal == "SAT":
                sat_any = True
                break
        check(sat_any, "Positive SAT calibration failed on K_{2,4,4} encoder at w_1=4, ws=(0,0), cr_max=0")
    print("  [PASS] 3A Positive SAT calibration: K_{2,4,4} encoder SAT at w_1=4, ws=(0,0), cr_max=0", flush=True)

    total_lrat = 0
    total_bytes = 0
    for w1 in w1_list:
        tw = time.monotonic_ns()
        orbs = orbits_by_w[w1]
        tasks = [(w1, oi, rA, rB, x, cad, lrat_bin) for oi, (rA, rB, x) in enumerate(orbs)]
        w_lrat = 0
        w_bytes = 0
        tier_counts = defaultdict(int)
        tier2_ois = []
        if jobs <= 1:
            for idx, task in enumerate(tasks):
                oi, tier, lc, lb = verify_single_orbit_f6_worker(task)
                tier_counts[tier] += 1
                if tier == 2:
                    tier2_ois.append(oi)
                w_lrat += lc
                w_bytes += lb
                if (idx + 1) % 200 == 0 or idx + 1 == len(tasks):
                    dms = (time.monotonic_ns() - tw) // 1_000_000
                    print(
                        "    w1=%d: %d/%d orbits VERIFIED (%d LRATs, %d KB, %d ms)"
                        % (w1, idx + 1, len(tasks), w_lrat, w_bytes // 1024, dms),
                        flush=True,
                    )
        else:
            done = 0
            with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
                for oi, tier, lc, lb in ex.map(verify_single_orbit_f6_worker, tasks):
                    tier_counts[tier] += 1
                    if tier == 2:
                        tier2_ois.append(oi)
                    w_lrat += lc
                    w_bytes += lb
                    done += 1
                    if done % 200 == 0 or done == len(tasks):
                        dms = (time.monotonic_ns() - tw) // 1_000_000
                        print(
                            "    w1=%d: %d/%d orbits VERIFIED (%d LRATs, %d KB, %d ms)"
                            % (w1, done, len(tasks), w_lrat, w_bytes // 1024, dms),
                            flush=True,
                        )
        total_lrat += w_lrat
        total_bytes += w_bytes
        dms = (time.monotonic_ns() - tw) // 1_000_000
        print(
            "  [PASS] w1=%d (w2=%d): %d/%d orbits 100%% lrat-check VERIFIED | tiers=%s | tier2_ois=%s | %d LRATs (%d KB, %d ms)"
            % (
                w1,
                (10 - w1) // 2,
                len(orbs),
                len(orbs),
                str(dict(sorted(tier_counts.items()))),
                str(sorted(tier2_ois)),
                w_lrat,
                w_bytes // 1024,
                dms,
            ),
            flush=True,
        )
    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        "  [PASS] Section 3 complete: %d LRAT proofs VERIFIED (%d KB total, %d ms)"
        % (total_lrat, total_bytes // 1024, dt_ms),
        flush=True,
    )
    return total_lrat, total_bytes


# ---------------------------------------------------------------------------
# Section 4: Pure-Integer Exact Primal-Dual K_5 LP Closure at F = 6
# ---------------------------------------------------------------------------
def q_norm(n, d):
    if d < 0:
        n, d = -n, -d
    if n == 0:
        return (0, 1)
    g = gcd_int(n, d)
    return (n // g, d // g)


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    check(b[0] != 0, "Division by zero in exact rational simplex")
    return q_norm(a[0] * b[1], a[1] * b[0])


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def solve_dual_cert_k5_exact(rows, rhs):
    """Exact rational dual simplex on K_5 (m = 10 edges; ZERO floats, ZERO '/')."""
    m = 10
    n = len(rows)
    tot_cols = n + m
    tab = []
    for e in range(m):
        r = [(rows[j][e], 1) for j in range(n)] + [(1 if i == e else 0, 1) for i in range(m)] + [(1, 1)]
        tab.append(r)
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

    y_q = [(0, 1)] * n
    D = 1
    for i in range(m):
        b = basis[i]
        if b < n:
            val = tab[i][tot_cols]
            check(val[0] >= 0 and val[1] > 0, "Negative dual variable")
            y_q[b] = val
            D = (D * val[1]) // gcd_int(D, val[1])
    y_int = [n_j * (D // d_j) for (n_j, d_j) in y_q]
    return D, y_int


def verify_dual_cert_k5_integer(rows, rhs, D, y_int, target_sum_c):
    """Independent 6-line pure-integer primal-dual certificate checker on K_5 (m = 10)."""
    check(D > 0, "Dual denominator must be positive")
    for yj in y_int:
        check(yj >= 0, "Dual weight must be non-negative")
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


def ceil_div(a, b):
    return (a + b - 1) // b


def verify_section_4():
    t0 = time.monotonic_ns()
    print("=== Section 4: Pure-Integer Exact Primal-Dual K_5 LP Closure at F = 6 (ZERO Reversed-Pair Peeling) ===", flush=True)

    F = 6
    edges5 = list(itertools.combinations(range(5), 2))
    e_idx = {e: i for i, e in enumerate(edges5)}
    Phi_j1_6 = [0, 0, 0, 1, 2, 3, 4, 5, 7, 8, 8, 8, 8]
    min_cr_S = [24, 25, 25, 25, 26, 27, 30, 30, 32, 32, 32, 33, 35, 35, 36, 36, 36]

    def build_k5_lp(ws, mode):
        # mode in ("baseline", "tier1_pair22_ge7", "tier2_k344")
        pair_lbs = []
        for i, j in edges5:
            s = ws[i] + ws[j]
            lb = 0  # ZERO Reversed-Pair Peeling needed!
            if s > 0:
                found = 13
                for e in range(13):
                    if Phi_j1_6[e] >= s:
                        found = e
                        break
                if found > lb:
                    lb = found
            if mode == "tier1_pair22_ge7" and ws[i] >= 2 and ws[j] >= 2 and 7 > lb:
                lb = 7
            pair_lbs.append(lb)
        rows = []
        rhs = []
        for ei, lb in enumerate(pair_lbs):
            r = [0] * 10
            r[ei] = 1
            rows.append(r)
            rhs.append(lb)
        for i, j, k in itertools.combinations(range(5), 3):
            a, b, c = ws[i], ws[j], ws[k]
            lb = 12
            if mode == "tier2_k344":
                if a >= 2 and b >= 2 and c >= 2 and 19 > lb:
                    lb = 19
                if a >= 2 and b >= 1 and c >= 1 and 15 > lb:
                    lb = 15
            r = [0] * 10
            r[e_idx[(i, j)]] = 1
            r[e_idx[(i, k)]] = 1
            r[e_idx[(j, k)]] = 1
            rows.append(r)
            rhs.append(lb)
        for S in itertools.combinations(range(5), 4):
            W4 = sum(ws[v] for v in S)
            lb4 = 24
            if W4 > 0:
                h4 = 24 + (W4 - F if W4 > F else 0)
                if h4 > lb4:
                    lb4 = h4
                if W4 <= 16:
                    if min_cr_S[W4] > lb4:
                        lb4 = min_cr_S[W4]
                else:
                    e_u = ceil_div(3 * W4 * W4, 64)
                    if e_u < 17:
                        e_u = 17
                    if 24 + e_u > lb4:
                        lb4 = 24 + e_u
            r = [0] * 10
            for u, v in itertools.combinations(S, 2):
                r[e_idx[(u, v)]] = 1
            rows.append(r)
            rhs.append(lb4)
        rows.append([1] * 10)
        rhs.append(48)
        return pair_lbs, rows, rhs

    # 4A. Confirm baseline survivors (without Tier 0/1/2) are strictly the 3 expected tuples!
    baseline_survs = []
    tuples_total = 0
    for w0 in range(1, 7):
        lo = -3 * w0
        for ws in itertools.combinations_with_replacement(range(w0, lo - 1, -1), 5):
            if ws[0] != w0:
                continue
            W = sum(ws)
            if W <= F:
                continue
            tuples_total += 1
            target_sum_c = 48 + W - F
            pair_lbs, rows, rhs = build_k5_lp(ws, "baseline")
            if sum(pair_lbs) >= target_sum_c or 48 >= target_sum_c:
                continue
            D, y_int = solve_dual_cert_k5_exact(rows, rhs)
            obj_num = sum(rhs[j] * y_int[j] for j in range(len(rhs)))
            if obj_num <= D * (target_sum_c - 1):
                baseline_survs.append(ws)
    expected_survs = [(2, 2, 2, 2, -1), (2, 2, 2, 1, 0), (2, 2, 1, 1, 1)]
    check(
        sorted(baseline_survs) == sorted(expected_survs),
        "Unexpected baseline survivors: " + str(baseline_survs),
    )
    print(
        "  [PASS] 4A Baseline F=6 scan (%d tuples, min_c=0): strictly 3 survivors %s"
        % (tuples_total, str(baseline_survs)),
        flush=True,
    )

    # 4B. Tier 0 closure: w_i <= 1 => W <= 5 < 6 = F => cr(D) >= 92 trivially!
    check(5 * 1 < F, "Tier 0 arithmetic check failed")
    print("  [PASS] 4B Tier 0 orbits (w_i <= 1): W <= 5 < 6 = F => cr(D) >= 93 > 92 trivially", flush=True)

    # 4C. Tier 1 closure (c_{uv} >= 7 on (2,2) pairs) & Tier 2 closure ((2,2,2)>=19 and (2,1,1)>=15):
    total_lp_certs = 0
    for mode, label in (("tier1_pair22_ge7", "4C Tier 1 (c_{2,2}>=7)"), ("tier2_k344", "4D Tier 2 ((2,2,2)>=19 & (2,1,1)>=15)")):
        lp_solved = 0
        for w0 in range(1, 7):
            lo = -3 * w0
            for ws in itertools.combinations_with_replacement(range(w0, lo - 1, -1), 5):
                if ws[0] != w0:
                    continue
                W = sum(ws)
                if W <= F:
                    continue
                target_sum_c = 48 + W - F
                pair_lbs, rows, rhs = build_k5_lp(ws, mode)
                if sum(pair_lbs) >= target_sum_c or 48 >= target_sum_c:
                    continue
                D, y_int = solve_dual_cert_k5_exact(rows, rhs)
                verify_dual_cert_k5_integer(rows, rhs, D, y_int, target_sum_c)
                lp_solved += 1
        total_lp_certs += lp_solved
        print(
            "  [PASS] %s: ALL %d F=6 tuples CLOSED to cr >= 92 (%d exact integer dual LP certs verified)"
            % (label, tuples_total, lp_solved),
            flush=True,
        )

    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        "  [PASS] Section 4 complete: 100%% of F = 6 CLOSED to cr >= 92 (%d exact integer dual LP certs, %d ms)"
        % (total_lp_certs, dt_ms),
        flush=True,
    )
    return total_lp_certs


def main():
    parser = argparse.ArgumentParser(description="Verify unconditional F = 6 closure of cr(K_{4,4,5}) = 92 via lrat-check.")
    parser.add_argument("--jobs", type=int, default=1, help="Parallel worker count for Section 3 (default 1).")
    parser.add_argument("--w1", type=str, default="4,6,8,10", help="Comma-separated w1 weights to verify in Sec 3.")
    parser.add_argument("--skip-sec3", action="store_true", help="Skip Section 3 LRAT run (verify Secs 1, 2, 4 only).")
    args = parser.parse_args()

    t_all = time.monotonic_ns()
    verify_section_1()
    orbits_by_w = verify_section_2()
    total_lrat = 0
    total_bytes = 0
    w1_list = []
    if not args.skip_sec3:
        cad = rcc.find_cadical()
        lrat_bin = rcc.find_lrat_check()
        check(cad is not None and lrat_bin is not None, "cadical or lrat-check binary not found")
        w1_list = [int(tok.strip()) for tok in args.w1.split(",") if tok.strip()]
        check(len(w1_list) > 0, "Empty --w1 list is not allowed")
        check(len(w1_list) == len(set(w1_list)), "Duplicate entries in --w1 list")
        for w1 in w1_list:
            check(w1 in (4, 6, 8, 10), "Invalid w1 value: " + str(w1))
        total_lrat, total_bytes = verify_section_3(orbits_by_w, w1_list, args.jobs, cad, lrat_bin)
    lp_certs = verify_section_4()
    dt_ms = (time.monotonic_ns() - t_all) // 1_000_000
    print("", flush=True)
    is_full = (not args.skip_sec3) and (set(w1_list) == {4, 6, 8, 10})
    if is_full:
        print(
            "ALL SECTIONS PASSED 100%%! F = 6 CLOSURE OF cr(K_{4,4,5}) = 92 = H(4,4,5) UNCONDITIONALLY VERIFIED (%d LRAT proofs, %d KB LRAT, %d exact integer dual LP certs, %d ms)"
            % (total_lrat, total_bytes // 1024, lp_certs, dt_ms),
            flush=True,
        )
    else:
        mode = "skip-sec3" if args.skip_sec3 else ("subset w1=" + str(w1_list))
        print(
            "PARTIAL CHECK PASSED (%s; NOT a full unconditional F=6 closure) (%d LRAT proofs, %d KB LRAT, %d exact integer dual LP certs, %d ms)"
            % (mode, total_lrat, total_bytes // 1024, lp_certs, dt_ms),
            flush=True,
        )


if __name__ == "__main__":
    main()
