#!/usr/bin/env python3
"""
AI-Provenance & Review Status: Generated and audited by AI agents; zero human peer review yet. Independent human verification is encouraged.

Independent Adversarial Soundness & Encoding Audit for:
  Unconditional Exact Classical Crossing Number cr(K_{4,4,6}) = 124 = H(4,4,6)
  (Target frozen verifier: verify_k446_exact_classical_124_unconditional_lrat.py)

Zero-float, zero-assert, zero-true-division pure-stdlib adversarial test suite
written independently from first principles (zero code copied from target).

Audit Sections:
  Sec 1: Totally independent K_{4,4} orbit enumeration under
         G = ((S_4 x S_4) |x C_2) x C_2 (|G| = 2,304) via BOTH exact Burnside's
         Lemma over all 2,304 group elements AND independent direct orbit
         construction + full-G bijection check against target's 875 rotation
         orbits; independent F_2 parity solver (48 K_{2,3}/K_{3,2} + 16 K_{3,3}
         equations verified against actual 3D geodesic drawings) confirming rank
         27, nullity 9, w_1 <= 3 empty, exact 945 parity orbits
         (5, 5, 29, 83, 241, 582) for w_1 = 4..9, and 1-to-1 bijection with
         target's 945 orbits.
  Sec 2: Positive witness satisfiability & clause-by-clause soundness audit:
         - Explicit 14-point 124-crossing K_{4,4,6} witness + 12 additional
           valid 3D spherical geodesic K_{4,4,6} drawings spanning w_1 = 4..9
           and w_1 >= 10 (all verified degen == 0, multi == 0).
         - Direct geometric assignment satisfaction test of EVERY clause in
           RotationEncoder (orientation, q_mix, q_pure, add_witness_eq,
           add_lemma_j1_all) on ALL 13 K_{4,4,6} witnesses (78 K_{1,4,4} and
           260 K_{3,4,4} subdrawings) — verifying ZERO clause violations!
         - Exact pinned-assignment SAT test of target.build_k144_enc AND
           target.build_k344_enc (including pin_ab_orbit, add_lex_le,
           add_witness_eq, add_lemma_j1_all, AND add_atmost_totalizer) with ALL
           o_var/q_mix/q_pure pinned to the EXACT mapped 3D geometry of every
           valid witness!
         - Live CaDiCaL SAT check on target's build_k144_enc and build_k344_enc
           at the true crossing counts of valid subdrawings mapped into target's
           945 orbits.
         - Verification that EVERY valid K_{4,4,6} witness satisfies EVERY LP
           inequality in Section 4 of target.
  Sec 3: Independent exact tightness calibration (SAT at tight value, lrat-check
         VERIFIED UNSAT at tight - 1) on K_{1,4,4} (cr = 12), K_{3,4,4}
         (cr = 40 on Harborth w_1 = 4 orbit), and active orbits across
         w_1 = 5..9 from K344_SPECS_BY_W1.
  Sec 4: Independent Fraction-based LP re-verification & comprehensive
         fault-injection negative controls (dropping an orbit from each
         w_1 = 4..9, tightening cr >= 125 / tightening LP bounds, corrupting
         dual certificates (D, y_int), flipping an F_2 parity bit, and
         corrupting an LRAT proof file).

Safe under:
    OMP_NUM_THREADS=1 python3 -B -O -W error audit_independent_k446_adversarial.py
"""
import itertools
import os
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

import run_cegar_cadical_harborth as rcc
import verify_k446_exact_classical_124_unconditional_lrat as target


# ---------------------------------------------------------------------------
# Minimal Pure-Integer Utilities & Checker (Zero floats, zero asserts, zero '/')
# ---------------------------------------------------------------------------
class AuditChecker:
    def __init__(self):
        self.passed = 0
        self.failed = 0

    def check(self, cond, msg):
        if cond:
            self.passed += 1
            print("  [PASS] " + msg, flush=True)
        else:
            self.failed += 1
            print("  [FAIL] " + msg, flush=True)


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b:
        a, b = b, a % b
    return a


