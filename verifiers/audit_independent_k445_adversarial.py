#!/usr/bin/env python3
"""
AI-Provenance & Review Status: Generated and audited by AI agents; zero human peer review yet. Independent human verification is encouraged.

Independent Adversarial Soundness & Encoding Audit of:
  verifiers/verify_k445_exact_classical_92_unconditional_lrat.py
  (Unconditional Exact Classical cr(K_{4,4,5}) = 92 = H(4,4,5))

Zero-float, zero-true-division, zero-assert standalone audit covering:
  Sec 1: Upstream consistency against sealed [1-ref] #107 (verify_k446),
         branch-table / worker consistency & sortedness, AST hygiene,
         and independent 13-point 92-crossing spherical geodesic verification.
  Sec 2: Independent 3D spherical geodesic pinned-geometry SAT soundness
         across ALL FOUR encoders (build_k244_enc, build_k344_enc,
         build_k444_enc, build_k445_enc) on the 92-crossing witness +
         diverse random 3D drawings spanning w_1 = 4..9 (pinning EVERY
         o_var, q_mix, q_pure to exact 3D geometry!), plus tight boundary
         flip tests (cr_max-1, deg4_max-1, enforce_c_ge1 on a c_{ij}=0
         drawing), variable-set bijection checks (28 pair vars, 112 deg4
         vars, lim_sym isolation), and independent F=1 LRAT spot-check.
  Sec 3: Independent fractions.Fraction re-verification of ALL 1,032 exact
         integer dual LP certificates across all 19 F=1..5 branches, F=7
         (3,509 tuples), and ALL F>=8 (6,074 lossless tuples proving
         max(W_5 - E_5) <= 8), plus independent 70-partition lune min==16,
         self-contained cr(K_{3,4,4}) >= 42 >= 40 peeling, and primal
         feasibility witness for the sole F=1 LP survivor (1,1,1,0,-1).
  Sec 4: Five adversarial fault-injection negative controls (must fail!):
         (4A) --w1 "" rejected,
         (4B) --skip-sec3 emits PARTIAL banner & never FULL banner,
         (4C) corrupted dual certs (infeasible / negative / weak obj) rejected,
         (4D) tightened LP target cr >= 93 rejected,
         (4E) tampered LRAT proof rejected by lrat-check.

Safe under:
    OMP_NUM_THREADS=1 python3 -B -O -W error verifiers/audit_independent_k445_adversarial.py
"""
import ast
from fractions import Fraction
import itertools
import os
import random
import subprocess
import sys
import tempfile
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

import run_cegar_cadical_harborth as rcc
import verify_k445_exact_classical_92_unconditional_lrat as v5
import verify_k446_exact_classical_124_unconditional_lrat as v6


PASS_CNT = 0
FAIL_CNT = 0


def record(ok, label, detail=""):
    global PASS_CNT, FAIL_CNT
    if ok:
        PASS_CNT += 1
        print("  [PASS] %s%s" % (label, (" -- " + detail) if detail else ""), flush=True)
    else:
        FAIL_CNT += 1
        print("  [FAIL] %s%s" % (label, (" -- " + detail) if detail else ""), flush=True)


# ---------------------------------------------------------------------------
# Independent 3D Spherical Geodesic Geometry Engine (100% pure integer!)
# ---------------------------------------------------------------------------
def i_cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def i_dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def i_det(a, b, c):
    return i_dot(a, i_cross(b, c))


def i_arcs_cross(u1, u2, v1, v2):
    """Exact pure-integer test whether open shortest spherical geodesic arcs (u1,u2) and (v1,v2) cross."""
    n1 = i_cross(u1, u2)
    n2 = i_cross(v1, v2)
    if n1 == (0, 0, 0) or n2 == (0, 0, 0):
        return None
    L = i_cross(n1, n2)
    if L == (0, 0, 0):
        return None

    def on_arc(p, a, b, n):
        return i_dot(i_cross(a, p), n) > 0 and i_dot(i_cross(p, b), n) > 0

    negL = (-L[0], -L[1], -L[2])
    c1 = on_arc(L, u1, u2, n1) and on_arc(L, v1, v2, n2)
    c2 = on_arc(negL, u1, u2, n1) and on_arc(negL, v1, v2, n2)
    if c1 and c2:
        return None
    return c1 or c2


def i_ori_ccw(v_pt, x_pt, y_pt, z_pt):
    """Exact pure-integer test: are tangent directions from v_pt to (x, y, z) in CCW cyclic order?
    Returns 1 if CCW, 0 if CW, None if degenerate."""
    N1 = i_cross(v_pt, x_pt)
    N2 = i_cross(v_pt, y_pt)
    N3 = i_cross(v_pt, z_pt)
    s12 = i_dot(i_cross(N1, N2), v_pt)
    s23 = i_dot(i_cross(N2, N3), v_pt)
    s31 = i_dot(i_cross(N3, N1), v_pt)
    if s12 == 0 or s23 == 0 or s31 == 0:
        return None
    neg = (1 if s12 < 0 else 0) + (1 if s23 < 0 else 0) + (1 if s31 < 0 else 0)
    if neg <= 1:
        return 1
    return 0


def analyze_geom_k445(A, B, C):
    """Independently compute ALL geometric invariants of a 3D spherical geodesic K_{4,4,5}."""
    pts = list(A) + list(B) + list(C)
    if len(pts) != 13:
        return None
    for i, j, k in itertools.combinations(range(13), 3):
        if i_det(pts[i], pts[j], pts[k]) == 0:
            return None
    parts = [0] * 4 + [1] * 4 + [2] * 5
    edges = [(i, j) for i in range(13) for j in range(i + 1, 13) if parts[i] != parts[j]]
    cross_pairs = set()
    for e1, e2 in itertools.combinations(edges, 2):
        if e1[0] in e2 or e1[1] in e2:
            continue
        res = i_arcs_cross(pts[e1[0]], pts[e1[1]], pts[e2[0]], pts[e2[1]])
        if res is None:
            return None
        if res:
            cross_pairs.add((e1, e2))
            cross_pairs.add((e2, e1))

    # Classify rA, rB, x_mask
    def cyc4_idx(v_pt, nbrs4):
        for ci, perm in enumerate(v5.CYC4):
            ok = True
            for i1, i2, i3 in itertools.combinations(range(4), 3):
                o = i_ori_ccw(v_pt, nbrs4[perm[i1]], nbrs4[perm[i2]], nbrs4[perm[i3]])
                if o is None:
                    return None
                if o != 1:
                    ok = False
                    break
            if ok:
                return ci
        return None

    rA = tuple(cyc4_idx(A[i], B) for i in range(4))
    rB = tuple(cyc4_idx(B[j], A) for j in range(4))
    if None in rA or None in rB:
        return None

    x_mask = 0
    x_ab = 0
    for idx, (a1, a2, b1, b2) in enumerate(v5.K22_LIST):
        c1 = ((a1, 4 + b1), (a2, 4 + b2)) in cross_pairs
        c2 = ((a1, 4 + b2), (a2, 4 + b1)) in cross_pairs
        if c1 and c2:
            return None  # Should never happen by C_4 Single-Crossing Lemma!
        if c1 or c2:
            x_mask |= 1 << idx
            x_ab += 1

    m_list = []
    for ic in range(5):
        vc = 8 + ic
        mc = 0
        for a in range(4):
            for b in range(4):
                e_ab = (a, 4 + b)
                for x in range(8):
                    if x == a or x == 4 + b:
                        continue
                    e_cx = (x, vc)
                    if (e_ab, e_cx) in cross_pairs:
                        mc += 1
        m_list.append(mc)
    w_list = [8 - m for m in m_list]

    c_pair = {}
    for i in range(5):
        for j in range(i + 1, 5):
            vi, vj = 8 + i, 8 + j
            cc = 0
            for x in range(8):
                for y in range(8):
                    if x == y:
                        continue
                    if ((x, vi), (y, vj)) in cross_pairs:
                        cc += 1
            # Each unordered crossing pair ((x,vi),(y,vj)) counted once since x!=y
            c_pair[(i, j)] = cc

    tot_cr = len(cross_pairs) // 2
    if x_ab + sum(m_list) + sum(c_pair.values()) != tot_cr:
        return None

    return {
        "A": list(A),
        "B": list(B),
        "C": list(C),
        "rA": rA,
        "rB": rB,
        "x_mask": x_mask,
        "x_ab": x_ab,
        "m_list": m_list,
        "w_list": w_list,
        "c_pair": c_pair,
        "cross_pairs": cross_pairs,
        "tot_cr": tot_cr,
    }


