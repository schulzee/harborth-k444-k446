#!/usr/bin/env python3
"""
AI-Provenance & Review Status: Generated and audited by AI agents; zero human peer review yet. Independent human verification is encouraged.

Standalone Zero-Float, Zero-True-Division, Zero-Assert, lrat-check VERIFIED
External Published Ground-Truth Calibration of the Good-Drawing Rotation-System + s2-j1 CNF Model.

Purpose:
  Calibrates the exact mathematical drawing-to-CNF encoding used in
  run_cegar_cadical_harborth.py / verify_k445_exact_classical_92_unconditional_lrat.py /
  verify_k446_exact_classical_124_unconditional_lrat.py against SEVENTEEN independent
  published classical crossing numbers completely outside our K_{4,4,k} proofs:

    - 7 Bipartite benchmarks (Kleitman 1970 / Zarankiewicz):
        K_{3,3}=1, K_{3,4}=2, K_{3,5}=4, K_{3,6}=6, K_{4,4}=4, K_{4,5}=8, K_{5,5}=16
        (ALL 7 completely unpinned -- zero symmetry breaking!).
    - 10 Tripartite benchmarks (Asano 1986; Kleitman 1970; Huang-Zhao 2008 / Ho 2009; Ho 2013; Ouyang 2025):
        K_{1,3,3}=3, K_{1,3,4}=6, K_{1,3,5}=10, K_{1,4,4}=12,
        K_{2,2,3}=2, K_{2,2,4}=4, K_{2,3,3}=7, K_{2,3,4}=12, K_{2,4,4}=20, K_{3,3,3}=15
        (8 completely unpinned; K_{1,4,4} and K_{2,4,4} with provably lossless SINGLE-PART
        lex symmetry breaking on part 2 only -- matching the single-part lex rule in
        verify_k445 / verify_k446 -- verified SAT and UNSAT on the identical base
        drawing-to-CNF axiom formula, differing only in the cardinality bound).

  For EVERY benchmark graph G with published classical crossing number cr(G):
    1. At bound k = cr(G): runs CaDiCaL, verifies SAT (rc == 10), parses the complete
       assignment, independently verifies 100% of CNF clauses are satisfied, and verifies
       the decoded crossing count equals cr(G) exactly.
    2. At bound k = cr(G) - 1: runs CaDiCaL with --lrat=true --binary=false, verifies UNSAT
       (rc == 20), and independently certifies the LRAT proof with lrat-check (rc == 0,
       exact line "c VERIFIED" or "s VERIFIED", "NOT VERIFIED" absent from both stdout and stderr).

Safe under:
    OMP_NUM_THREADS=1 python3 -B -O -W error verifiers/verify_cnf_model_external_ground_truth_calibration.py
"""
import itertools
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))
import run_cegar_cadical_harborth as rcc


def check(cond, msg):
    if not cond:
        raise RuntimeError("CALIBRATION FAILURE: " + msg)