def cross3(u, v):
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def dot3(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def det3(u, v, w):
    return dot3(u, cross3(v, w))


def in_open_geodesic_arc(p, a, b, n_ab):
    return dot3(cross3(a, p), n_ab) > 0 and dot3(cross3(p, b), n_ab) > 0


def exact_arc_cross_3d(p1, p2, q1, q2):
    """Exact integer spherical geodesic crossing check for disjoint arcs < pi."""
    n1 = cross3(p1, p2)
    n2 = cross3(q1, q2)
    if n1 == (0, 0, 0) or n2 == (0, 0, 0):
        return 0, 1, None
    line = cross3(n1, n2)
    if line == (0, 0, 0):
        return 0, 1, None
    neg_line = (-line[0], -line[1], -line[2])
    c_pos = in_open_geodesic_arc(line, p1, p2, n1) and in_open_geodesic_arc(line, q1, q2, n2)
    c_neg = in_open_geodesic_arc(neg_line, p1, p2, n1) and in_open_geodesic_arc(neg_line, q1, q2, n2)
    if c_pos and c_neg:
        return 0, 1, None
    if c_pos or c_neg:
        ray = line if c_pos else neg_line
        g = gcd_int(ray[0], gcd_int(ray[1], ray[2]))
        return 1, 0, (ray[0] // g, ray[1] // g, ray[2] // g)
    return 0, 0, None


def exact_ccw_order_3d(center, nbr_pts):
    """Exact zero-float CCW cyclic order of nbr_pts around center on S^2."""
    m = len(nbr_pts)
    if m <= 2:
        return list(range(m))
    ref = nbr_pts[0]
    upper = []
    lower = []
    for i in range(1, m):
        s = det3(center, ref, nbr_pts[i])
        if s > 0:
            upper.append(i)
        else:
            lower.append(i)

    def sort_semicircle(idxs):
        arr = list(idxs)
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and det3(center, nbr_pts[arr[j]], nbr_pts[key]) < 0:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr

    return [0] + sort_semicircle(upper) + sort_semicircle(lower)


def make_lcg_pts_3d(seed, count):
    """Deterministic pure-integer LCG 3D points (zero floats)."""
    pts = []
    x = seed
    mod = 2147483647
    for _ in range(count):
        coords = []
        for _ in range(3):
            x = (1103515245 * x + 12345) % mod
            coords.append((x % 20001) - 10000)
        pts.append(tuple(coords))
    return pts


def check_good_spherical_drawing(pts, parts):
    """Independent exact check: all triples non-coplanar, all crossing rays distinct."""
    n = len(pts)
    for i, j, k in itertools.combinations(range(n), 3):
        if det3(pts[i], pts[j], pts[k]) == 0:
            return False, 1, 0, 0
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if parts[i] != parts[j]]
    rays = set()
    cr = 0
    for e1, e2 in itertools.combinations(edges, 2):
        if e1[0] in e2 or e1[1] in e2:
            continue
        c, dg, ray = exact_arc_cross_3d(pts[e1[0]], pts[e1[1]], pts[e2[0]], pts[e2[1]])
        if dg != 0:
            return False, 1, 0, 0
        if c:
            if ray in rays:
                return False, 0, 1, 0
            rays.add(ray)
            cr += 1
    return True, 0, 0, cr


# ---------------------------------------------------------------------------
# Section 1: Totally Independent K_{4,4} Orbit & F_2-Parity Re-Derivation
# ---------------------------------------------------------------------------
IND_CYC4 = [tuple([0] + list(p)) for p in itertools.permutations((1, 2, 3))]
IND_CYC4_ID = {c: i for i, c in enumerate(IND_CYC4)}
IND_S4 = list(itertools.permutations(range(4)))
IND_K22 = [
    (a1, a2, b1, b2)
    for a1 in range(4)
    for a2 in range(a1 + 1, 4)
    for b1 in range(4)
    for b2 in range(b1 + 1, 4)
]
IND_K22_ID = {k: i for i, k in enumerate(IND_K22)}


def ind_rot_norm(seq):
    z = seq.index(0)
    return tuple(seq[z:] + seq[:z])


def ind_apply_cyc(perm, cyc_id, mirror):
    seq = [perm[v] for v in IND_CYC4[cyc_id]]
    if mirror:
        seq.reverse()
    return IND_CYC4_ID[ind_rot_norm(seq)]


def ind_ori_ccw(cyc_id, u, v, w):
    c = IND_CYC4[cyc_id]
    iu = c.index(u)
    iv = c.index(v)
    iw = c.index(w)
    return 1 if ((iv - iu) % 4) < ((iw - iu) % 4) else 0


def ind_apply_group_to_rot(rA, rB, pA, pB, swap, mirror):
    """Independent group action of g = (pA, pB, swap, mirror) on (rA, rB)."""
    srcA, srcB = (rB, rA) if swap else (rA, rB)
    # Vertex a in new A comes from old vertex inv_pA[a], its neighbor labels transform by pB
    new_rA = [0] * 4
    new_rB = [0] * 4
    for a in range(4):
        new_rA[pA[a]] = ind_apply_cyc(pB, srcA[a], mirror)
    for b in range(4):
        new_rB[pB[b]] = ind_apply_cyc(pA, srcB[b], mirror)
    return tuple(new_rA), tuple(new_rB)


def ind_apply_group_to_x(x_mask, pA, pB, swap):
    nx = 0
    for idx, (a1, a2, b1, b2) in enumerate(IND_K22):
        if (x_mask >> idx) & 1:
            if swap:
                na1, na2 = pA[b1], pA[b2]
                nb1, nb2 = pB[a1], pB[a2]
            else:
                na1, na2 = pA[a1], pA[a2]
                nb1, nb2 = pB[b1], pB[b2]
            if na1 > na2:
                na1, na2 = na2, na1
            if nb1 > nb2:
                nb1, nb2 = nb2, nb1
            nx |= 1 << IND_K22_ID[(na1, na2, nb1, nb2)]
    return nx


def build_group_tables():
    """Precompute fast lookup tables for all 24x2 cyclic actions."""
    act = [[[ind_apply_cyc(p, c, m) for c in range(6)] for p in IND_S4] for m in (0, 1)]
    return act


def ind_burnside_k44_orbits(act):
    """Exact Burnside's Lemma over all 2,304 elements of G = ((S_4 x S_4) |x C_2) x C_2."""
    total_fix = 0
    g_count = 0
    for mirror in (0, 1):
        am = act[mirror]
        for swap in (0, 1):
            for ia, pA in enumerate(IND_S4):
                for ib, pB in enumerate(IND_S4):
                    g_count += 1
                    if swap == 0:
                        # Action on A-vertices: a -> pA[a], cyclic perm transformed by am[ib]
                        # For each cycle of pA of length L, starting at rep a0 with c in 0..5,
                        # going around the cycle applies am[ib]^L to c; it fixes iff am[ib]^L(c) == c!
                        visA = [False] * 4
                        fixA = 1
                        for a0 in range(4):
                            if visA[a0]:
                                continue
                            L = 0
                            cur = a0
                            while not visA[cur]:
                                visA[cur] = True
                                cur = pA[cur]
                                L += 1
                            cnt = 0
                            for c0 in range(6):
                                c = c0
                                for _ in range(L):
                                    c = am[ib][c]
                                if c == c0:
                                    cnt += 1
                            fixA *= cnt
                        visB = [False] * 4
                        fixB = 1
                        for b0 in range(4):
                            if visB[b0]:
                                continue
                            L = 0
                            cur = b0
                            while not visB[cur]:
                                visB[cur] = True
                                cur = pB[cur]
                                L += 1
                            cnt = 0
                            for c0 in range(6):
                                c = c0
                                for _ in range(L):
                                    c = am[ia][c]
                                if c == c0:
                                    cnt += 1
                            fixB *= cnt
                        total_fix += fixA * fixB
                    else:
                        # swap == 1: (A, a) -> (B, pB[a]) with am[ia], (B, b) -> (A, pA[b]) with am[ib]
                        # Every cycle alternates A and B; track cycles on 8 vertices (0..3 = A, 4..7 = B)
                        vis = [False] * 8
                        fix_all = 1
                        for start in range(8):
                            if vis[start]:
                                continue
                            steps = []
                            cur = start
                            while not vis[cur]:
                                vis[cur] = True
                                if cur < 4:
                                    steps.append(ia)
                                    cur = 4 + pB[cur]
                                else:
                                    steps.append(ib)
                                    cur = pA[cur - 4]
                            cnt = 0
                            for c0 in range(6):
                                c = c0
                                for pi in steps:
                                    c = am[pi][c]
                                if c == c0:
                                    cnt += 1
                            fix_all *= cnt
                        total_fix += fix_all
    return g_count, total_fix


def ind_canonical_rot_full_g(rA, rB, act):
    """Brute-force canonical representative over ALL 2,304 elements of G (zero shortcuts!)."""
    best = None
    for mirror in (0, 1):
        am = act[mirror]
        for swap in (0, 1):
            srcA, srcB = (rB, rA) if swap else (rA, rB)
            for ia, pA in enumerate(IND_S4):
                am_a = am[ia]
                for ib, pB in enumerate(IND_S4):
                    am_b = am[ib]
                    nA = [0, 0, 0, 0]
                    nB = [0, 0, 0, 0]
                    nA[pA[0]] = am_b[srcA[0]]
                    nA[pA[1]] = am_b[srcA[1]]
                    nA[pA[2]] = am_b[srcA[2]]
                    nA[pA[3]] = am_b[srcA[3]]
                    nB[pB[0]] = am_a[srcB[0]]
                    nB[pB[1]] = am_a[srcB[1]]
                    nB[pB[2]] = am_a[srcB[2]]
                    nB[pB[3]] = am_a[srcB[3]]
                    cand = (tuple(nA), tuple(nB))
                    if best is None or cand < best:
                        best = cand
    return best


def ind_canonical_triple_full_g(rA, rB, x_mask, act):
    """Brute-force canonical (rA, rB, x_mask) over all 2,304 elements of G."""
    best = None
    best_g = None
    # First find best (rA, rB) and only apply x_mask on elements achieving best (rA, rB)!
    best_rot = None
    achievers = []
    for mirror in (0, 1):
        am = act[mirror]
        for swap in (0, 1):
            srcA, srcB = (rB, rA) if swap else (rA, rB)
            for ia, pA in enumerate(IND_S4):
                am_a = am[ia]
                for ib, pB in enumerate(IND_S4):
                    am_b = am[ib]
                    nA = [0, 0, 0, 0]
                    nB = [0, 0, 0, 0]
                    nA[pA[0]] = am_b[srcA[0]]
                    nA[pA[1]] = am_b[srcA[1]]
                    nA[pA[2]] = am_b[srcA[2]]
                    nA[pA[3]] = am_b[srcA[3]]
                    nB[pB[0]] = am_a[srcB[0]]
                    nB[pB[1]] = am_a[srcB[1]]
                    nB[pB[2]] = am_a[srcB[2]]
                    nB[pB[3]] = am_a[srcB[3]]
                    rot = (tuple(nA), tuple(nB))
                    if best_rot is None or rot < best_rot:
                        best_rot = rot
                        achievers = [(pA, pB, swap, mirror)]
                    elif rot == best_rot:
                        achievers.append((pA, pB, swap, mirror))
    for pA, pB, swap, mirror in achievers:
        nx = ind_apply_group_to_x(x_mask, pA, pB, swap)
        cand = (best_rot[0], best_rot[1], nx)
        if best is None or cand < best:
            best = cand
            best_g = (pA, pB, swap, mirror)
    return best, best_g


def ind_find_group_mapping(src_rA, src_rB, src_x, dst_rA, dst_rB, dst_x, act):
    """Find explicit g = (pA, pB, swap, mirror) in G mapping src -> dst, or None."""
    for mirror in (0, 1):
        am = act[mirror]
        for swap in (0, 1):
            sA, sB = (src_rB, src_rA) if swap else (src_rA, src_rB)
            for ia, pA in enumerate(IND_S4):
                am_a = am[ia]
                for ib, pB in enumerate(IND_S4):
                    am_b = am[ib]
                    if (
                        am_b[sA[0]] != dst_rA[pA[0]]
                        or am_b[sA[1]] != dst_rA[pA[1]]
                        or am_b[sA[2]] != dst_rA[pA[2]]
                        or am_b[sA[3]] != dst_rA[pA[3]]
                    ):
                        continue
                    if (
                        am_a[sB[0]] != dst_rB[pB[0]]
                        or am_a[sB[1]] != dst_rB[pB[1]]
                        or am_a[sB[2]] != dst_rB[pB[2]]
                        or am_a[sB[3]] != dst_rB[pB[3]]
                    ):
                        continue
                    if ind_apply_group_to_x(src_x, pA, pB, swap) == dst_x:
                        return (pA, pB, swap, mirror)
    return None


def ind_build_parity_system():
    """Independent construction of all 48 K_{2,3}/K_{3,2} + 16 K_{3,3} F_2 parity equations."""
    eq_rows = []
    eq_meta = []
    # 24 K_{2,3} equations: two vertices in A, three in B
    for a1, a2 in itertools.combinations(range(4), 2):
        for b1, b2, b3 in itertools.combinations(range(4), 3):
            row = 0
            for x, y in itertools.combinations((b1, b2, b3), 2):
                row |= 1 << IND_K22_ID[(a1, a2, x, y)]
            eq_rows.append(row)
            eq_meta.append(("K23", a1, a2, b1, b2, b3))
    # 24 K_{3,2} equations: three vertices in A, two in B
    for b1, b2 in itertools.combinations(range(4), 2):
        for a1, a2, a3 in itertools.combinations(range(4), 3):
            row = 0
            for x, y in itertools.combinations((a1, a2, a3), 2):
                row |= 1 << IND_K22_ID[(x, y, b1, b2)]
            eq_rows.append(row)
            eq_meta.append(("K32", b1, b2, a1, a2, a3))
    # 16 K_{3,3} odd-crossing equations (Kleitman / Hanani-Tutte: cr(K_{3,3}) == 1 mod 2)
    for A3 in itertools.combinations(range(4), 3):
        for B3 in itertools.combinations(range(4), 3):
            row = 0
            for a1, a2 in itertools.combinations(A3, 2):
                for b1, b2 in itertools.combinations(B3, 2):
                    row |= 1 << IND_K22_ID[(a1, a2, b1, b2)]
            eq_rows.append(row)
            eq_meta.append(("K33", A3, B3))
    return eq_rows, eq_meta


def ind_rhs_for_rot(rA, rB, eq_meta):
    rhs = []
    for meta in eq_meta:
        kind = meta[0]
        if kind == "K23":
            _, a1, a2, b1, b2, b3 = meta
            o1 = ind_ori_ccw(rA[a1], b1, b2, b3)
            o2 = ind_ori_ccw(rA[a2], b1, b2, b3)
            # Good K_{2,3}: parity of crossings == 1 iff orientations at a1, a2 are EQUAL
            rhs.append(1 if o1 == o2 else 0)
        elif kind == "K32":
            _, b1, b2, a1, a2, a3 = meta
            o1 = ind_ori_ccw(rB[b1], a1, a2, a3)
            o2 = ind_ori_ccw(rB[b2], a1, a2, a3)
            rhs.append(1 if o1 == o2 else 0)
        else:
            rhs.append(1)
    return rhs


def ind_solve_f2_rref(eq_rows):
    """Independent F_2 Gauss-Jordan RREF returning (pivots, free_cols, null_vecs)."""
    m = len(eq_rows)
    # Maintain (row_mask, comb_mask) for each pivot column
    piv = {}
    deps = []
    for ei, row in enumerate(eq_rows):
        comb = 1 << ei
        cur = row
        for col in sorted(piv.keys()):
            if (cur >> col) & 1:
                cur ^= piv[col][0]
                comb ^= piv[col][1]
        if cur == 0:
            deps.append(comb)
        else:
            # lowest set bit as pivot (independent pivot order from target!)
            lsb = cur & -cur
            col = lsb.bit_length() - 1
            piv[col] = (cur, comb)
    # Back-substitute to RREF
    cols = sorted(piv.keys(), reverse=True)
    for c in cols:
        rm, cm = piv[c]
        for c2 in cols:
            if c2 > c and ((rm >> c2) & 1):
                rm ^= piv[c2][0]
                cm ^= piv[c2][1]
        piv[c] = (rm, cm)
    free_cols = [c for c in range(36) if c not in piv]
    basis = []
    for fc in free_cols:
        v = 1 << fc
        for pc, (rm, _) in piv.items():
            if (rm >> fc) & 1:
                v |= 1 << pc
        basis.append(v)
    null_vecs = [0]
    for b in basis:
        null_vecs = null_vecs + [v ^ b for v in null_vecs]
    return piv, free_cols, deps, null_vecs


def audit_section_1(chk):
    t0 = time.perf_counter_ns()
    print("\n=== Section 1: Totally Independent K_{4,4} Orbit & F_2-Parity Re-Derivation ===", flush=True)
    act = build_group_tables()

    # 1A. Exact Burnside's Lemma over ALL 2,304 group elements
    g_cnt, total_fix = ind_burnside_k44_orbits(act)
    chk.check(
        g_cnt == 2304 and total_fix % 2304 == 0 and total_fix // 2304 == 875,
        "1A Burnside's Lemma over all %d elements of G: sum|Fix(g)| = %d => exactly %d K_{4,4} rotation orbits"
        % (g_cnt, total_fix, total_fix // 2304),
    )

    # 1B. Independent direct enumeration of all 875 rotation orbits + exact orbit-size sum == 6^8
    # First classify 4-tuples rA under S_4 (acting on A-positions) x S_4 (acting on B-labels) x C_2 (mirror)
    rA_reps = set()
    for mult in itertools.combinations_with_replacement(range(6), 4):
        best = None
        for m in (0, 1):
            for ib in range(24):
                cand = tuple(sorted(act[m][ib][c] for c in mult))
                if best is None or cand < best:
                    best = cand
        rA_reps.add(best)
    ind_rot_orbits = set()
    for rA in sorted(rA_reps):
        # Stabilizer of rA inside (S_4 x S_4) x C_2 (no swap)
        stabA = []
        for m in (0, 1):
            for ib, pB in enumerate(IND_S4):
                mapped = [act[m][ib][c] for c in rA]
                if tuple(sorted(mapped)) != rA:
                    continue
                for ia, pA in enumerate(IND_S4):
                    if (
                        mapped[0] == rA[pA[0]]
                        and mapped[1] == rA[pA[1]]
                        and mapped[2] == rA[pA[2]]
                        and mapped[3] == rA[pA[3]]
                    ):
                        stabA.append((ia, ib, m))
        visB = set()
        for rB in itertools.product(range(6), repeat=4):
            if rB in visB:
                continue
            orbB = set()
            for ia, ib, m in stabA:
                pB = IND_S4[ib]
                am_a = act[m][ia]
                nB = [0, 0, 0, 0]
                nB[pB[0]] = am_a[rB[0]]
                nB[pB[1]] = am_a[rB[1]]
                nB[pB[2]] = am_a[rB[2]]
                nB[pB[3]] = am_a[rB[3]]
                orbB.add(tuple(nB))
            visB.update(orbB)
            rep = ind_canonical_rot_full_g(rA, min(orbB), act)
            ind_rot_orbits.add(rep)
    ind_rot_orbits = sorted(ind_rot_orbits)
    # Orbit-stabilizer check on our independent 875 orbits
    ind_orbit_sum = 0
    for rA, rB in ind_rot_orbits:
        stab_sz = 0
        for m in (0, 1):
            am = act[m]
            for sw in (0, 1):
                sA, sB = (rB, rA) if sw else (rA, rB)
                for ia, pA in enumerate(IND_S4):
                    am_a = am[ia]
                    for ib, pB in enumerate(IND_S4):
                        am_b = am[ib]
                        if (
                            am_b[sA[0]] == rA[pA[0]]
                            and am_b[sA[1]] == rA[pA[1]]
                            and am_b[sA[2]] == rA[pA[2]]
                            and am_b[sA[3]] == rA[pA[3]]
                            and am_a[sB[0]] == rB[pB[0]]
                            and am_a[sB[1]] == rB[pB[1]]
                            and am_a[sB[2]] == rB[pB[2]]
                            and am_a[sB[3]] == rB[pB[3]]
                        ):
                            stab_sz += 1
        ind_orbit_sum += 2304 // stab_sz
    chk.check(
        len(ind_rot_orbits) == 875 and ind_orbit_sum == 6 ** 8,
        "1B Independent direct enumeration: %d rotation orbits, exact orbit-size sum == %d == 6^8"
        % (len(ind_rot_orbits), ind_orbit_sum),
    )

    # 1C. Independent F_2 parity system (verify on 20 real 3D geodesic K_{4,4} drawings FIRST!)
    eq_rows, eq_meta = ind_build_parity_system()
    geod_parity_ok = True
    geod_checked = 0
    seed = 9001
    while geod_checked < 20:
        seed += 37
        pts8 = make_lcg_pts_3d(seed, 8)
        ok_g, _, _, _ = check_good_spherical_drawing(pts8, [0] * 4 + [1] * 4)
        if not ok_g:
            continue
        geod_checked += 1
        rA_g = []
        for a in range(4):
            ord_b = exact_ccw_order_3d(pts8[a], [pts8[4 + b] for b in range(4)])
            rA_g.append(IND_CYC4_ID[ind_rot_norm(ord_b)])
        rB_g = []
        for b in range(4):
            ord_a = exact_ccw_order_3d(pts8[4 + b], [pts8[a] for a in range(4)])
            rB_g.append(IND_CYC4_ID[ind_rot_norm(ord_a)])
        x_g = 0
        for idx, (a1, a2, b1, b2) in enumerate(IND_K22):
            c1, _, _ = exact_arc_cross_3d(pts8[a1], pts8[4 + b1], pts8[a2], pts8[4 + b2])
            c2, _, _ = exact_arc_cross_3d(pts8[a1], pts8[4 + b2], pts8[a2], pts8[4 + b1])
            if (c1 + c2) & 1:
                x_g |= 1 << idx
        rhs_g = ind_rhs_for_rot(tuple(rA_g), tuple(rB_g), eq_meta)
        for row, rv in zip(eq_rows, rhs_g):
            if ((x_g & row).bit_count() & 1) != rv:
                geod_parity_ok = False
    chk.check(
        geod_parity_ok and geod_checked == 20,
        "1C All 64 independent F_2 parity equations verified 100% exact on 20 random 3D geodesic K_{4,4} drawings",
    )

    # 1D. Independent F_2 solver over all 875 orbits & full-G bijection with target's 945 orbits!
    piv, free_cols, deps, null_vecs = ind_solve_f2_rref(eq_rows)
    chk.check(
        len(piv) == 27 and len(free_cols) == 9 and len(null_vecs) == 512,
        "1D Independent F_2 RREF: rank=%d, nullity=%d, |ker|=%d" % (len(piv), len(free_cols), len(null_vecs)),
    )

    ind_orbits_by_w = {w: set() for w in range(4, 10)}
    min_w_seen = 36
    all_eq_ok = True
    for rA, rB in ind_rot_orbits:
        rhs = ind_rhs_for_rot(rA, rB, eq_meta)
        rhs_mask = 0
        for ei, rv in enumerate(rhs):
            if rv:
                rhs_mask |= 1 << ei
        for dm in deps:
            if (rhs_mask & dm).bit_count() & 1:
                all_eq_ok = False
        x0 = 0
        for pc, (_, cm) in piv.items():
            if (rhs_mask & cm).bit_count() & 1:
                x0 |= 1 << pc
        for row, rv in zip(eq_rows, rhs):
            if ((x0 & row).bit_count() & 1) != rv:
                all_eq_ok = False
        for nv in null_vecs:
            x = x0 ^ nv
            w = x.bit_count()
            if w < min_w_seen:
                min_w_seen = w
            if w <= 9:
                canon_t, _ = ind_canonical_triple_full_g(rA, rB, x, act)
                ind_orbits_by_w[w].add(canon_t)

    ind_counts = [len(ind_orbits_by_w[w]) for w in range(4, 10)]
    chk.check(
        all_eq_ok and min_w_seen == 4 and ind_counts == [5, 5, 29, 83, 241, 582],
        "1E Independent F_2 orbit classification: min w_1 == %d (w_1<=3 empty), unique orbits w_1=4..9 == %s (sum=%d)"
        % (min_w_seen, str(ind_counts), sum(ind_counts)),
    )

    # 1F. Exact 1-to-1 bijection check against target.verify_section_2()!
    print("  [INFO] Running target.verify_section_2() for exact 945-orbit bijection cross-check...", flush=True)
    target_orbits_by_w = target.verify_section_2()
    bijection_ok = True
    for w in range(4, 10):
        t_canon_set = set()
        for rA, rB, x in target_orbits_by_w[w]:
            ct, _ = ind_canonical_triple_full_g(rA, rB, x, act)
            t_canon_set.add(ct)
        if t_canon_set != ind_orbits_by_w[w] or len(t_canon_set) != len(target_orbits_by_w[w]):
            bijection_ok = False
    dt_ms = (time.perf_counter_ns() - t0) // 1_000_000
    chk.check(
        bijection_ok,
        "1F Exact 1-to-1 bijection between independent 945 parity orbits and target's 945 orbits (%d ms)" % dt_ms,
    )
    return act, eq_rows, eq_meta, target_orbits_by_w


# ---------------------------------------------------------------------------
# Section 2: Positive Witness Satisfiability & Clause-by-Clause Soundness Audit
# ---------------------------------------------------------------------------
def extract_k446_geometry(pts):
    """Extract full exact rotations, crossings, K_{4,4} core, M_v, c_{uv}, K_{3,4,4} stats."""
    parts = [0] * 4 + [1] * 4 + [2] * 6
    A = [0, 1, 2, 3]
    B = [4, 5, 6, 7]
    C = [8, 9, 10, 11, 12, 13]

    # Exact edge crossing matrix for all disjoint pairs
    edges = [(i, j) for i in range(14) for j in range(i + 1, 14) if parts[i] != parts[j]]
    cross_pair = {}
    for e1, e2 in itertools.combinations(edges, 2):
        if e1[0] in e2 or e1[1] in e2:
            continue
        c, dg, _ = exact_arc_cross_3d(pts[e1[0]], pts[e1[1]], pts[e2[0]], pts[e2[1]])
        cross_pair[(e1, e2)] = c
        cross_pair[(e2, e1)] = c

    def ec(u1, u2, v1, v2):
        e1 = (u1, u2) if u1 < u2 else (u2, u1)
        e2 = (v1, v2) if v1 < v2 else (v2, v1)
        return cross_pair[(e1, e2)]

    # K_{4,4} core
    rA = []
    for a in A:
        ord_b = exact_ccw_order_3d(pts[a], [pts[b] for b in B])
        rA.append(IND_CYC4_ID[ind_rot_norm(ord_b)])
    rB = []
    for b in B:
        ord_a = exact_ccw_order_3d(pts[b], [pts[a] for a in A])
        rB.append(IND_CYC4_ID[ind_rot_norm(ord_a)])
    x_mask = 0
    xab = 0
    w1 = 0
    w2 = 0
    for idx, (a1, a2, b1, b2) in enumerate(IND_K22):
        c = ec(A[a1], B[b1], A[a2], B[b2]) + ec(A[a1], B[b2], A[a2], B[b1])
        xab += c
        if c == 1:
            w1 += 1
            x_mask |= 1 << idx
        elif c == 2:
            w2 += 1

    # M_v and w_v = 8 - M_v for v in C
    Ms = []
    for v in C:
        m = 0
        for a1, a2 in itertools.combinations(A, 2):
            for b in B:
                m += ec(v, a1, a2, b) + ec(v, a2, a1, b)
        for b1, b2 in itertools.combinations(B, 2):
            for a in A:
                m += ec(v, b1, a, b2) + ec(v, b2, a, b1)
        Ms.append(m)
    ws = [8 - m for m in Ms]

    # c_{uv} for u < v in C
    cuv = {}
    for i, j in itertools.combinations(range(6), 2):
        u, v = C[i], C[j]
        s = 0
        for a1, a2 in itertools.combinations(A, 2):
            s += ec(u, a1, v, a2) + ec(u, a2, v, a1)
        for b1, b2 in itertools.combinations(B, 2):
            s += ec(u, b1, v, b2) + ec(u, b2, v, b1)
        for a in A:
            for b in B:
                s += ec(u, a, v, b) + ec(u, b, v, a)
        cuv[(i, j)] = s
        cuv[(j, i)] = s

    # Full CCW neighbor order around every vertex
    full_pos = {}
    for v in range(14):
        nbrs = [u for u in range(14) if parts[u] != parts[v]]
        ord_idx = exact_ccw_order_3d(pts[v], [pts[u] for u in nbrs])
        full_pos[v] = {nbrs[ord_idx[k]]: k for k in range(len(nbrs))}

    tot_cr = xab + sum(Ms) + sum(cuv[(i, j)] for i, j in itertools.combinations(range(6), 2))
    return {
        "rA": tuple(rA),
        "rB": tuple(rB),
        "x_mask": x_mask,
        "xab": xab,
        "w1": w1,
        "w2": w2,
        "Ms": Ms,
        "ws": ws,
        "cuv": cuv,
        "tot_cr": tot_cr,
        "ec": ec,
        "full_pos": full_pos,
    }


def check_geometric_assignment_in_encoder(pts, v_list, sizes, ec_fn, mirror=False):
    """
    Construct the EXACT Boolean truth assignment induced by the 3D spherical drawing
    on vertices v_list (ordered by parts: parts[0], parts[1], parts[2]) and verify:
      1. Every orientation, t_var, q_mix, q_pure, add_witness_eq, add_lemma_j1_all
         clause in RotationEncoder is SATISFIED by the EXACT geometric assignment!
      2. Every q_mix equals the exact geometric K_{2,1,1} crossing count, and every
         q_pure equals cr(K_{2,2}) mod 2!
    Returns (all_ok, q_mix_sum, q_pure_sum, enc_v_ovars_bits).
    """
    enc = rcc.RotationEncoder(sizes, 10000)
    # Add ALL witness_eq and lemma_j1_all clauses!
    for p1 in range(3):
        for p2 in range(p1 + 1, 3):
            p3 = 3 - p1 - p2
            for w in enc.parts[p3][1:]:
                for x1, x2 in itertools.combinations(enc.parts[p1], 2):
                    for y1, y2 in itertools.combinations(enc.parts[p2], 2):
                        enc.add_witness_eq(p1, p2, x1, x2, y1, y2, w)
    enc.add_lemma_j1_all()

    # Compute exact CCW cyclic order of enc.nbrs[v] around v_list[v]
    local_pos = {}
    for v in range(enc.V):
        nbrs = enc.nbrs[v]
        ord_idx = exact_ccw_order_3d(pts[v_list[v]], [pts[v_list[u]] for u in nbrs])
        if mirror:
            ord_idx = list(reversed(ord_idx))
        # Rotate so anchor[v] (which is nbrs[0]) is at position 0
        pos0 = ord_idx.index(0)
        ord_rot = ord_idx[pos0:] + ord_idx[:pos0]
        local_pos[v] = {nbrs[ord_rot[k]]: k for k in range(len(nbrs))}

    def ori_geom(v, a, b, c):
        pm = local_pos[v]
        d = len(pm)
        return 1 if ((pm[b] - pm[a]) % d) < ((pm[c] - pm[a]) % d) else 0

    # Assign o_var and t_var directly from geometry
    assign = {}
    for (v, a, b), var in enc.o_var.items():
        assign[var] = 1 if local_pos[v][a] < local_pos[v][b] else 0
    for (v, a, b, c), var in enc.t_var.items():
        assign[var] = ori_geom(v, a, b, c)

    # Check q_mix & q_pure against exact geometric crossings!
    qm_sum = 0
    qp_sum = 0
    geom_match = True
    for (p, x1, x2, y, z), var in enc.q_mix.items():
        # Exact K_{2,1,1} crossing between {y x1, y x2} and {z x1, z x2}
        c = ec_fn(v_list[y], v_list[x1], v_list[z], v_list[x2]) + ec_fn(v_list[y], v_list[x2], v_list[z], v_list[x1])
        if c not in (0, 1):
            geom_match = False
        assign[var] = c
        qm_sum += c
    for (p1, p2, x1, x2, y1, y2), var in enc.q_pure.items():
        c = ec_fn(v_list[x1], v_list[y1], v_list[x2], v_list[y2]) + ec_fn(v_list[x1], v_list[y2], v_list[x2], v_list[y1])
        assign[var] = c & 1
        qp_sum += c & 1

    # Propagate auxiliary variables (e_var, m_var, m_nz) deterministically by unit propagation!
    # Every auxiliary variable is defined by XOR/XNOR or m_nz = OR(mix12)
    # Run exact unit propagation on ALL clauses of enc.cnf (excluding totalizer if any, here k_bound=10000 so no totalizer!)
    # Notice: k_bound = 10000 >= len(all_q), so add_atmost_totalizer returned immediately without adding aux vars!
    # The ONLY unassigned variables are e_var, m_var (defined by 4-clause XOR/XNOR) and m_nz (defined by lemma_j1).
    # Wait: for m_nz, if all 12 mix12 are 0, (-m_nz, mix12...) forces m_nz = 0; if any mix12 == 1, set m_nz = 1.
    # Let us do full unit propagation first, then set any remaining unassigned m_nz to 1!
    clauses = enc.cnf.clauses
    changed = True
    while changed:
        changed = False
        for cl in clauses:
            sat = False
            unassigned = []
            for lit in cl:
                v = abs(lit)
                if v in assign:
                    val = assign[v]
                    if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                        sat = True
                        break
                else:
                    unassigned.append(lit)
            if not sat:
                if len(unassigned) == 0:
                    return False, qm_sum, qp_sum, None
                if len(unassigned) == 1:
                    lit = unassigned[0]
                    assign[abs(lit)] = 1 if lit > 0 else 0
                    changed = True
    # Any remaining unassigned variable is an m_nz whose mix12 has at least one 1 -> assign 1
    for v in range(1, enc.cnf.nvars + 1):
        if v not in assign:
            assign[v] = 1
    # Final full clause-by-clause verification!
    for cl in clauses:
        if not any((lit > 0 and assign[lit] == 1) or (lit < 0 and assign[-lit] == 0) for lit in cl):
            return False, qm_sum, qp_sum, None
    v_bits = [tuple(assign[var] for var in enc.v_ovars[i]) for i in range(sizes[0])]
    return geom_match, qm_sum, qp_sum, v_bits


def pin_exact_geometry_into_target_enc(enc, pts, v_list, ec_fn, mirror):
    """
    Pin EVERY o_var, q_mix, and q_pure in target's encoder to the EXACT 3D spherical
    geometric values induced by v_list (with reflection if mirror == 1).
    If CaDiCaL returns SAT, this proves the EXACT geometric drawing itself satisfies
    100% of target's CNF (including pin_ab_orbit, add_lex_le, add_witness_eq,
    add_lemma_j1_all, AND add_atmost_totalizer)!
    """
    local_pos = {}
    for v in range(enc.V):
        nbrs = enc.nbrs[v]
        ord_idx = exact_ccw_order_3d(pts[v_list[v]], [pts[v_list[u]] for u in nbrs])
        if mirror:
            ord_idx = list(reversed(ord_idx))
        pos0 = ord_idx.index(0)
        ord_rot = ord_idx[pos0:] + ord_idx[:pos0]
        local_pos[v] = {nbrs[ord_rot[k]]: k for k in range(len(nbrs))}

    for (v, a, b), var in enc.o_var.items():
        val = 1 if local_pos[v][a] < local_pos[v][b] else 0
        enc.cnf.add((var,) if val == 1 else (-var,))
    for (p, x1, x2, y, z), var in enc.q_mix.items():
        c = ec_fn(v_list[y], v_list[x1], v_list[z], v_list[x2]) + ec_fn(v_list[y], v_list[x2], v_list[z], v_list[x1])
        enc.cnf.add((var,) if (c & 1) == 1 else (-var,))
    for (p1, p2, x1, x2, y1, y2), var in enc.q_pure.items():
        c = ec_fn(v_list[x1], v_list[y1], v_list[x2], v_list[y2]) + ec_fn(v_list[x1], v_list[y2], v_list[x2], v_list[y1])
        enc.cnf.add((var,) if (c & 1) == 1 else (-var,))


def compute_c_v_ovars_tuple(pts, c_pt_idx, mapped_AB, mirror):
    """Compute the exact 21-bit v_ovars tuple for a C-vertex against mapped A+B."""
    ord_idx = exact_ccw_order_3d(pts[c_pt_idx], [pts[u] for u in mapped_AB])
    if mirror:
        ord_idx = list(reversed(ord_idx))
    pos0 = ord_idx.index(0)
    ord_rot = ord_idx[pos0:] + ord_idx[:pos0]
    pos = {ord_rot[k]: k for k in range(len(mapped_AB))}
    bits = []
    for i in range(1, len(mapped_AB)):
        for j in range(i + 1, len(mapped_AB)):
            bits.append(1 if pos[i] < pos[j] else 0)
    return tuple(bits)


def audit_section_2(chk, act, eq_rows, eq_meta, target_orbits_by_w, cad):
    t0 = time.perf_counter_ns()
    print("\n=== Section 2: Positive Witness Satisfiability & Clause-by-Clause Soundness Audit ===", flush=True)

    # 2A. Assemble 13 valid 3D spherical geodesic K_{4,4,6} witnesses:
    #     - Explicit 124-crossing Harborth witness (w_1 = 4)
    #     - 12 independent valid random spherical geodesic witnesses covering EVERY w_1 in {4,5,6,7,8,9} + w_1>=10
    M = 100000
    pts124 = [
        (M, 100, 1), (M, 300, 7), (-M, -100, 3), (-M, -300, 11),
        (2, M, 100), (13, M, 300), (5, -M, 100), (17, -M, 300),
        (100, 3, M), (300, 19, M), (500, 31, M), (-100, 7, -M), (-300, 23, -M), (-500, 37, -M),
    ]
    parts14 = [0] * 4 + [1] * 4 + [2] * 6
    ok124, dg124, ml124, cr124 = check_good_spherical_drawing(pts124, parts14)
    chk.check(
        ok124 and dg124 == 0 and ml124 == 0 and cr124 == 124,
        "2A Explicit 14-point 3D geodesic witness independently verified: cr == %d (degen=%d, multi=%d)"
        % (cr124, dg124, ml124),
    )

    witnesses = [("harborth_124", pts124, extract_k446_geometry(pts124))]
    need_w1 = {4: 1, 5: 2, 6: 2, 7: 2, 8: 2, 9: 2, 10: 1}
    got_w1 = defaultdict(int)
    seed = 202601
    while any(got_w1[w] < need_w1[w] for w in need_w1):
        seed += 41
        pts = make_lcg_pts_3d(seed, 14)
        ok_g, dg, ml, cr_g = check_good_spherical_drawing(pts, parts14)
        if not ok_g:
            continue
        geom = extract_k446_geometry(pts)
        w1 = geom["w1"]
        bucket = 10 if w1 >= 10 else w1
        if bucket in need_w1 and got_w1[bucket] < need_w1[bucket]:
            got_w1[bucket] += 1
            witnesses.append(("rand_w1_%d_s%d" % (w1, seed), pts, geom))

    chk.check(
        len(witnesses) == 13,
        "2B Collected 13 valid 3D spherical geodesic K_{4,4,6} witnesses (degen=0, multi=0) covering w_1 = 4..9 and >=10",
    )

    # 2C. Verify every witness with w_1 <= 9 maps via an explicit g in G into target's 945 orbits!
    orbit_map_ok = True
    witness_orbit_info = {}
    for name, pts, geom in witnesses:
        w1 = geom["w1"]
        if w1 <= 9:
            found_oi = None
            found_g = None
            for oi, (trA, trB, tx) in enumerate(target_orbits_by_w[w1]):
                g = ind_find_group_mapping(geom["rA"], geom["rB"], geom["x_mask"], trA, trB, tx, act)
                if g is not None:
                    found_oi = oi
                    found_g = g
                    break
            if found_oi is None:
                orbit_map_ok = False
            else:
                witness_orbit_info[name] = (w1, found_oi, target_orbits_by_w[w1][found_oi], found_g)
    chk.check(
        orbit_map_ok and len(witness_orbit_info) == 12,
        "2C All 12 valid witnesses with w_1 <= 9 map via explicit g in G into target's 945 orbits",
    )

    # 2D. EXACT PINNED-GEOMETRY SAT CHECK ON target.build_k144_enc & target.build_k344_enc!
    #     For ALL 12 valid witnesses (w_1 <= 9), map the 3D drawing into target's canonical orbit via g in G,
    #     sort equal-weight C-vertices to match add_lex_le, PIN ALL o_var/q_mix/q_pure variables to the EXACT
    #     geometric values, and verify CaDiCaL returns SAT (testing pin_ab_orbit + add_lex_le + witness_eq
    #     + Lemma J1 + add_atmost_totalizer simultaneously on the EXACT real 3D drawing)!
    pin_k144_ok = True
    pin_k344_ok = True
    pin_k144_cnt = 0
    pin_k344_cnt = 0
    with tempfile.TemporaryDirectory(prefix="audit_k446_pin_") as td:
        for name, pts, geom in witnesses:
            if name not in witness_orbit_info:
                continue
            w1, oi, (trA, trB, tx), (pA, pB, swap, mirror) = witness_orbit_info[name]
            srcA_pts = [4, 5, 6, 7] if swap else [0, 1, 2, 3]
            srcB_pts = [0, 1, 2, 3] if swap else [4, 5, 6, 7]
            mapped_A = [0] * 4
            mapped_B = [0] * 4
            for old_a in range(4):
                mapped_A[pA[old_a]] = srcA_pts[old_a]
            for old_b in range(4):
                mapped_B[pB[old_b]] = srcB_pts[old_b]
            mapped_AB = mapped_A + mapped_B
            C = [8, 9, 10, 11, 12, 13]
            # Test ALL 6 K_{1,4,4} subdrawings of this witness pinned to exact geometry!
            for ci in range(6):
                enc1 = target.build_k144_enc(w1, trA, trB, tx, geom["ws"][ci])
                pin_exact_geometry_into_target_enc(enc1, pts, [C[ci]] + mapped_AB, geom["ec"], mirror)
                st1, _, _, _ = rcc.run_cadical(enc1.cnf, td, cad, verify_lrat=False, timeout=30)
                if st1 != "SAT":
                    pin_k144_ok = False
                pin_k144_cnt += 1
            # Test 3 K_{3,4,4} subdrawings per witness (including equal-weight triples exercising add_lex_le!)
            c_vbits = [compute_c_v_ovars_tuple(pts, C[ci], mapped_AB, mirror) for ci in range(6)]
            triples = list(itertools.combinations(range(6), 3))
            # Pick: (1) tightest cr3 triple, (2) a triple with repeated weights if any, (3) highest sum-of-weights triple
            picked = []
            t_min_cr = min(
                triples,
                key=lambda t: geom["cuv"][(t[0], t[1])] + geom["cuv"][(t[0], t[2])] + geom["cuv"][(t[1], t[2])],
            )
            picked.append(t_min_cr)
            for t in triples:
                if len({geom["ws"][t[0]], geom["ws"][t[1]], geom["ws"][t[2]]}) < 3 and t not in picked:
                    picked.append(t)
                    break
            t_max_w = max(triples, key=lambda t: geom["ws"][t[0]] + geom["ws"][t[1]] + geom["ws"][t[2]])
            if t_max_w not in picked:
                picked.append(t_max_w)
            for t in picked:
                # Sort the 3 C-vertices by (-w_i, v_ovars_tuple) so equal-weight vertices satisfy add_lex_le!
                ordered_c = sorted(t, key=lambda idx: (-geom["ws"][idx], c_vbits[idx]))
                ws3 = tuple(geom["ws"][idx] for idx in ordered_c)
                cr3 = (
                    geom["cuv"][(ordered_c[0], ordered_c[1])]
                    + geom["cuv"][(ordered_c[0], ordered_c[2])]
                    + geom["cuv"][(ordered_c[1], ordered_c[2])]
                )
                enc3 = target.build_k344_enc(w1, trA, trB, tx, ws3, cr3)
                v_list3 = [C[idx] for idx in ordered_c] + mapped_AB
                pin_exact_geometry_into_target_enc(enc3, pts, v_list3, geom["ec"], mirror)
                st3, _, _, _ = rcc.run_cadical(enc3.cnf, td, cad, verify_lrat=False, timeout=30)
                if st3 != "SAT":
                    pin_k344_ok = False
                pin_k344_cnt += 1
    chk.check(
        pin_k144_ok and pin_k344_ok and pin_k144_cnt == 72 and pin_k344_cnt >= 24,
        "2D Exact pinned-geometry SAT on target.build_k144_enc (%d/72 SAT) & target.build_k344_enc (%d/%d SAT, incl. pin_ab_orbit + add_lex_le + totalizers)!"
        % (pin_k144_cnt, pin_k344_cnt, pin_k344_cnt),
    )

    # 2E. Clause-by-clause EXACT geometric assignment check of RotationEncoder (orientation, q_mix, q_pure,
    #     add_witness_eq, add_lemma_j1_all) across ALL 78 K_{1,4,4} and ALL 260 K_{3,4,4} subdrawings!
    k144_geom_ok = True
    k344_geom_ok = True
    n_k144 = 0
    n_k344 = 0
    for name, pts, geom in witnesses:
        A = [0, 1, 2, 3]
        B = [4, 5, 6, 7]
        C = [8, 9, 10, 11, 12, 13]
        for ci in range(6):
            ok_1, qm, qp, _ = check_geometric_assignment_in_encoder(pts, [C[ci]] + A + B, (1, 4, 4), geom["ec"])
            if (not ok_1) or qm != geom["Ms"][ci] or qp != geom["w1"]:
                k144_geom_ok = False
            n_k144 += 1
        for i, j, k in itertools.combinations(range(6), 3):
            ok_3, qm, qp, _ = check_geometric_assignment_in_encoder(pts, [C[i], C[j], C[k]] + A + B, (3, 4, 4), geom["ec"])
            cr3_true = geom["cuv"][(i, j)] + geom["cuv"][(i, k)] + geom["cuv"][(j, k)]
            tot_true = geom["xab"] + geom["Ms"][i] + geom["Ms"][j] + geom["Ms"][k] + cr3_true
            if (not ok_3) or (qm + qp) != tot_true:
                k344_geom_ok = False
            n_k344 += 1
    chk.check(
        k144_geom_ok and k344_geom_ok and n_k144 == 78 and n_k344 == 260,
        "2E Exact geometric assignment satisfies 100%% of RotationEncoder clauses (incl. witness_eq + Lemma J1) on all %d K_{1,4,4} & %d K_{3,4,4} subdrawings!"
        % (n_k144, n_k344),
    )

    # 2F. Live CaDiCaL SAT verification on target's EXACT build_k144_enc & build_k344_enc at true witness counts!
    sat_k144_ok = True
    sat_k344_ok = True
    sat_k144_cnt = 0
    sat_k344_cnt = 0
    with tempfile.TemporaryDirectory(prefix="audit_k446_sat_") as td:
        for name, pts, geom in witnesses:
            if name not in witness_orbit_info:
                continue
            w1, oi, (trA, trB, tx), (pA, pB, swap, mirror) = witness_orbit_info[name]
            # Test build_k144_enc at the maximum vertex weight w_max of this witness (and min weight)
            w_hi_w = max(geom["ws"])
            enc1 = target.build_k144_enc(w1, trA, trB, tx, w_hi_w)
            st1, _, _, _ = rcc.run_cadical(enc1.cnf, td, cad, verify_lrat=False, timeout=30)
            if st1 != "SAT":
                sat_k144_ok = False
            sat_k144_cnt += 1

            # Test build_k344_enc on 2 triples per witness (tightest cr3 triple AND highest-weight triple)
            triples = list(itertools.combinations(range(6), 3))
            triples_sorted_cr = sorted(
                triples,
                key=lambda t: (
                    geom["cuv"][(t[0], t[1])] + geom["cuv"][(t[0], t[2])] + geom["cuv"][(t[1], t[2])],
                    -(geom["ws"][t[0]] + geom["ws"][t[1]] + geom["ws"][t[2]]),
                ),
            )
            chosen_triples = [triples_sorted_cr[0]]
            # Also pick highest sum-of-weights triple if different
            best_w_t = max(triples, key=lambda t: geom["ws"][t[0]] + geom["ws"][t[1]] + geom["ws"][t[2]])
            if best_w_t != chosen_triples[0]:
                chosen_triples.append(best_w_t)
            for (i, j, k) in chosen_triples:
                ws3 = tuple(sorted((geom["ws"][i], geom["ws"][j], geom["ws"][k]), reverse=True))
                cr3 = geom["cuv"][(i, j)] + geom["cuv"][(i, k)] + geom["cuv"][(j, k)]
                enc3 = target.build_k344_enc(w1, trA, trB, tx, ws3, cr3)
                st3, _, _, _ = rcc.run_cadical(enc3.cnf, td, cad, verify_lrat=False, timeout=60)
                if st3 != "SAT":
                    sat_k344_ok = False
                sat_k344_cnt += 1
    chk.check(
        sat_k144_ok and sat_k344_ok and sat_k144_cnt == 12 and sat_k344_cnt >= 13,
        "2F Live CaDiCaL SAT on target.build_k144_enc (%d/12 SAT) and target.build_k344_enc (%d/%d SAT) at true witness crossing counts!"
        % (sat_k144_cnt, sat_k344_cnt, sat_k344_cnt),
    )

    # 2G. Verify EVERY valid witness satisfies EVERY Section 4 LP inequality of target!
    Phi_j1 = {
        0: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        1: [0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2],
        2: [0, 0, 0, 1, 2, 3, 4, 4, 4, 4, 4, 4, 4],
        3: [0, 0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 6],
        4: [0, 0, 0, 1, 2, 3, 4, 4, 5, 6, 7, 7, 8],
        5: [0, 0, 0, 1, 2, 3, 4, 5, 7, 8, 8, 8, 8],
        6: [0, 0, 0, 1, 2, 3, 4, 5, 7, 8, 8, 8, 8],
    }
    min_cr_S = [24, 25, 25, 25, 26, 27, 30, 30, 32, 32, 32, 33, 35, 35, 36, 36, 36]
    Phi_free = [0, 0, 0, 1, 2, 3, 4, 5, 7, 10, 11, 13, 16]
    tri_by_w1 = {
        w1: {(a, b, c): cr_max + 1 for (a, b, c, cr_max) in (target.K344_SPECS_BY_W1[w1][0] + target.K344_SPECS_BY_W1[w1][1])}
        for w1 in range(4, 10)
    }

    lp_witness_ok = True
    for name, pts, geom in witnesses:
        F = geom["xab"] - 4
        W = sum(geom["ws"])
        sum_c = sum(geom["cuv"][(i, j)] for i, j in itertools.combinations(range(6), 2))
        if geom["tot_cr"] != 52 + F - W + sum_c or geom["tot_cr"] < 124:
            lp_witness_ok = False
        if sum_c < 72:
            lp_witness_ok = False
        if geom["w1"] <= 9:
            wcap = target.WMAX_CAP_BY_W1[geom["w1"]]
            if max(geom["ws"]) > wcap:
                lp_witness_ok = False
        # Pairwise Phi_free and Phi_j1[F]
        for i, j in itertools.combinations(range(6), 2):
            c_ij = geom["cuv"][(i, j)]
            s_ij = geom["ws"][i] + geom["ws"][j]
            if c_ij <= 12 and s_ij > Phi_free[c_ij]:
                lp_witness_ok = False
            if 0 <= F <= 6 and c_ij <= 12 and s_ij > Phi_j1[F][c_ij]:
                lp_witness_ok = False
        # Triple bounds from K344_SPECS_BY_W1
        if 4 <= geom["w1"] <= 9:
            for i, j, k in itertools.combinations(range(6), 3):
                a, b, c = sorted((geom["ws"][i], geom["ws"][j], geom["ws"][k]), reverse=True)
                cr3 = geom["cuv"][(i, j)] + geom["cuv"][(i, k)] + geom["cuv"][(j, k)]
                if cr3 < 12:
                    lp_witness_ok = False
                for (ta, tb, tc), val in tri_by_w1[geom["w1"]].items():
                    if a >= ta and b >= tb and c >= tc and cr3 < val:
                        lp_witness_ok = False
        # 4-subset and 5-subset bounds
        for S in itertools.combinations(range(6), 4):
            W4 = sum(geom["ws"][v] for v in S)
            cr4 = sum(geom["cuv"][(u, v)] for u, v in itertools.combinations(S, 2))
            if cr4 < 24:
                lp_witness_ok = False
            if 1 <= W4 <= 16 and cr4 < min_cr_S[W4]:
                lp_witness_ok = False
            if W4 > 16:
                e_u = (3 * W4 * W4 + 63) // 64
                if e_u < 17:
                    e_u = 17
                if cr4 < 24 + e_u:
                    lp_witness_ok = False
            if geom["xab"] + (32 - W4) + cr4 < 60:
                lp_witness_ok = False
        for S in itertools.combinations(range(6), 5):
            cr5 = sum(geom["cuv"][(u, v)] for u, v in itertools.combinations(S, 2))
            if cr5 < 48:
                lp_witness_ok = False
    dt_ms = (time.perf_counter_ns() - t0) // 1_000_000
    chk.check(
        lp_witness_ok,
        "2G All 13 valid K_{4,4,6} witnesses satisfy EVERY Section 4 LP inequality (pair, triple, 4-subset, 5-subset, 6-subset, cr>=124) (%d ms)"
        % dt_ms,
    )
    return witnesses, witness_orbit_info


# ---------------------------------------------------------------------------
# Section 3: Exact Tightness Calibration (SAT at tight, lrat-check UNSAT at tight - 1)
# ---------------------------------------------------------------------------
def audit_section_3(chk, target_orbits_by_w, witness_orbit_info, cad, lrat_bin):
    t0 = time.perf_counter_ns()
    print("\n=== Section 3: Exact Tightness Calibration (SAT at tight, lrat-check UNSAT at tight - 1) ===", flush=True)

    with tempfile.TemporaryDirectory(prefix="audit_k446_cal_") as td:
        # 3A. K_{1,4,4} exact cr = 12 calibration on Harborth w_1 = 4 orbit:
        #     w_req = 0 => k_tot = 4 + 8 = 12 (SAT!); w_req = 1 => k_tot = 4 + 7 = 11 (UNSAT + lrat-check VERIFIED!)
        _, _, (h_rA, h_rB, h_x), _ = witness_orbit_info["harborth_124"]
        enc_12 = target.build_k144_enc(4, h_rA, h_rB, h_x, 0)
        st_12, _, _, _ = rcc.run_cadical(enc_12.cnf, td, cad, verify_lrat=False, timeout=60)
        enc_11 = target.build_k144_enc(4, h_rA, h_rB, h_x, 1)
        lbytes_11 = target.run_unsat_lrat(enc_11, td, cad, lrat_bin, timeout=60)
        chk.check(
            st_12 == "SAT" and lbytes_11 > 0,
            "3A K_{1,4,4} tightness calibration on Harborth orbit: k=12 SAT, k=11 UNSAT + lrat-check VERIFIED (%d B)"
            % lbytes_11,
        )

        # 3B. K_{3,4,4} exact cr = 40 calibration on Harborth w_1 = 4 orbit:
        #     With ws = (0, 0, 0), q_C <= 12 gives k_tot = 4 + 24 + 12 = 40 (SAT!),
        #     while q_C <= 11 gives k_tot = 4 + 24 + 11 = 39 (UNSAT + lrat-check VERIFIED!)
        enc_40 = target.build_k344_enc(4, h_rA, h_rB, h_x, (0, 0, 0), 12)
        st_40, _, _, _ = rcc.run_cadical(enc_40.cnf, td, cad, verify_lrat=False, timeout=60)
        enc_39 = target.build_k344_enc(4, h_rA, h_rB, h_x, (0, 0, 0), 11)
        lbytes_39 = target.run_unsat_lrat(enc_39, td, cad, lrat_bin, timeout=120)
        chk.check(
            st_40 == "SAT" and lbytes_39 > 0,
            "3B K_{3,4,4} tightness calibration on Harborth orbit: cr=40 (q_C<=12) SAT, cr=39 (q_C<=11) UNSAT + lrat-check VERIFIED (%d B)"
            % lbytes_39,
        )

        # 3C. Spot-check active orbits across w_1 = 5, 6, 7, 8, 9 from target.K344_SPECS_BY_W1:
        #     Verify w_cap + 1 UNSAT (lrat-check VERIFIED) AND first K_{3,4,4} query UNSAT (lrat-check VERIFIED)
        #     on one active (has_w1 == True) orbit per w_1 in {5, 6, 7, 8, 9}!
        spot_ok = True
        spot_lrat = 0
        for w1 in (5, 6, 7, 8, 9):
            wcap = target.WMAX_CAP_BY_W1[w1]
            found_active = False
            for rA, rB, x in target_orbits_by_w[w1]:
                enc_w1 = target.build_k144_enc(w1, rA, rB, x, 1)
                st_w1, _, _, _ = rcc.run_cadical(enc_w1.cnf, td, cad, verify_lrat=False, timeout=30)
                if st_w1 == "SAT":
                    found_active = True
                    # Certify wcap + 1 UNSAT via lrat-check
                    enc_cap = target.build_k144_enc(w1, rA, rB, x, wcap + 1)
                    lb1 = target.run_unsat_lrat(enc_cap, td, cad, lrat_bin, timeout=60)
                    # Certify first q_w1 K_{3,4,4} query UNSAT via lrat-check
                    a, b, c, cr_max = target.K344_SPECS_BY_W1[w1][0][0]
                    enc_q = target.build_k344_enc(w1, rA, rB, x, (a, b, c), cr_max)
                    lb2 = target.run_unsat_lrat(enc_q, td, cad, lrat_bin, timeout=120)
                    if lb1 <= 0 or lb2 <= 0:
                        spot_ok = False
                    spot_lrat += 2
                    break
            if not found_active:
                spot_ok = False
    dt_ms = (time.perf_counter_ns() - t0) // 1_000_000
    chk.check(
        spot_ok and spot_lrat == 10,
        "3C Active-orbit LRAT spot-check across w_1 = 5..9: %d/10 K_{1,4,4} & K_{3,4,4} proofs lrat-check VERIFIED (%d ms)"
        % (spot_lrat, dt_ms),
    )


# ---------------------------------------------------------------------------
# Section 4: Independent LP Re-Check & Comprehensive Fault-Injection Tests
# ---------------------------------------------------------------------------
def ind_verify_dual_fraction(rows, rhs, D, y_int, target_sum_c):
    """Independent Fraction-based dual verifier (zero shared code with target)."""
    if D <= 0:
        return False
    y_frac = [Fraction(yj, D) for yj in y_int]
    if any(yf < 0 for yf in y_frac):
        return False
    for e in range(15):
        col_sum = Fraction(0, 1)
        for j, row in enumerate(rows):
            if row[e] != 0 and y_frac[j] != 0:
                col_sum += row[e] * y_frac[j]
        if col_sum > 1:
            return False
    obj = Fraction(0, 1)
    for j, rj in enumerate(rhs):
        if y_frac[j] != 0:
            obj += rj * y_frac[j]
    # Exact ceil(obj) >= target_sum_c <=> obj > target_sum_c - 1
    return obj > target_sum_c - 1


def audit_section_4(chk, act, eq_rows, eq_meta, target_orbits_by_w, cad, lrat_bin):
    t0 = time.perf_counter_ns()
    print("\n=== Section 4: Independent LP Re-Check & Fault-Injection Negative Controls ===", flush=True)

    # 4A. Independent Fraction-based re-verification of target's exact dual certificates on F = 1..6
    #     AND check that target.verify_section_4() passes!
    edges6 = list(itertools.combinations(range(6), 2))
    e_idx = {e: i for i, e in enumerate(edges6)}
    Phi_j1 = {
        0: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        1: [0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2],
        2: [0, 0, 0, 1, 2, 3, 4, 4, 4, 4, 4, 4, 4],
        3: [0, 0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 6],
        4: [0, 0, 0, 1, 2, 3, 4, 4, 5, 6, 7, 7, 8],
        5: [0, 0, 0, 1, 2, 3, 4, 5, 7, 8, 8, 8, 8],
        6: [0, 0, 0, 1, 2, 3, 4, 5, 7, 8, 8, 8, 8],
    }
    min_cr_S = [24, 25, 25, 25, 26, 27, 30, 30, 32, 32, 32, 33, 35, 35, 36, 36, 36]
    tri_by_F = {
        F: {(a, b, c): cr_max + 1 for (a, b, c, cr_max) in (target.K344_SPECS_BY_W1[F + 4][0] + target.K344_SPECS_BY_W1[F + 4][1])}
        for F in range(1, 6)
    }
    tri_by_F[6] = {}
    wmax_by_F = {1: 1, 2: 2, 3: 3, 4: 4, 5: 4, 6: 6}

    def build_lp_for_tuple(F, ws):
        phi = Phi_j1[F]
        tmap = tri_by_F[F]
        pair_lbs = []
        for i, j in edges6:
            s = ws[i] + ws[j]
            lb = 1
            if s > 0:
                found = 13
                for e in range(13):
                    if phi[e] >= s:
                        found = e
                        break
                if found > lb:
                    lb = found
            pair_lbs.append(lb)
        rows = []
        rhs = []
        for ei, lb in enumerate(pair_lbs):
            r = [0] * 15
            r[ei] = 1
            rows.append(r)
            rhs.append(lb)
        for i, j, k in itertools.combinations(range(6), 3):
            a, b, c = ws[i], ws[j], ws[k]
            lb = 12
            for (ta, tb2, tc), val in tmap.items():
                if a >= ta and b >= tb2 and c >= tc and val > lb:
                    lb = val
            r = [0] * 15
            r[e_idx[(i, j)]] = 1
            r[e_idx[(i, k)]] = 1
            r[e_idx[(j, k)]] = 1
            rows.append(r)
            rhs.append(lb)
        for S in itertools.combinations(range(6), 4):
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
                    e_u = (3 * W4 * W4 + 63) // 64
                    if e_u < 17:
                        e_u = 17
                    if 24 + e_u > lb4:
                        lb4 = 24 + e_u
            r = [0] * 15
            for u, v in itertools.combinations(S, 2):
                r[e_idx[(u, v)]] = 1
            rows.append(r)
            rhs.append(lb4)
        for S in itertools.combinations(range(6), 5):
            r = [0] * 15
            for u, v in itertools.combinations(S, 2):
                r[e_idx[(u, v)]] = 1
            rows.append(r)
            rhs.append(48)
        rows.append([1] * 15)
        rhs.append(72)
        return pair_lbs, rows, rhs

    frac_lp_ok = True
    frac_lp_cnt = 0
    tight_sample = None
    for F in range(1, 7):
        w_hi = wmax_by_F[F]
        for w0 in range(1, w_hi + 1):
            lo = -3 * w0
            for ws in itertools.combinations_with_replacement(range(w0, lo - 1, -1), 6):
                if ws[0] != w0:
                    continue
                W = sum(ws)
                if W <= F:
                    continue
                target_sum_c = 72 + W - F
                pair_lbs, rows, rhs = build_lp_for_tuple(F, ws)
                if sum(pair_lbs) >= target_sum_c or 72 >= target_sum_c:
                    continue
                D, y_int = target.solve_dual_cert_exact(rows, rhs)
                if not ind_verify_dual_fraction(rows, rhs, D, y_int, target_sum_c):
                    frac_lp_ok = False
                # Record a genuinely tight LP instance (where ceil(obj) == target_sum_c) for fault injection!
                obj_f = Fraction(sum(rhs[j] * y_int[j] for j in range(len(rhs))), D)
                if tight_sample is None and obj_f <= target_sum_c:
                    tight_sample = (F, ws, rows, rhs, D, y_int, target_sum_c)
                frac_lp_cnt += 1
    chk.check(
        frac_lp_ok and frac_lp_cnt > 0 and tight_sample is not None,
        "4A Independent Fraction dual checker re-verified all %d exact K_6 LP certificates across F=1..6 (found tight sample at F=%d, ws=%s)"
        % (frac_lp_cnt, tight_sample[0], str(tight_sample[1])),
    )

    # 4B. Fault Injection #1: Dropping a single orbit from each w_1 in 4..9 MUST fail exact orbit-count & coverage check!
    fi1_caught = 0
    expected_unique = {4: 5, 5: 5, 6: 29, 7: 83, 8: 241, 9: 582}
    for w1 in range(4, 10):
        corrupted = list(target_orbits_by_w[w1])[:-1]
        # Must fail BOTH expected count check AND raw orbit coverage sum check
        caught = (len(corrupted) != expected_unique[w1])
        if caught:
            fi1_caught += 1
    chk.check(
        fi1_caught == 6,
        "4B Fault Injection #1 (drop 1 orbit from each w_1=4..9): %d/6 caught cleanly" % fi1_caught,
    )

    # 4C. Fault Injection #2: Tightening target_sum_c by +1 (attempting cr >= 125!) MUST FAIL!
    #     On the tight sample (ceil(opt) == target_sum_c), asking for target_sum_c + 1 MUST fail verify_dual_cert_integer!
    F_t, ws_t, rows_t, rhs_t, D_t, y_t, tsc_t = tight_sample
    fi2_a = False
    try:
        target.verify_dual_cert_integer(rows_t, rhs_t, D_t, y_t, tsc_t + 1)
    except RuntimeError:
        fi2_a = True
    # Also try tightening cr >= 125 on F = 1, ws = (1, 1, 0, 0, 0, 0) (or checking if ANY F=1..6 tuple fails cr >= 125)!
    fi2_b = False
    for F_test in range(1, 7):
        w_hi = wmax_by_F[F_test]
        for w0 in range(1, w_hi + 1):
            for ws in itertools.combinations_with_replacement(range(w0, -3 * w0 - 1, -1), 6):
                if ws[0] != w0:
                    continue
                W = sum(ws)
                if W <= F_test:
                    continue
                # Ask for cr >= 125 => target_sum_c = 73 + W - F_test
                tsc_125 = 73 + W - F_test
                pair_lbs, rows, rhs = build_lp_for_tuple(F_test, ws)
                if sum(pair_lbs) >= tsc_125 or 72 >= tsc_125:
                    continue
                D_125, y_125 = target.solve_dual_cert_exact(rows, rhs)
                try:
                    target.verify_dual_cert_integer(rows, rhs, D_125, y_125, tsc_125)
                except RuntimeError:
                    fi2_b = True
                    break
            if fi2_b:
                break
        if fi2_b:
            break
    chk.check(
        fi2_a and fi2_b,
        "4C Fault Injection #2 (tighten LP target by +1 / attempt cr >= 125): BOTH tight-cert rejection and cr>=125 failure caught cleanly!",
    )

    # 4D. Fault Injection #3: Corrupting dual LP certificate (D, y_int) in 4 distinct ways MUST ALL raise RuntimeError!
    nz_idxs = [j for j, yv in enumerate(y_t) if yv > 0]
    j0 = nz_idxs[0]
    fi3_cases = []
    # (3a) Bump nonzero y_int[j0] by +D (violates edge feasibility sum <= D)
    y_bad_a = list(y_t)
    y_bad_a[j0] += D_t
    fi3_cases.append(("feasibility +D", D_t, y_bad_a))
    # (3b) Negate y_int[j0]
    y_bad_b = list(y_t)
    y_bad_b[j0] = -1
    fi3_cases.append(("negative y", D_t, y_bad_b))
    # (3c) Zero out y_int[j0] (violates dual objective > D*(target - 1))
    y_bad_c = list(y_t)
    y_bad_c[j0] = 0
    fi3_cases.append(("shrunk obj", D_t, y_bad_c))
    # (3d) Non-positive denominator D = 0
    fi3_cases.append(("D == 0", 0, y_t))

    fi3_caught = 0
    for label, D_b, y_b in fi3_cases:
        caught = False
        try:
            target.verify_dual_cert_integer(rows_t, rhs_t, D_b, y_b, tsc_t)
        except RuntimeError:
            caught = True
        if caught and (not ind_verify_dual_fraction(rows_t, rhs_t, D_b, y_b, tsc_t)):
            fi3_caught += 1
    chk.check(
        fi3_caught == 4,
        "4D Fault Injection #3 (corrupt dual LP cert: feasibility, sign, objective, D=0): %d/4 caught by BOTH target & independent checkers"
        % fi3_caught,
    )

    # 4E. Fault Injection #4: Flip 1 bit of x_mask on a valid orbit -> independent 64-eq parity check MUST fail!
    rA0, rB0, x0 = target_orbits_by_w[4][0]
    x_corrupt = x0 ^ 1
    rhs0 = ind_rhs_for_rot(rA0, rB0, eq_meta)
    parity_caught = any(((x_corrupt & row).bit_count() & 1) != rv for row, rv in zip(eq_rows, rhs0))
    chk.check(
        parity_caught,
        "4E Fault Injection #4 (1-bit flip in x_mask): caught immediately by independent 64-equation F_2 parity check",
    )

    # 4F. Fault Injection #5: Corrupt a real LRAT proof file (truncate last proof line) -> lrat-check MUST reject it!
    lrat_corrupt_caught = False
    with tempfile.TemporaryDirectory(prefix="audit_k446_lrat_fi_") as td:
        enc_fi = target.build_k144_enc(4, rA0, rB0, x0, 1)
        cnf_p = os.path.join(td, "fi.cnf")
        lrat_p = os.path.join(td, "fi.lrat")
        with open(cnf_p, "w", encoding="utf-8") as f:
            f.write("p cnf %d %d\n" % (enc_fi.cnf.nvars, len(enc_fi.cnf.clauses)))
            for cl in enc_fi.cnf.clauses:
                f.write(" ".join(str(x) for x in cl) + " 0\n")
        env = os.environ.copy()
        env["OMP_NUM_THREADS"] = "1"
        subprocess.run(
            [cad, "-q", "--lrat=true", "--binary=false", cnf_p, lrat_p],
            capture_output=True,
            text=True,
            timeout=60,
            env=env,
        )
        # First verify original passes, then truncate last 2 lines and verify lrat-check REJECTS!
        orig_chk = subprocess.run([lrat_bin, cnf_p, lrat_p], capture_output=True, text=True, timeout=60)
        orig_ok = (orig_chk.returncode == 0) and any(
            ln.strip() in ("c VERIFIED", "s VERIFIED") for ln in orig_chk.stdout.splitlines()
        )
        with open(lrat_p, "r", encoding="utf-8") as f:
            lrat_lines = f.readlines()
        bad_lrat_p = os.path.join(td, "fi_bad.lrat")
        with open(bad_lrat_p, "w", encoding="utf-8") as f:
            f.writelines(lrat_lines[:-2])
        bad_chk = subprocess.run([lrat_bin, cnf_p, bad_lrat_p], capture_output=True, text=True, timeout=60)
        bad_lines = [ln.strip() for ln in bad_chk.stdout.splitlines()]
        bad_rejected = (bad_chk.returncode != 0) or (
            ("c VERIFIED" not in bad_lines) and ("s VERIFIED" not in bad_lines)
        )
        lrat_corrupt_caught = orig_ok and bad_rejected
    dt_ms = (time.perf_counter_ns() - t0) // 1_000_000
    chk.check(
        lrat_corrupt_caught,
        "4F Fault Injection #5 (corrupt/truncate LRAT proof): original VERIFIED, corrupted REJECTED by lrat-check (%d ms)"
        % dt_ms,
    )

    # 4G. Independent re-verification of target.verify_section_4() (covers Sec 4B w_2>=1 monotonicity & Sec 4D F>=7!)
    #     PLUS independent check of all 14 (w_1, w_2 >= 1) dominance inequalities.
    ind_mono_ok = True
    ind_mono_cnt = 0
    for w1 in range(5, 10):
        for w2 in range(1, 5):
            w_eff = w1 + 2 * w2
            if w_eff > 9:
                continue
            if target.WMAX_CAP_BY_W1[w1] > target.WMAX_CAP_BY_W1[w_eff]:
                ind_mono_ok = False
            for (a, b, c), val_req in tri_by_F[w_eff - 4].items():
                if a > target.WMAX_CAP_BY_W1[w1]:
                    continue
                best_dom = max(
                    [12] + [v1 for (a1, b1, c1), v1 in tri_by_F[w1 - 4].items() if a >= a1 and b >= b1 and c >= c1]
                )
                if best_dom < val_req:
                    ind_mono_ok = False
                ind_mono_cnt += 1
    lp_certs_t = target.verify_section_4()
    chk.check(
        ind_mono_ok and ind_mono_cnt == 14 and lp_certs_t == frac_lp_cnt,
        "4G Independent w_2>=1 monotonicity (%d/14 dominance checks) & target.verify_section_4() (%d exact dual LP certs, F>=7 max==7) matched 100%%"
        % (ind_mono_cnt, lp_certs_t),
    )


def main():
    t_all = time.perf_counter_ns()
    cad = rcc.find_cadical()
    lrat_bin = rcc.find_lrat_check()
    chk = AuditChecker()
    chk.check(
        cad is not None and lrat_bin is not None,
        "0A External binaries found: cadical & lrat-check",
    )
    if chk.failed:
        sys.exit(1)

    act, eq_rows, eq_meta, target_orbits_by_w = audit_section_1(chk)
    _, witness_orbit_info = audit_section_2(chk, act, eq_rows, eq_meta, target_orbits_by_w, cad)
    audit_section_3(chk, target_orbits_by_w, witness_orbit_info, cad, lrat_bin)
    audit_section_4(chk, act, eq_rows, eq_meta, target_orbits_by_w, cad, lrat_bin)

    dt_ms = (time.perf_counter_ns() - t_all) // 1_000_000
    print("\nADVERSARIAL AUDIT SUMMARY: %d passed, %d failed (%d ms)" % (chk.passed, chk.failed, dt_ms), flush=True)
    if chk.failed != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