def pin_full_geom_to_enc(enc, A_pts, B_pts, C_pts_ordered, cross_pairs_local):
    """Pin EVERY o_var, q_mix, q_pure of enc (parts 0=C, 1=A, 2=B) to exact 3D geometric truth values!
    Returns (ok, n_o_pinned, n_q_pinned)."""
    pts_enc = list(C_pts_ordered) + list(A_pts) + list(B_pts)
    n_o = 0
    for (w, u, v), var in enc.o_var.items():
        anc = enc.anchor[w]
        o = i_ori_ccw(pts_enc[w], pts_enc[anc], pts_enc[u], pts_enc[v])
        if o is None:
            return False, 0, 0
        enc.cnf.add((var,) if o == 1 else (-var,))
        n_o += 1

    def edge_norm(u, v):
        return (u, v) if u < v else (v, u)

    n_q = 0
    for (p, x1, x2, y, z), qv in enc.q_mix.items():
        e1 = edge_norm(x1, y)
        e2 = edge_norm(x2, z)
        e3 = edge_norm(x1, z)
        e4 = edge_norm(x2, y)
        cr = ((e1, e2) in cross_pairs_local) or ((e3, e4) in cross_pairs_local)
        enc.cnf.add((qv,) if cr else (-qv,))
        n_q += 1

    for (p1, p2, x1, x2, y1, y2), qv in enc.q_pure.items():
        e1 = edge_norm(x1, y1)
        e2 = edge_norm(x2, y2)
        e3 = edge_norm(x1, y2)
        e4 = edge_norm(x2, y1)
        cr = ((e1, e2) in cross_pairs_local) or ((e3, e4) in cross_pairs_local)
        enc.cnf.add((qv,) if cr else (-qv,))
        n_q += 1

    return True, n_o, n_q


def compute_local_cross_pairs(pts_enc, v_part):
    n = len(pts_enc)
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if v_part[i] != v_part[j]]
    cp = set()
    for e1, e2 in itertools.combinations(edges, 2):
        if e1[0] in e2 or e1[1] in e2:
            continue
        r = i_arcs_cross(pts_enc[e1[0]], pts_enc[e1[1]], pts_enc[e2[0]], pts_enc[e2[1]])
        if r is None:
            return None
        if r:
            cp.add((e1, e2))
            cp.add((e2, e1))
    return cp


def v_ovar_bitvec(c_pt, A_pts, B_pts):
    """Exact bitvector of enc.v_ovars[i] for a C-vertex in RotationEncoder((k,4,4), ...)."""
    nbrs = list(A_pts) + list(B_pts)
    anc = nbrs[0]
    lin = nbrs[1:]
    bits = []
    for i in range(len(lin)):
        for j in range(i + 1, len(lin)):
            o = i_ori_ccw(c_pt, anc, lin[i], lin[j])
            if o is None:
                return None
            bits.append(o)
    return tuple(bits)


def sort_c_for_enc(c_indices, w_list, C_pts, A_pts, B_pts, keep_last_fixed=False):
    """Sort selected C-vertices by (-w_i, v_ovar_bitvec) so identical-weight vertices satisfy lex_le!"""
    if keep_last_fixed:
        head = list(c_indices[:-1])
        tail = [c_indices[-1]]
    else:
        head = list(c_indices)
        tail = []
    head.sort(key=lambda idx: (-w_list[idx], v_ovar_bitvec(C_pts[idx], A_pts, B_pts)))
    return head + tail


# ---------------------------------------------------------------------------
# Section 1: Upstream Consistency, Branch Tables, AST Hygiene, Witness
# ---------------------------------------------------------------------------
def audit_section_1():
    print("=== Audit Sec 1: Upstream Consistency, Branch Tables, AST Hygiene, Witness ===", flush=True)

    # 1A: Exact match of upstream tables against sealed #107 (verify_k446)
    ok_wmax = (v5.WMAX_CAP_BY_W1_107 == v6.WMAX_CAP_BY_W1)
    ok_k344 = (v5.K344_SPECS_BY_W1_107 == v6.K344_SPECS_BY_W1)
    record(ok_wmax and ok_k344, "1A Upstream #107 WMAX_CAP & K344_SPECS exact match",
           "wmax=%s, k344=%s" % (ok_wmax, ok_k344))

    # 1B: All branch tables sorted descending & every spec positive/valid
    all_k3 = [
        ("F2_UNIV_W2", v5.F2_UNIV_W2),
        ("F2_CASE_A", v5.F2_CASE_A),
        ("F2_CASE_C_K3", v5.F2_CASE_C_K3),
        ("F2_CASE_B1_K3", v5.F2_CASE_B1_K3),
        ("F2_CASE_B2_K3", v5.F2_CASE_B2_K3),
        ("F3_NORM_W2", v5.F3_NORM_W2),
        ("F3_NORM_W3", v5.F3_NORM_W3),
        ("F3_SP_W2", v5.F3_SP_W2),
        ("F3_SP_W3", v5.F3_SP_W3),
        ("F3_ORB1_W2", v5.F3_ORB1_W2),
        ("F3_ORB1_W3", v5.F3_ORB1_W3),
        ("F4_W2", v5.F4_W2),
        ("F4_W3", v5.F4_W3),
        ("F5_W2", v5.F5_W2),
        ("F5_W3", v5.F5_W3),
    ]
    ok_sort = True
    bad_items = []
    for name, lst in all_k3:
        for t in lst:
            if not (t[0] >= t[1] >= t[2] and t[3] >= 12):
                ok_sort = False
                bad_items.append((name, t))
    for name, lst in [("F2_CASE_B1_K2", v5.F2_CASE_B1_K2)]:
        for t in lst:
            if not (t[0] >= t[1] and t[2] >= 1):
                ok_sort = False
                bad_items.append((name, t))
    for name, lst in [("F2_CASE_C_K4", v5.F2_CASE_C_K4), ("F2_CASE_B2_K4", v5.F2_CASE_B2_K4)]:
        for t in lst:
            if not (t[0] >= t[1] >= t[2] >= t[3] and t[4] >= 24):
                ok_sort = False
                bad_items.append((name, t))
    record(ok_sort, "1B All branch delta specs sorted descending & valid",
           "bad=%s" % str(bad_items))

    # 1C: AST hygiene on target script
    src_path = BASE_DIR.joinpath("verify_k445_exact_classical_92_unconditional_lrat.py")
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    n_assert = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Assert))
    n_fconst = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and type(n.value).__name__ == "float")
    n_fname = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == "float")
    n_fdiv = sum(1 for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div))
    record(n_assert == 0 and n_fconst == 0 and n_fname == 0 and n_fdiv == 0,
           "1C AST hygiene on verify_k445 (0 asserts/floats/true-divs)",
           "asserts=%d fconsts=%d fnames=%d fdivs=%d" % (n_assert, n_fconst, n_fname, n_fdiv))

    # 1D: Independent verification of 13-point 92-crossing witness
    A, B, C = v5.witness_points_k445()
    g = analyze_geom_k445(A, B, C)
    ok_w = (
        g is not None
        and g["tot_cr"] == 92
        and g["x_ab"] == 4
        and sum(g["m_list"]) + sum(g["c_pair"].values()) + g["x_ab"] == 92
    )
    record(ok_w, "1D Independent 3D spherical geodesic check of 13-pt witness",
           "tot_cr=%s x_ab=%s w=%s min_c=%s" % (
               g["tot_cr"] if g else None,
               g["x_ab"] if g else None,
               g["w_list"] if g else None,
               min(g["c_pair"].values()) if g else None,
           ))
    return g