# ---------------------------------------------------------------------------
# Exact CNF Builders (Same Axioms as verify_k445 / verify_k446 / rcc)
# ---------------------------------------------------------------------------
def build_bipartite_cnf(a, b, k_bound):
    """Bipartite rotation-system + opposite-rotation K_{2,3} parity + Hanani-Tutte K_{3,3} odd parity."""
    cnf = rcc.CNF()
    A = list(range(a))
    B = list(range(a, a + b))
    nbrs = [B for _ in range(a)] + [A for _ in range(b)]
    anchor = [nbrs[w][0] for w in range(a + b)]
    lin = [nbrs[w][1:] for w in range(a + b)]
    o_var = {}
    for w in range(a + b):
        L = lin[w]
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                o_var[(w, L[i], L[j])] = cnf.new_var()
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                for m in range(j + 1, len(L)):
                    ab = o_var[(w, L[i], L[j])]
                    ac = o_var[(w, L[i], L[m])]
                    bc = o_var[(w, L[j], L[m])]
                    cnf.add((-ab, -bc, ac))
                    cnf.add((ab, bc, -ac))

    t_var = {}

    def ori_lit(v, x, y, z):
        p, q, r = x, y, z
        flip = False
        if p > q:
            p, q = q, p
            flip = not flip
        if q > r:
            q, r = r, q
            flip = not flip
        if p > q:
            p, q = q, p
            flip = not flip
        if p == anchor[v]:
            lit = o_var[(v, q, r)]
        else:
            key = (v, p, q, r)
            lit = t_var.get(key)
            if lit is None:
                lit = cnf.new_var()
                t_var[key] = lit
                ab = o_var[(v, p, q)]
                ac = o_var[(v, p, r)]
                bc = o_var[(v, q, r)]
                cnf.add((-ab, -bc, lit))
                cnf.add((ab, bc, -lit))
                cnf.add((-ac, bc, -lit))
                cnf.add((ac, -bc, lit))
                cnf.add((-ab, ac, lit))
                cnf.add((ab, -ac, -lit))
        return -lit if flip else lit

    def add_xor_chain(lits, parity):
        cur = lits[0]
        for nxt in lits[1:-1]:
            nv = cnf.new_var()
            cnf.add_xor2(nv, cur, nxt)
            cur = nv
        last = lits[-1]
        if parity == 1:
            cnf.add((-cur, -last))
            cnf.add((cur, last))
        else:
            cnf.add((-cur, last))
            cnf.add((cur, -last))

    q_var = {}
    for a1, a2 in itertools.combinations(A, 2):
        for b1, b2 in itertools.combinations(B, 2):
            q_var[(a1, a2, b1, b2)] = cnf.new_var()

    # Exact K_{2,3} opposite-rotation parity equations
    for a1, a2 in itertools.combinations(A, 2):
        for b1, b2, b3 in itertools.combinations(B, 3):
            add_xor_chain(
                [
                    q_var[(a1, a2, b1, b2)],
                    q_var[(a1, a2, b1, b3)],
                    q_var[(a1, a2, b2, b3)],
                    ori_lit(a1, b1, b2, b3),
                    ori_lit(a2, b1, b2, b3),
                ],
                1,
            )
    for b1, b2 in itertools.combinations(B, 2):
        for a1, a2, a3 in itertools.combinations(A, 3):
            add_xor_chain(
                [
                    q_var[(a1, a2, b1, b2)],
                    q_var[(a1, a3, b1, b2)],
                    q_var[(a2, a3, b1, b2)],
                    ori_lit(b1, a1, a2, a3),
                    ori_lit(b2, a1, a2, a3),
                ],
                1,
            )
    # Hanani-Tutte K_{3,3} odd-crossing parity
    for A3 in itertools.combinations(A, 3):
        for B3 in itertools.combinations(B, 3):
            lits9 = [
                q_var[(a1, a2, b1, b2)]
                for a1, a2 in itertools.combinations(A3, 2)
                for b1, b2 in itertools.combinations(B3, 2)
            ]
            add_xor_chain(lits9, 1)

    q_list = list(q_var.values())
    cnf.add_atmost_totalizer(q_list, k_bound)
    return cnf, q_list


def build_tripartite_cnf(sizes, k_bound, lex_part=None):
    """Exact RotationEncoder + full witness-equality + Lemma J1 (s2-j1; ZERO atlas6).
    Optional lex_part applies add_lex_le strictly within ONE single part (keeping the other
    two parts fixed so neighbor index lists are invariant -- 100% lossless)."""
    enc = rcc.RotationEncoder(sizes, k_bound)
    for p1 in range(3):
        for p2 in range(p1 + 1, 3):
            p3 = 3 - p1 - p2
            for w in enc.parts[p3][1:]:
                for x1, x2 in itertools.combinations(enc.parts[p1], 2):
                    for y1, y2 in itertools.combinations(enc.parts[p2], 2):
                        enc.add_witness_eq(p1, p2, x1, x2, y1, y2, w)
    enc.add_lemma_j1_all()
    if lex_part is not None:
        vs = enc.parts[lex_part]
        for i in range(len(vs) - 1):
            enc.cnf.add_lex_le(enc.v_ovars[vs[i]], enc.v_ovars[vs[i + 1]])
    return enc.cnf, list(enc.all_q)