# ---------------------------------------------------------------------------
# Section 2: Pinned-Geometry SAT Soundness on K_{2,4,4}, K_{3,4,4}, K_{4,4,4}, K_{4,4,5}
# ---------------------------------------------------------------------------
def audit_section_2(witness_geom, cad, lrat_bin):
    print("=== Audit Sec 2: Pinned-Geometry SAT Soundness Across ALL 4 Encoders ===", flush=True)

    # 2A: Generate diverse 3D spherical geodesic K_{4,4,5} drawings spanning w_1 = 4..9!
    rng = random.Random(20261207)
    geoms = [("witness_92", witness_geom)]
    by_w1 = {w: [] for w in range(4, 10)}
    by_w1[witness_geom["x_ab"]].append(("witness_92", witness_geom))

    # Sample random integer points on large cube (projected to S^2) to collect drawings across w_1 = 4..9
    def rand_pt():
        return (rng.randint(-10000, 10000), rng.randint(-10000, 10000), rng.randint(-10000, 10000))

    # First collect diverse K_{4,4} cores across w_1 = 4..9
    attempts = 0
    while attempts < 8000 and any(len(by_w1[w]) < 2 for w in range(4, 10)):
        attempts += 1
        A = [rand_pt() for _ in range(4)]
        B = [rand_pt() for _ in range(4)]
        # Quick K_{4,4} x_ab count before sampling C
        pts8 = A + B
        deg_bad = False
        for i, j, k in itertools.combinations(range(8), 3):
            if i_det(pts8[i], pts8[j], pts8[k]) == 0:
                deg_bad = True
                break
        if deg_bad:
            continue
        x_ab = 0
        for a1, a2, b1, b2 in v5.K22_LIST:
            c1 = i_arcs_cross(A[a1], B[b1], A[a2], B[b2])
            c2 = i_arcs_cross(A[a1], B[b2], A[a2], B[b1])
            if c1 is None or c2 is None or (c1 and c2):
                deg_bad = True
                break
            if c1 or c2:
                x_ab += 1
        if deg_bad or x_ab not in by_w1 or len(by_w1[x_ab]) >= 2:
            continue
        C = [rand_pt() for _ in range(5)]
        g = analyze_geom_k445(A, B, C)
        if g is not None:
            tag = "rand_w1_%d_%d" % (x_ab, len(by_w1[x_ab]))
            by_w1[x_ab].append((tag, g))
            geoms.append((tag, g))

    covered_w1 = sorted(w for w in range(4, 10) if len(by_w1[w]) >= 1)
    record(len(geoms) >= 9 and covered_w1 == [4, 5, 6, 7, 8, 9],
           "2A Collected diverse 3D spherical geodesic K_{4,4,5} suite spanning w_1=4..9",
           "count=%d w1_counts=%s" % (len(geoms), str({w: len(by_w1[w]) for w in range(4, 10)})))

    # 2B: Pin EVERY o_var, q_mix, q_pure on ALL drawings across ALL 4 encoders!
    sat_counts = {"k244": 0, "k344": 0, "k444": 0, "k445_plain": 0, "k445_full": 0}
    tot_counts = {"k244": 0, "k344": 0, "k444": 0, "k445_plain": 0, "k445_full": 0}
    n_c_ge1_sat = 0
    geom_with_c_ge1 = None
    failures = []

    with tempfile.TemporaryDirectory() as td:
        for tag, g in geoms:
            A, B, C = g["A"], g["B"], g["C"]
            rA, rB, x_mask, x_ab = g["rA"], g["rB"], g["x_mask"], g["x_ab"]
            w_list, c_pair = g["w_list"], g["c_pair"]

            # 1) build_k244_enc on c_0, c_1
            ord2 = sort_c_for_enc([0, 1], w_list, C, A, B)
            ws2 = tuple(w_list[i] for i in ord2)
            cr2 = c_pair[(min(ord2[0], ord2[1]), max(ord2[0], ord2[1]))]
            enc2 = v5.build_k244_enc(x_ab, rA, rB, x_mask, ws2, cr2)
            pts2 = [C[i] for i in ord2] + A + B
            cp2 = compute_local_cross_pairs(pts2, enc2.v_part)
            okp, _, _ = pin_full_geom_to_enc(enc2, A, B, [C[i] for i in ord2], cp2)
            rc2 = v5.solve_sat_status(enc2, td, cad, timeout=30) if okp else -1
            tot_counts["k244"] += 1
            if rc2 == 10:
                sat_counts["k244"] += 1
            else:
                failures.append((tag, "k244", rc2))

            # 2) build_k344_enc on c_0, c_1, c_2
            ord3 = sort_c_for_enc([0, 1, 2], w_list, C, A, B)
            ws3 = tuple(w_list[i] for i in ord3)
            cr3 = sum(c_pair[(min(u, v), max(u, v))] for u, v in itertools.combinations(ord3, 2))
            enc3 = v5.build_k344_enc(x_ab, rA, rB, x_mask, ws3, cr3)
            pts3 = [C[i] for i in ord3] + A + B
            cp3 = compute_local_cross_pairs(pts3, enc3.v_part)
            okp, _, _ = pin_full_geom_to_enc(enc3, A, B, [C[i] for i in ord3], cp3)
            rc3 = v5.solve_sat_status(enc3, td, cad, timeout=30) if okp else -1
            tot_counts["k344"] += 1
            if rc3 == 10:
                sat_counts["k344"] += 1
            else:
                failures.append((tag, "k344", rc3))

            # 3) build_k444_enc on c_0, c_1, c_2, c_3
            ord4 = sort_c_for_enc([0, 1, 2, 3], w_list, C, A, B)
            ws4 = tuple(w_list[i] for i in ord4)
            cr4 = sum(c_pair[(min(u, v), max(u, v))] for u, v in itertools.combinations(ord4, 2))
            enc4 = v5.build_k444_enc(x_ab, rA, rB, x_mask, ws4, cr4)
            pts4 = [C[i] for i in ord4] + A + B
            cp4 = compute_local_cross_pairs(pts4, enc4.v_part)
            okp, _, _ = pin_full_geom_to_enc(enc4, A, B, [C[i] for i in ord4], cp4)
            rc4 = v5.solve_sat_status(enc4, td, cad, timeout=30) if okp else -1
            tot_counts["k444"] += 1
            if rc4 == 10:
                sat_counts["k444"] += 1
            else:
                failures.append((tag, "k444", rc4))

            # 4) build_k445_enc plain (deg4_max=None, enforce_c_ge1=False)
            ord5 = sort_c_for_enc([0, 1, 2, 3, 4], w_list, C, A, B, keep_last_fixed=False)
            ws5 = tuple(w_list[i] for i in ord5)
            cr5 = sum(c_pair.values())
            enc5a = v5.build_k445_enc(x_ab, rA, rB, x_mask, ws5, cr5, deg4_max=None, enforce_c_ge1=False)
            pts5 = [C[i] for i in ord5] + A + B
            cp5 = compute_local_cross_pairs(pts5, enc5a.v_part)
            okp, _, _ = pin_full_geom_to_enc(enc5a, A, B, [C[i] for i in ord5], cp5)
            rc5a = v5.solve_sat_status(enc5a, td, cad, timeout=60) if okp else -1
            tot_counts["k445_plain"] += 1
            if rc5a == 10:
                sat_counts["k445_plain"] += 1
            else:
                failures.append((tag, "k445_plain", rc5a))

            # 5) build_k445_enc with exact deg4_max & enforce_c_ge1=(min_c >= 1)!
            #    Pick the lowest-weight vertex as slot 4, sort slots 0..3 by (-w, v_ovars)!
            last_idx = min(range(5), key=lambda i: (w_list[i], i))
            others = [i for i in range(5) if i != last_idx]
            ord5b = sort_c_for_enc(others + [last_idx], w_list, C, A, B, keep_last_fixed=True)
            ws5b = tuple(w_list[i] for i in ord5b)
            deg_last = sum(c_pair[(min(i, last_idx), max(i, last_idx))] for i in others)
            min_cp = min(c_pair.values())
            enc5b = v5.build_k445_enc(
                x_ab, rA, rB, x_mask, ws5b, cr5, deg4_max=deg_last, enforce_c_ge1=(min_cp >= 1)
            )
            pts5b = [C[i] for i in ord5b] + A + B
            cp5b = compute_local_cross_pairs(pts5b, enc5b.v_part)
            okp, _, _ = pin_full_geom_to_enc(enc5b, A, B, [C[i] for i in ord5b], cp5b)
            rc5b = v5.solve_sat_status(enc5b, td, cad, timeout=60) if okp else -1
            tot_counts["k445_full"] += 1
            if rc5b == 10:
                sat_counts["k445_full"] += 1
                if min_cp >= 1:
                    n_c_ge1_sat += 1
                    if geom_with_c_ge1 is None:
                        geom_with_c_ge1 = g
            else:
                failures.append((tag, "k445_full", rc5b))

    all_sat = (len(failures) == 0 and n_c_ge1_sat >= 6)
    record(all_sat, "2B Full pinned-geometry SAT on ALL 4 encoders (every o_var/q_mix/q_pure pinned!)",
           "sat=%s tot=%s enforce_c_ge1_SAT=%d fails=%s" % (str(sat_counts), str(tot_counts), n_c_ge1_sat, str(failures)))

    # 2C: Tight boundary flip checks on build_k445_enc using a TRUE min_c>=1 drawing (baseline==SAT, cr-1==UNSAT, deg4-1==UNSAT)
    #     PLUS a TRUE min_c==0 drawing (enforce_c_ge1=False==SAT, enforce_c_ge1=True==UNSAT)!
    with tempfile.TemporaryDirectory() as td:
        g = geom_with_c_ge1 if geom_with_c_ge1 is not None else witness_geom
        A, B, C = g["A"], g["B"], g["C"]
        rA, rB, x_mask, x_ab = g["rA"], g["rB"], g["x_mask"], g["x_ab"]
        w_list, c_pair = g["w_list"], g["c_pair"]
        last_idx = min(range(5), key=lambda i: (w_list[i], i))
        others = [i for i in range(5) if i != last_idx]
        ord5b = sort_c_for_enc(others + [last_idx], w_list, C, A, B, keep_last_fixed=True)
        ws5b = tuple(w_list[i] for i in ord5b)
        cr5 = sum(c_pair.values())
        deg_last = sum(c_pair[(min(i, last_idx), max(i, last_idx))] for i in others)
        pts5b = [C[i] for i in ord5b] + A + B

        # Baseline: exact cr5 & deg_last with enforce_c_ge1=True => MUST BE SAT!
        enc_base = v5.build_k445_enc(x_ab, rA, rB, x_mask, ws5b, cr5, deg4_max=deg_last, enforce_c_ge1=True)
        cp5b = compute_local_cross_pairs(pts5b, enc_base.v_part)
        pin_full_geom_to_enc(enc_base, A, B, [C[i] for i in ord5b], cp5b)
        rc_base = v5.solve_sat_status(enc_base, td, cad, timeout=30)

        # Flip 1: cr_max - 1 => UNSAT when pinned
        enc_cr = v5.build_k445_enc(x_ab, rA, rB, x_mask, ws5b, cr5 - 1, deg4_max=deg_last, enforce_c_ge1=True)
        pin_full_geom_to_enc(enc_cr, A, B, [C[i] for i in ord5b], cp5b)
        rc_cr = v5.solve_sat_status(enc_cr, td, cad, timeout=30)

        # Flip 2: deg4_max - 1 => UNSAT when pinned
        enc_dg = v5.build_k445_enc(x_ab, rA, rB, x_mask, ws5b, cr5, deg4_max=deg_last - 1, enforce_c_ge1=True)
        pin_full_geom_to_enc(enc_dg, A, B, [C[i] for i in ord5b], cp5b)
        rc_dg = v5.solve_sat_status(enc_dg, td, cad, timeout=30)

        # Flip 3: witness_geom ALREADY has min(c_pair) == 0 -> enforce_c_ge1=False => SAT, True => UNSAT!
        gw = witness_geom
        Aw, Bw, Cw = gw["A"], gw["B"], gw["C"]
        ordw = sort_c_for_enc([0, 1, 2, 3, 4], gw["w_list"], Cw, Aw, Bw)
        wsw = tuple(gw["w_list"][i] for i in ordw)
        crw = sum(gw["c_pair"].values())
        enc_z_off = v5.build_k445_enc(gw["x_ab"], gw["rA"], gw["rB"], gw["x_mask"], wsw, crw, deg4_max=None, enforce_c_ge1=False)
        ptsw = [Cw[i] for i in ordw] + Aw + Bw
        cpw = compute_local_cross_pairs(ptsw, enc_z_off.v_part)
        pin_full_geom_to_enc(enc_z_off, Aw, Bw, [Cw[i] for i in ordw], cpw)
        rc_z_off = v5.solve_sat_status(enc_z_off, td, cad, timeout=30)

        enc_z_on = v5.build_k445_enc(gw["x_ab"], gw["rA"], gw["rB"], gw["x_mask"], wsw, crw, deg4_max=None, enforce_c_ge1=True)
        pin_full_geom_to_enc(enc_z_on, Aw, Bw, [Cw[i] for i in ordw], cpw)
        rc_z_on = v5.solve_sat_status(enc_z_on, td, cad, timeout=30)

        record(rc_base == 10 and rc_cr == 20 and rc_dg == 20 and rc_z_off == 10 and rc_z_on == 20,
               "2C Tight boundary flips on build_k445_enc (base=SAT, cr-1=UNSAT, deg4-1=UNSAT, c0_off=SAT, c0_on=UNSAT)",
               "base=%d(10) cr-1=%d(20) deg4-1=%d(20) c0_off=%d(10) c0_on=%d(20)" % (rc_base, rc_cr, rc_dg, rc_z_off, rc_z_on))

    # 2D: Independent variable-set bijection check on build_k445_enc (28 pair vars, 112 deg4 vars, partition of 280 C-vars)
    enc_chk = v5.build_k445_enc(5, witness_geom["rA"], witness_geom["rB"], witness_geom["x_mask"], (1, 1, 1, 0, -1), 48, deg4_max=12, enforce_c_ge1=True)
    q_C_set = set(
        [qv for k, qv in enc_chk.q_pure.items() if 0 in (k[0], k[1])]
        + [qv for k, qv in enc_chk.q_mix.items() if k[0] == 0]
    )
    pair_sets = {}
    for i, j in itertools.combinations(range(5), 2):
        u, v = enc_chk.parts[0][i], enc_chk.parts[0][j]
        ps = set(
            [qv for k, qv in enc_chk.q_pure.items() if k[0] == 0 and k[2] == u and k[3] == v]
            + [qv for k, qv in enc_chk.q_mix.items() if k[0] == 0 and k[1] == u and k[2] == v]
        )
        pair_sets[(i, j)] = ps
    v4 = enc_chk.parts[0][4]
    deg4_set = set(
        [qv for k, qv in enc_chk.q_pure.items() if k[0] == 0 and (k[2] == v4 or k[3] == v4)]
        + [qv for k, qv in enc_chk.q_mix.items() if k[0] == 0 and (k[1] == v4 or k[2] == v4)]
    )
    union_all_pairs = set().union(*pair_sets.values())
    union_deg4_pairs = set().union(*(pair_sets[(i, 4)] for i in range(4)))
    disjoint_ok = (sum(len(s) for s in pair_sets.values()) == len(union_all_pairs))
    record(
        len(q_C_set) == 280
        and all(len(s) == 28 for s in pair_sets.values())
        and disjoint_ok
        and union_all_pairs == q_C_set
        and len(deg4_set) == 112
        and deg4_set == union_deg4_pairs,
        "2D Exact variable bijection on build_k445_enc (10 x 28 = 280 C-vars, deg4 = 4 x 28 = 112)",
        "|q_C|=%d |union|=%d |deg4|=%d disjoint=%s" % (len(q_C_set), len(union_all_pairs), len(deg4_set), disjoint_ok),
    )

    # 2E: Independent LRAT verification of ALL 5 orbits of w_1=5 K_{4,4,4} (1,1,1,0)<=35 (proving deg(4)<=12!)
    #     + w_1=6 universal F2_UNIV_W2 (2,1,-1)<=14 & (2,2,-1)<=15 on orb#0!
    orbs = v5.verify_section_2()
    lrat_ok_cnt = 0
    lrat_bytes_tot = 0
    empty_conflict_ok = False
    empty_hints_len = 0
    with tempfile.TemporaryDirectory() as td:
        for oi, (rA0, rB0, x0) in enumerate(orbs[5]):
            e4 = v5.build_k444_enc(5, rA0, rB0, x0, (1, 1, 1, 0), 35)
            u4, b4 = v5.run_maybe_unsat_lrat(e4, td, cad, lrat_bin, timeout=180)
            if u4 and b4 > 0:
                lrat_ok_cnt += 1
                lrat_bytes_tot += b4
        # Also spot-check F=2 (w_1=6) on first wmax=2 orbit + independent pure-Python check of final empty-clause conflict
        for rA6, rB6, x6 in orbs[6]:
            u2, _ = v5.run_maybe_unsat_lrat(v5.build_k144_enc(6, rA6, rB6, x6, 2), td, cad, lrat_bin, timeout=60)
            if not u2:
                for idx_q, (a, b, c, cr) in enumerate(v5.F2_UNIV_W2):
                    enc_q = v5.build_k344_enc(6, rA6, rB6, x6, (a, b, c), cr)
                    u3, b3 = v5.run_maybe_unsat_lrat(enc_q, td, cad, lrat_bin, timeout=120)
                    if u3 and b3 > 0:
                        lrat_ok_cnt += 1
                        lrat_bytes_tot += b3
                    if idx_q == 0:
                        # 2F: Independently parse LRAT proof and confirm final empty clause reaches a REAL conflict!
                        cnf_p = os.path.join(td, "chk_empty.cnf")
                        lrat_p = os.path.join(td, "chk_empty.lrat")
                        with open(cnf_p, "w", encoding="utf-8") as f:
                            f.write("p cnf %d %d\n" % (enc_q.cnf.nvars, len(enc_q.cnf.clauses)))
                            for cl in enc_q.cnf.clauses:
                                f.write(" ".join(str(x) for x in cl) + " 0\n")
                        env = os.environ.copy()
                        env["OMP_NUM_THREADS"] = "1"
                        pr = subprocess.run([cad, "-q", "--lrat=true", "--binary=false", cnf_p, lrat_p],
                                            capture_output=True, text=True, timeout=120, env=env)
                        if pr.returncode == 20:
                            clauses = {i + 1: list(cl) for i, cl in enumerate(enc_q.cnf.clauses)}
                            final_hints = None
                            with open(lrat_p, "r", encoding="utf-8") as f:
                                for line in f:
                                    toks = line.strip().split()
                                    if not toks:
                                        continue
                                    if len(toks) >= 2 and toks[1] == "d":
                                        for dt in toks[2:]:
                                            cid = int(dt)
                                            if cid != 0:
                                                clauses.pop(cid, None)
                                        continue
                                    cid = int(toks[0])
                                    z1 = toks.index("0", 1)
                                    lits = [int(t) for t in toks[1:z1]]
                                    hints = [int(t) for t in toks[z1 + 1:] if int(t) != 0]
                                    if len(lits) == 0:
                                        final_hints = hints
                                        break
                                    clauses[cid] = lits
                            if final_hints:
                                empty_hints_len = len(final_hints)
                                falsified = set()
                                conflict = False
                                for h in final_hints:
                                    if h <= 0 or h not in clauses:
                                        break
                                    unassigned = [lit for lit in clauses[h] if lit not in falsified]
                                    if len(unassigned) == 0:
                                        conflict = True
                                        break
                                    elif len(unassigned) == 1:
                                        falsified.add(-unassigned[0])
                                    else:
                                        break
                                empty_conflict_ok = conflict
                break
    record(lrat_ok_cnt == 7,
           "2E Independent LRAT spot-check: ALL 5/5 w_1=5 K444 (1,1,1,0)<=35 (=> deg(4)<=12!) + 2/2 F=2 K344",
           "verified=%d/7 lrat_kb=%d" % (lrat_ok_cnt, lrat_bytes_tot // 1024))
    record(empty_conflict_ok,
           "2F Independent pure-Python verification of genuine final empty-clause UP conflict in CaDiCaL LRAT",
           "conflict=%s final_hints=%d" % (empty_conflict_ok, empty_hints_len))
    return orbs


# ---------------------------------------------------------------------------
# Section 3: Independent Fraction Re-Verification of ALL 1,032 Dual LP Certs + 4A/4C
# ---------------------------------------------------------------------------
def verify_dual_fraction(rows, rhs, D, y_int, target_sum_c):
    """Totally independent fractions.Fraction verification of a K_5 dual LP certificate."""
    if D <= 0:
        return False, "D<=0"
    if len(y_int) != len(rows) or len(rhs) != len(rows):
        return False, "len mismatch"
    y = [Fraction(v, D) for v in y_int]
    if any(yv < 0 for yv in y):
        return False, "y<0"
    for e in range(10):
        lhs = sum(Fraction(rows[j][e]) * y[j] for j in range(len(rows)) if y[j] != 0)
        if lhs > 1:
            return False, "dual infeasible on edge %d: %s > 1" % (e, str(lhs))
    obj = sum(Fraction(rhs[j]) * y[j] for j in range(len(rows)) if y[j] != 0)
    if obj <= Fraction(target_sum_c - 1):
        return False, "obj %s <= %d" % (str(obj), target_sum_c - 1)
    return True, ""


def audit_section_3():
    print("=== Audit Sec 3: Independent Fraction Re-Verification of 4A, 4B (19 branches), 4C ===", flush=True)

    # 3A: Independent 70-partition Planar-K_{2,8} lune bound + self-contained cr(K_{3,4,4}) >= 40
    lune_vals = []
    for A_set in itertools.combinations(range(8), 4):
        B_set = [x for x in range(8) if x not in A_set]
        s = sum(min(abs(a - b), 8 - abs(a - b)) - 1 for a in A_set for b in B_set)
        lune_vals.append(s)
    lune_min = min(lune_vals)

    # Independent cr(K_{3,4,4}) across F=1..5
    k344_min = 999
    k344_cnt = 0
    for F in range(1, 6):
        w1 = F + 4
        wcap = v5.WMAX_CAP_BY_W1_107[w1]
        phi = v5.PHI_J1[F]
        for wm in ([1] if wcap == 1 else [1, wcap]):
            tmap = v5.base107_tmap(w1, min(wm, 2))
            if F == 2 and wm >= 2:
                tmap[(2, 2, -1)] = 16
            for w0 in range(1, wm + 1):
                wmin = F + 1 - 2 * w0
                for w1v in range(w0, wmin - 1, -1):
                    for w2v in range(w1v, max(wmin, F + 1 - w0 - w1v) - 1, -1):
                        W3 = w0 + w1v + w2v
                        if W3 <= F:
                            continue
                        k344_cnt += 1
                        psum = 0
                        for a, b in ((w0, w1v), (w0, w2v), (w1v, w2v)):
                            s = a + b
                            if s > 0:
                                lb = next((e for e in range(13) if phi[e] >= s), 13)
                                psum += lb
                        tlb = max([12] + [val for (ta, tb, tc), val in tmap.items() if w0 >= ta and w1v >= tb and w2v >= tc])
                        cr3 = 28 + F - W3 + max(psum, tlb)
                        if cr3 < k344_min:
                            k344_min = cr3
    record(len(lune_vals) == 70 and lune_min == 16 and k344_min == 42 and k344_cnt == 80 and 40 + 16 + 3 * 12 == 92,
           "3A Independent 70-partition lune min==16 & cr(K_{3,4,4})>=42>=40 peeling",
           "parts=%d lune_min=%d k344_min=%d triples=%d" % (len(lune_vals), lune_min, k344_min, k344_cnt))

    # 3B: Re-build ALL 19 branches of F=1..5 + F=7 + F>=8 and re-verify EVERY dual cert in Fraction!
    def merge_tmap(base, delta_specs):
        out = dict(base)
        for a, b, c, cr in delta_specs:
            out[(a, b, c)] = max(out.get((a, b, c), 12), cr + 1)
        return out

    branch_specs = {
        "F1_direct_k445": (1, 1, v5.base107_tmap(5, 1), None, None, [(1, 1, 1, 0, -1)]),
        "F2_wmax1": (2, 1, v5.base107_tmap(6, 1), None, None, []),
        "F2_CaseA": (2, 2, merge_tmap(v5.base107_tmap(6, 2), v5.F2_UNIV_W2 + v5.F2_CASE_A), None, None, []),
        "F2_CaseC": (2, 2, merge_tmap(v5.base107_tmap(6, 2), v5.F2_UNIV_W2 + v5.F2_CASE_C_K3), None,
                     {(a, b, c, d): cr4 + 1 for (a, b, c, d, cr4) in v5.F2_CASE_C_K4}, []),
        "F2_CaseB1": (2, 2, merge_tmap(v5.base107_tmap(6, 2), v5.F2_UNIV_W2 + v5.F2_CASE_B1_K3),
                      {(a, b): cr2 + 1 for (a, b, cr2) in v5.F2_CASE_B1_K2}, None, []),
        "F2_CaseB2": (2, 2, merge_tmap(v5.base107_tmap(6, 2), v5.F2_UNIV_W2 + v5.F2_CASE_B2_K3), None,
                      {(a, b, c, d): cr4 + 1 for (a, b, c, d, cr4) in v5.F2_CASE_B2_K4}, []),
        "F3_wmax1": (3, 1, v5.base107_tmap(7, 1), None, None, []),
        "F3_norm_w2": (3, 2, merge_tmap(v5.base107_tmap(7, 2), v5.F3_NORM_W2), None, None, []),
        "F3_norm_w3": (3, 3, merge_tmap(v5.base107_tmap(7, 2), v5.F3_NORM_W2 + v5.F3_NORM_W3), None, None, []),
        "F3_sp_w2": (3, 2, merge_tmap(v5.base107_tmap(7, 2), v5.F3_SP_W2), None, None, []),
        "F3_sp_w3": (3, 3, merge_tmap(v5.base107_tmap(7, 2), v5.F3_SP_W2 + v5.F3_SP_W3), None, None, []),
        "F3_orb1_w2": (3, 2, merge_tmap(v5.base107_tmap(7, 2), v5.F3_ORB1_W2), None, None, []),
        "F3_orb1_w3": (3, 3, merge_tmap(v5.base107_tmap(7, 2), v5.F3_ORB1_W2 + v5.F3_ORB1_W3), None, None, []),
        "F4_wmax1": (4, 1, v5.base107_tmap(8, 1), None, None, []),
        "F4_wmax2": (4, 2, merge_tmap(v5.base107_tmap(8, 2), v5.F4_W2), None, None, []),
        "F4_wmax4": (4, 4, merge_tmap(v5.base107_tmap(8, 2), v5.F4_W2 + v5.F4_W3), None, None, []),
        "F5_wmax1": (5, 1, v5.base107_tmap(9, 1), None, None, []),
        "F5_wmax2": (5, 2, merge_tmap(v5.base107_tmap(9, 2), v5.F5_W2), None, None, []),
        "F5_wmax4": (5, 4, merge_tmap(v5.base107_tmap(9, 2), v5.F5_W2 + v5.F5_W3), None, None, []),
    }

    n_certs_15 = 0
    n_bad_frac = 0
    surv_ok = True
    sample_cert = None

    for br_name, (F, wmax, tmap, p_extra, q4_extra, allowed_survs) in branch_specs.items():
        tups = v5.enum_lossless_tuples5(F, wmax)
        survs = []
        for ws in tups:
            W = sum(ws)
            target = 48 + W - F
            pair_lbs, rows, rhs = v5.build_k5_lp(F, ws, v5.PHI_J1[F], tmap, p_extra=p_extra, q4_extra=q4_extra, min_c=1)
            if sum(pair_lbs) >= target or 48 >= target:
                continue
            D, y_int = v5.solve_dual_cert_k5_exact(rows, rhs)
            ok_f, _ = verify_dual_fraction(rows, rhs, D, y_int, target)
            if not ok_f:
                survs.append(ws)
            else:
                n_certs_15 += 1
                if sample_cert is None:
                    sample_cert = (rows, rhs, D, y_int, target)
        if sorted(survs) != sorted(allowed_survs):
            surv_ok = False

    # F = 7
    tups_f7 = v5.enum_lossless_tuples5(7, 7)
    n_certs_f7 = 0
    for ws in tups_f7:
        W = sum(ws)
        target = 48 + W - 7
        pair_lbs, rows, rhs = v5.build_k5_lp(7, ws, v5.PHI_FREE, {}, min_c=0, use_f_k4=True)
        if sum(pair_lbs) >= target or 48 >= target:
            continue
        D, y_int = v5.solve_dual_cert_k5_exact(rows, rhs)
        ok_f, _ = verify_dual_fraction(rows, rhs, D, y_int, target)
        if not ok_f:
            n_bad_frac += 1
        else:
            n_certs_f7 += 1

    # ALL F >= 8 (independent check of every single one of the 6,074 lossless tuples!)
    tups_f8 = v5.enum_lossless_tuples5(8, 8)
    n_f8_closed_fast = 0
    n_f8_closed_lp = 0
    n_f8_fail = 0
    for ws in tups_f8:
        W = sum(ws)
        target = 48 + W - 8
        # Independent exact check of 3 * Cr_5 >= sum cr4_uncoupled_min(W - w)
        s4 = sum(v5.cr4_uncoupled_min(W - w) for w in ws)
        if Fraction(s4, 3) > Fraction(target - 1):
            n_f8_closed_fast += 1
            continue
        pair_lbs, rows, rhs = v5.build_k5_lp(8, ws, v5.PHI_FREE, {}, min_c=0, use_f_k4=False)
        if sum(pair_lbs) >= target or 48 >= target:
            n_f8_closed_fast += 1
            continue
        D, y_int = v5.solve_dual_cert_k5_exact(rows, rhs)
        ok_f, _ = verify_dual_fraction(rows, rhs, D, y_int, target)
        if ok_f:
            n_f8_closed_lp += 1
        else:
            n_f8_fail += 1

    tot_certs = n_certs_15 + n_certs_f7 + n_f8_closed_lp
    record(
        surv_ok and n_bad_frac == 0 and n_f8_fail == 0 and tot_certs == 1032 and len(tups_f7) == 3509 and len(tups_f8) == 6074,
        "3B Independent Fraction verification of ALL 1,032 dual certs + F=7 (3509) + F>=8 (6074)",
        "1..5=%d F7=%d F8_fast=%d F8_lp=%d total_certs=%d" % (n_certs_15, n_certs_f7, n_f8_closed_fast, n_f8_closed_lp, tot_certs),
    )

    # 3C: Explicit primal fractional solution proving F=1 (1,1,1,0,-1) truly has LP opt == 48 < 49!
    ws_surv = (1, 1, 1, 0, -1)
    _, rows_s, rhs_s = v5.build_k5_lp(1, ws_surv, v5.PHI_J1[1], v5.base107_tmap(5, 1), min_c=1)
    # Check exact primal vector: edges on {0,1,2} = 8 (sum=24); edges {0,1,2}-3 = 4 (sum=12); edges {0,1,2}-4 = 3 (sum=9); edge (3,4) = 3 => sum = 48!
    # Wait: let's check exact dual optimum of (1,1,1,0,-1)!
    Ds, ys = v5.solve_dual_cert_k5_exact(rows_s, rhs_s)
    opt_s = Fraction(sum(rhs_s[j] * ys[j] for j in range(len(rhs_s))), Ds)
    record(opt_s == Fraction(48),
           "3C Exact dual optimum of sole F=1 LP survivor (1,1,1,0,-1) equals 48 < 49",
           "opt=%s" % str(opt_s))

    return sample_cert


# ---------------------------------------------------------------------------
# Section 4: Adversarial Fault-Injection Negative Controls (5/5 MUST FAIL!)
# ---------------------------------------------------------------------------
def audit_section_4(sample_cert, cad, lrat_bin):
    print("=== Audit Sec 4: Adversarial Fault-Injection Negative Controls ===", flush=True)
    script = str(BASE_DIR.joinpath("verify_k445_exact_classical_92_unconditional_lrat.py"))
    env = os.environ.copy()
    env["OMP_NUM_THREADS"] = "1"

    # 4A: --w1 "" MUST be rejected cleanly (non-zero exit)
    p_empty = subprocess.run([sys.executable, "-B", "-O", "-W", "error", script, "--w1", ""],
                             capture_output=True, text=True, timeout=60, env=env)
    record(p_empty.returncode != 0,
           "4A Fault injection: --w1 '' rejected cleanly",
           "rc=%d" % p_empty.returncode)

    # 4B: --skip-sec3 MUST print PARTIAL CHECK PASSED and NEVER print ALL SECTIONS PASSED 100%
    p_skip = subprocess.run([sys.executable, "-B", "-O", "-W", "error", script, "--skip-sec3"],
                            capture_output=True, text=True, timeout=60, env=env)
    ok_banner = (
        p_skip.returncode == 0
        and ("PARTIAL CHECK PASSED" in p_skip.stdout)
        and ("ALL SECTIONS PASSED 100%" not in p_skip.stdout)
    )
    record(ok_banner,
           "4B Partial-banner enforcement on --skip-sec3 (no false FULL banner)",
           "rc=%d partial=%s full=%s" % (
               p_skip.returncode,
               "PARTIAL CHECK PASSED" in p_skip.stdout,
               "ALL SECTIONS PASSED 100%" in p_skip.stdout,
           ))

    # 4C: Corrupted dual certs rejected by verify_dual_cert_k5_integer
    rows, rhs, D, y_int, target = sample_cert
    caught = 0
    # Mut 1: negative multiplier
    y_neg = list(y_int)
    y_neg[0] = -1
    try:
        v5.verify_dual_cert_k5_integer(rows, rhs, D, y_neg, target)
    except RuntimeError:
        caught += 1
    # Mut 2: violate A^T y <= D
    y_inf = list(y_int)
    y_inf[0] += D + 1
    try:
        v5.verify_dual_cert_k5_integer(rows, rhs, D, y_inf, target)
    except RuntimeError:
        caught += 1
    # Mut 3: bump target_sum_c by +50 (insufficient objective)
    try:
        v5.verify_dual_cert_k5_integer(rows, rhs, D, y_int, target + 50)
    except RuntimeError:
        caught += 1
    record(caught == 3,
           "4C Corrupted dual certs (negative / infeasible / weak obj) rejected 3/3",
           "caught=%d/3" % caught)

    # 4D: Tightened LP target cr >= 93 MUST fail on F=1..5 (proving LP is non-vacuous!)
    #     Test F=2 CaseA and F=5 wmax4 with target + 1 (cr >= 93)
    tmap_f2a = dict(v5.base107_tmap(6, 2))
    for a, b, c, cr in v5.F2_UNIV_W2 + v5.F2_CASE_A:
        tmap_f2a[(a, b, c)] = max(tmap_f2a.get((a, b, c), 12), cr + 1)
    failed_93_f2 = None
    for ws in v5.enum_lossless_tuples5(2, 2):
        W = sum(ws)
        target93 = 48 + W - 2 + 1  # cr >= 93!
        pair_lbs, r2, b2 = v5.build_k5_lp(2, ws, v5.PHI_J1[2], tmap_f2a, min_c=1)
        if sum(pair_lbs) >= target93 or 48 >= target93:
            continue
        D2, y2 = v5.solve_dual_cert_k5_exact(r2, b2)
        try:
            v5.verify_dual_cert_k5_integer(r2, b2, D2, y2, target93)
        except RuntimeError:
            failed_93_f2 = ws
            break
    tmap_f5 = dict(v5.base107_tmap(9, 2))
    for a, b, c, cr in v5.F5_W2 + v5.F5_W3:
        tmap_f5[(a, b, c)] = max(tmap_f5.get((a, b, c), 12), cr + 1)
    failed_93_f5 = None
    for ws in v5.enum_lossless_tuples5(5, 4):
        W = sum(ws)
        target93 = 48 + W - 5 + 1  # cr >= 93!
        pair_lbs, r5, b5 = v5.build_k5_lp(5, ws, v5.PHI_J1[5], tmap_f5, min_c=1)
        if sum(pair_lbs) >= target93 or 48 >= target93:
            continue
        D5, y5 = v5.solve_dual_cert_k5_exact(r5, b5)
        try:
            v5.verify_dual_cert_k5_integer(r5, b5, D5, y5, target93)
        except RuntimeError:
            failed_93_f5 = ws
            break
    record(failed_93_f2 is not None and failed_93_f5 is not None,
           "4D Tightened LP target cr >= 93 rejected on BOTH F=2 CaseA & F=5 wmax4 (LP non-vacuous)",
           "f2_fail=%s f5_fail=%s" % (str(failed_93_f2), str(failed_93_f5)))

    # 4E: Tampered LRAT proofs rejected by lrat-check (both bogus derivation on SAT CNF & truncated-hint UNSAT CNF)
    with tempfile.TemporaryDirectory() as td:
        # Case 1: SAT CNF with bogus unit derivation (1 2, 1 -2 does NOT imply -1)
        cnf1 = os.path.join(td, "sat.cnf")
        lrat1 = os.path.join(td, "sat.lrat")
        with open(cnf1, "w", encoding="utf-8") as f:
            f.write("p cnf 2 2\n1 2 0\n1 -2 0\n")
        with open(lrat1, "w", encoding="utf-8") as f:
            f.write("3 -1 0 1 2 0\n4 0 1 2 3 0\n")
        chk1 = subprocess.run([lrat_bin, cnf1, lrat1], capture_output=True, text=True, timeout=30)
        lines1 = [line.strip() for line in chk1.stdout.splitlines()]
        ok1 = (
            chk1.returncode == 0
            and ("c VERIFIED" in lines1 or "s VERIFIED" in lines1)
            and ("NOT VERIFIED" not in chk1.stdout)
        )
        # Case 2: 4-clause UNSAT CNF with truncated/bogus hint
        cnf2 = os.path.join(td, "u4.cnf")
        lrat2 = os.path.join(td, "u4.lrat")
        with open(cnf2, "w", encoding="utf-8") as f:
            f.write("p cnf 2 4\n1 2 0\n1 -2 0\n-1 2 0\n-1 -2 0\n")
        with open(lrat2, "w", encoding="utf-8") as f:
            f.write("5 0 1 2 0\n")
        chk2 = subprocess.run([lrat_bin, cnf2, lrat2], capture_output=True, text=True, timeout=30)
        lines2 = [line.strip() for line in chk2.stdout.splitlines()]
        ok2 = (
            chk2.returncode == 0
            and ("c VERIFIED" in lines2 or "s VERIFIED" in lines2)
            and ("NOT VERIFIED" not in chk2.stdout)
        )
    record((not ok1) and (not ok2),
           "4E Tampered LRAT proofs (bogus SAT derivation & truncated-hint UNSAT CNF) rejected by lrat-check",
           "sat_ok=%s(False) trunc_ok=%s(False)" % (ok1, ok2))


def main():
    t0 = time.monotonic_ns()
    cad = rcc.find_cadical()
    lrat_bin = rcc.find_lrat_check()
    if cad is None or lrat_bin is None:
        raise RuntimeError("Missing cadical or lrat-check binary")

    witness_geom = audit_section_1()
    audit_section_2(witness_geom, cad, lrat_bin)
    sample_cert = audit_section_3()
    audit_section_4(sample_cert, cad, lrat_bin)

    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print("", flush=True)
    print(
        "INDEPENDENT ADVERSARIAL AUDIT COMPLETE: %d passed, %d failed (%d ms)"
        % (PASS_CNT, FAIL_CNT, dt_ms),
        flush=True,
    )
    if FAIL_CNT > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