# ---------------------------------------------------------------------------
# Exact SAT Model Verification & UNSAT LRAT Verification
# ---------------------------------------------------------------------------
def write_dimacs(cnf, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write("p cnf %d %d\n" % (cnf.nvars, len(cnf.clauses)))
        for cl in cnf.clauses:
            f.write(" ".join(str(x) for x in cl) + " 0\n")


def run_sat_and_verify_model(cnf, q_list, expected_cr, cad, timeout=120):
    """Verify SAT, parse assignment, check 100% of clauses satisfied, and check crossing count == expected_cr."""
    t0 = time.monotonic_ns()
    with tempfile.TemporaryDirectory() as td:
        cnf_p = os.path.join(td, "sat.cnf")
        write_dimacs(cnf, cnf_p)
        env = os.environ.copy()
        env["OMP_NUM_THREADS"] = "1"
        pr = subprocess.run(
            [cad, "--modelalllits=true", cnf_p],
            capture_output=True,
            text=True,
            timeout=timeout,
            env=env,
        )
        check(pr.returncode == 10, "Expected SAT (rc=10) at cr=%d, got rc=%d" % (expected_cr, pr.returncode))
        assign = {}
        for line in pr.stdout.splitlines():
            if line.startswith("v "):
                for tok in line[2:].split():
                    lit = int(tok)
                    if lit == 0:
                        continue
                    assign[abs(lit)] = lit > 0
        check(len(assign) >= cnf.nvars, "Incomplete SAT model: %d < %d" % (len(assign), cnf.nvars))
        for ci, cl in enumerate(cnf.clauses):
            sat_cl = False
            for lit in cl:
                val = assign[abs(lit)]
                if (lit > 0 and val) or (lit < 0 and not val):
                    sat_cl = True
                    break
            check(sat_cl, "Decoded SAT model falsified clause #%d" % ci)
        cr_model = sum(1 for qv in q_list if assign[qv])
        check(
            cr_model == expected_cr,
            "Decoded SAT model crossing count mismatch: got %d, expected %d" % (cr_model, expected_cr),
        )
    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    return cr_model, dt_ms


def lrat_output_verified(rc, stdout, stderr):
    """Exact-line lrat-check acceptance predicate checking BOTH stdout and stderr."""
    lines = [line.strip() for line in stdout.splitlines()]
    return (
        rc == 0
        and ("c VERIFIED" in lines or "s VERIFIED" in lines)
        and ("NOT VERIFIED" not in stdout)
        and ("NOT VERIFIED" not in stderr)
    )


def verify_lrat_parser_self_tests():
    """Inline self-test ensuring exact-line lrat-check parser rejects spoofed/stderr-failed outputs."""
    check(lrat_output_verified(0, "c VERIFIED\n", ""), "Parser self-test: valid c VERIFIED failed")
    check(lrat_output_verified(0, "s VERIFIED\n", ""), "Parser self-test: valid s VERIFIED failed")
    check(not lrat_output_verified(0, "c VERIFIED_FAKE\n", ""), "Parser self-test: accepted c VERIFIED_FAKE")
    check(not lrat_output_verified(0, "c VERIFIED\n", "c NOT VERIFIED\n"), "Parser self-test: accepted stderr NOT VERIFIED")
    check(not lrat_output_verified(0, "c VERIFIED\nc NOT VERIFIED\n", ""), "Parser self-test: accepted stdout NOT VERIFIED")
    check(not lrat_output_verified(1, "c VERIFIED\n", ""), "Parser self-test: accepted nonzero rc")


def run_unsat_and_verify_lrat(cnf, cad, lrat_bin, timeout=180):
    """Verify UNSAT via CaDiCaL LRAT + independent lrat-check exact-line verification."""
    t0 = time.monotonic_ns()
    with tempfile.TemporaryDirectory() as td:
        cnf_p = os.path.join(td, "unsat.cnf")
        lrat_p = os.path.join(td, "unsat.lrat")
        write_dimacs(cnf, cnf_p)
        env = os.environ.copy()
        env["OMP_NUM_THREADS"] = "1"
        pr = subprocess.run(
            [cad, "-q", "--lrat=true", "--binary=false", cnf_p, lrat_p],
            capture_output=True,
            text=True,
            timeout=timeout,
            env=env,
        )
        check(pr.returncode == 20, "Expected UNSAT (rc=20), got rc=%d" % pr.returncode)
        lrat_bytes = os.path.getsize(lrat_p)
        chk = subprocess.run([lrat_bin, cnf_p, lrat_p], capture_output=True, text=True, timeout=600)
        lrat_ok = lrat_output_verified(chk.returncode, chk.stdout, chk.stderr)
        check(lrat_ok, "lrat-check FAILED (rc=%d): %s" % (chk.returncode, chk.stdout + chk.stderr))
    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    return lrat_bytes, dt_ms


def main():
    t_all = time.monotonic_ns()
    cad = rcc.find_cadical()
    lrat_bin = rcc.find_lrat_check()
    check(cad is not None and lrat_bin is not None, "Missing cadical or lrat-check binary")
    verify_lrat_parser_self_tests()
    print("  [PASS] Inline lrat-check parser self-tests (6/6: rejects c VERIFIED_FAKE & stderr NOT VERIFIED)", flush=True)

    print("=== Section 1: Published Bipartite Ground-Truth Calibration (Kleitman 1970, 7/7 Unpinned) ===", flush=True)
    bip_specs = [
        ("K_{3,3}", 3, 3, 1, "Kleitman 1970 / Turan"),
        ("K_{3,4}", 3, 4, 2, "Kleitman 1970"),
        ("K_{3,5}", 3, 5, 4, "Kleitman 1970"),
        ("K_{3,6}", 3, 6, 6, "Kleitman 1970"),
        ("K_{4,4}", 4, 4, 4, "Kleitman 1970"),
        ("K_{4,5}", 4, 5, 8, "Kleitman 1970"),
        ("K_{5,5}", 5, 5, 16, "Kleitman 1970"),
    ]
    tot_lrat_bytes = 0
    tot_verified = 0
    for name, a, b, cr_pub, ref in bip_specs:
        check(rcc.Z_fn(a, b) == cr_pub, "Published Z mismatch on " + name)
        cnf_sat, q_sat = build_bipartite_cnf(a, b, cr_pub)
        cr_mod, ms_sat = run_sat_and_verify_model(cnf_sat, q_sat, cr_pub, cad, timeout=120)
        cnf_uns, _ = build_bipartite_cnf(a, b, cr_pub - 1)
        lb, ms_uns = run_unsat_and_verify_lrat(cnf_uns, cad, lrat_bin, timeout=180)
        tot_lrat_bytes += lb
        tot_verified += 1
        print(
            "  [PASS] %-9s cr=%2d (%s) | unpinned | SAT@%d model_cr==%d (%d vars, %d cls, %d ms) | UNSAT@%d lrat-check VERIFIED (%d KB, %d ms)"
            % (name, cr_pub, ref, cr_pub, cr_mod, cnf_sat.nvars, len(cnf_sat.clauses), ms_sat, cr_pub - 1, lb // 1024, ms_uns),
            flush=True,
        )

    print("=== Section 2: Published Tripartite Ground-Truth Calibration (Asano/Kleitman/Huang-Zhao/Ho/Ouyang, 10/10 s2-j1) ===", flush=True)
    tri_specs = [
        ("K_{1,3,3}", (1, 3, 3), 3, None, "Asano 1986"),
        ("K_{1,3,4}", (1, 3, 4), 6, None, "Asano 1986"),
        ("K_{1,3,5}", (1, 3, 5), 10, None, "Asano 1986"),
        ("K_{1,4,4}", (1, 4, 4), 12, 2, "Huang-Zhao 2008 / Ho 2009"),
        ("K_{2,2,3}", (2, 2, 3), 2, None, "Kleitman 1970 (K_{4,3} subset K_{2,2,3})"),
        ("K_{2,2,4}", (2, 2, 4), 4, None, "Kleitman 1970 (K_{4,4} subset K_{2,2,4})"),
        ("K_{2,3,3}", (2, 3, 3), 7, None, "Asano 1986"),
        ("K_{2,3,4}", (2, 3, 4), 12, None, "Asano 1986"),
        ("K_{2,4,4}", (2, 4, 4), 20, 2, "Ho 2013"),
        ("K_{3,3,3}", (3, 3, 3), 15, None, "Ouyang 2025 (BMMSS 48, Art. 84)"),
    ]
    for name, sizes, cr_pub, lex_part, ref in tri_specs:
        check(rcc.H_fn(sizes) == cr_pub, "Published H mismatch on " + name)
        mode = ("single-lex-p%d" % lex_part) if lex_part is not None else "unpinned"
        cnf_sat, q_sat = build_tripartite_cnf(sizes, cr_pub, lex_part=lex_part)
        cr_mod, ms_sat = run_sat_and_verify_model(cnf_sat, q_sat, cr_pub, cad, timeout=120)
        cnf_uns, _ = build_tripartite_cnf(sizes, cr_pub - 1, lex_part=lex_part)
        lb, ms_uns = run_unsat_and_verify_lrat(cnf_uns, cad, lrat_bin, timeout=240)
        tot_lrat_bytes += lb
        tot_verified += 1
        print(
            "  [PASS] %-9s cr=%2d (%s) | %-15s | SAT@%d model_cr==%d (%d vars, %d cls, %d ms) | UNSAT@%d lrat-check VERIFIED (%d KB, %d ms)"
            % (name, cr_pub, ref, mode, cr_pub, cr_mod, cnf_sat.nvars, len(cnf_sat.clauses), ms_sat, cr_pub - 1, lb // 1024, ms_uns),
            flush=True,
        )

    dt_all = (time.monotonic_ns() - t_all) // 1_000_000
    print("", flush=True)
    print(
        "ALL %d/%d EXTERNAL PUBLISHED GROUND-TRUTH CALIBRATIONS PASSED 100%%! "
        "(17/17 exact SAT models verified + 17/17 UNSAT lrat-check VERIFIED, %d KB LRAT, %d ms)"
        % (tot_verified, len(bip_specs) + len(tri_specs), tot_lrat_bytes // 1024, dt_all),
        flush=True,
    )


if __name__ == "__main__":
    main()
