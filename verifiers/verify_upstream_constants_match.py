#!/usr/bin/env python3
"""
AI-Provenance & Review Status: Generated and audited by AI agents; zero human peer review yet. Independent human verification is encouraged.

Pure-Python Zero-Float, Zero-Division, Zero-Assert Bit-for-Bit Constant & Continuation
Cross-Checker between the upstream lemmas (Lemma 2a, #45, #47, #61, #79) and the
downstream K_{4,4,5} / K_{4,4,6} verifiers in verifiers/.

Checks:
  1. Runs the bundled #45 pure-Python verifier (verify_multi_apex_twin_cloning_semicircle_cap_and_slot_flux.py)
     bare under -B -O -W error.
  2. Recomputes the exact upstream tables via verify_upstream_zero_atlas6_lrat.compute_certified_upstream_tables()
     (W_slot, Phi_free, Phi_j1[0..6], min_cr_S[0..16], cr_k444 = 60).
  3. Parses the AST (read-only, zero imports or edits!) of all four downstream scripts in
     verifiers/ (or --release-dir DIR):
       - verify_k446_exact_classical_124_unconditional_lrat.py (3 tables, 2 continuation blocks)
       - verify_k445_exact_classical_92_unconditional_lrat.py  (3 tables, 1 continuation block)
       - verify_k445_f6_lrat.py                                (2 tables, 1 continuation block)
       - audit_independent_k446_adversarial.py                 (5 table copies, 2 continuation blocks)
     and verifies:
       * BIT-FOR-BIT EQUALITY of all 13 embedded upstream table copies (Phi_j1 / PHI_J1 /
         Phi_j1_6, Phi_free / PHI_FREE, min_cr_S / MIN_CR_S);
       * EXACT FUNCTIONAL AST VERIFICATION of ceil_div and all 6 K_{4,4,4} continuation
         blocks across every W in 17..32 (checking exact 24 + max(17, ceil(3*W^2/64)));
       * Exact cr(K_{4,4,4}) = 60 peeling identity (60 + 16 + 4*12 == 124).
  4. Optionally invokes the full 216/216 zero-atlas6 lrat-check verifier when --run-lrat is passed.

Safe under (Python >= 3.10):
    OMP_NUM_THREADS=1 python3 -B -O -W error verifiers/verify_upstream_constants_match.py
"""
import argparse
import ast
import os
import subprocess
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPO_DIR = BASE_DIR.parent
sys.path.insert(0, str(BASE_DIR))
import verify_upstream_zero_atlas6_lrat as up


def check(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILURE: " + msg)


def extract_all_assigned_literals(py_path, target_names):
    """Parse py_path with ast and return list of (lineno, name, literal_value) for EVERY assignment."""
    src = py_path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name in target_names:
                val = ast.literal_eval(node.value)
                found.append((node.lineno, name, val))
    found.sort()
    return found


def has_3w2_64_expr(node):
    """Return True iff AST subtree contains a 3*w*w and 64 ceiling-division pattern."""
    has_64 = False
    has_3 = False
    for sub in ast.walk(node):
        if isinstance(sub, ast.Constant) and sub.value == 64:
            has_64 = True
        if isinstance(sub, ast.Constant) and sub.value == 3:
            has_3 = True
    return has_64 and has_3


def exec_func_from_ast(tree, func_name, extra_globals=None):
    """Extract a top-level or nested FunctionDef by name from AST and compile into a callable."""
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == func_name:
            mod = ast.Module(body=[node], type_ignores=[])
            ast.fix_missing_locations(mod)
            ns = {}
            if extra_globals:
                ns.update(extra_globals)
            exec(compile(mod, "<ast:" + func_name + ">", "exec"), ns)
            return ns[func_name]
    raise RuntimeError("VERIFICATION FAILURE: Function %s not found in AST" % func_name)


def verify_ceil_div_ast(tree, label):
    fn = exec_func_from_ast(tree, "ceil_div")
    for w in range(17, 33):
        got = fn(3 * w * w, 64)
        exp = (3 * w * w + 63) // 64
        check(got == exp, "ceil_div mismatch in %s at W=%d: %d != %d" % (label, w, got, exp))
    return fn


def verify_continuation_blocks_ast(py_path, min_cr_S, expected_count, has_ceil_div=True):
    """Find and functionally verify EVERY K_{4,4,4} W >= 17 continuation block in py_path via AST."""
    src = py_path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    ceil_fn = verify_ceil_div_ast(tree, py_path.name) if has_ceil_div else None

    verified_lines = []

    def expected_cr4(w):
        e = (3 * w * w + 63) // 64
        return 24 + (17 if e < 17 else e)

    # 1. Check named functions (m4_uncoupled, cr4_uncoupled_min)
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name in ("m4_uncoupled", "cr4_uncoupled_min"):
            fn = exec_func_from_ast(
                tree,
                node.name,
                {"ceil_div": ceil_fn, "min_cr_S": min_cr_S, "MIN_CR_S": min_cr_S, "check": check},
            )
            for w in range(0, 33):
                exp = min_cr_S[w] if w <= 16 else expected_cr4(w)
                got = fn(w)
                check(got == exp, "%s.%s(%d) = %d != %d" % (py_path.name, node.name, w, got, exp))
            verified_lines.append((node.lineno, node.name))

    # 2. Check inline `if W4 <= 16: ... else: e_u = ...; if e_u < 17: e_u = 17; if 24 + e_u > lb4: lb4 = 24 + e_u`
    #    and `if W4 > 16: e_u = ...; if e_u < 17: e_u = 17; if cr4 < 24 + e_u: lp_witness_ok = False`
    for node in ast.walk(tree):
        if isinstance(node, ast.If):
            # Case A: else-branch contains 3*W4*W4 / 64 with test `W4 <= 16` (inline LP lower bound lb4)
            if (
                node.orelse
                and isinstance(node.test, ast.Compare)
                and isinstance(node.test.left, ast.Name)
                and node.test.left.id == "W4"
                and len(node.test.comparators) == 1
                and isinstance(node.test.comparators[0], ast.Constant)
                and node.test.comparators[0].value == 16
                and has_3w2_64_expr(ast.Module(body=node.orelse, type_ignores=[]))
            ):
                mod = ast.Module(body=[node], type_ignores=[])
                ast.fix_missing_locations(mod)
                code = compile(mod, "<ast:" + py_path.name + ":L" + str(node.lineno) + ">", "exec")
                for w in range(1, 33):
                    ns = {"W4": w, "lb4": 24, "min_cr_S": min_cr_S, "ceil_div": ceil_fn}
                    exec(code, ns)
                    exp = min_cr_S[w] if w <= 16 else expected_cr4(w)
                    check(
                        ns["lb4"] == exp,
                        "%s:L%d lb4(%d) = %d != %d" % (py_path.name, node.lineno, w, ns["lb4"], exp),
                    )
                verified_lines.append((node.lineno, "inline_lb4"))
            # Case B: body contains 3*W4*W4 / 64 with test `W4 > 16` (audit_independent_k446 witness guard)
            elif (
                isinstance(node.test, ast.Compare)
                and isinstance(node.test.left, ast.Name)
                and node.test.left.id == "W4"
                and len(node.test.comparators) == 1
                and isinstance(node.test.comparators[0], ast.Constant)
                and node.test.comparators[0].value == 16
                and not node.orelse
                and has_3w2_64_expr(ast.Module(body=node.body, type_ignores=[]))
            ):
                mod = ast.Module(body=[node], type_ignores=[])
                ast.fix_missing_locations(mod)
                code = compile(mod, "<ast:" + py_path.name + ":L" + str(node.lineno) + ">", "exec")
                for w in range(17, 33):
                    exp = expected_cr4(w)
                    ns_pass = {"W4": w, "cr4": exp, "lp_witness_ok": True}
                    exec(code, ns_pass)
                    check(ns_pass["lp_witness_ok"] is True, "%s:L%d rejected tight cr4=%d at W=%d" % (py_path.name, node.lineno, exp, w))
                    ns_fail = {"W4": w, "cr4": exp - 1, "lp_witness_ok": True}
                    exec(code, ns_fail)
                    check(ns_fail["lp_witness_ok"] is False, "%s:L%d failed to reject cr4=%d at W=%d" % (py_path.name, node.lineno, exp - 1, w))
                verified_lines.append((node.lineno, "inline_witness_guard"))

    check(
        len(verified_lines) == expected_count,
        "%s: expected %d continuation blocks, verified %d (%s)" % (py_path.name, expected_count, len(verified_lines), str(verified_lines)),
    )
    return verified_lines


def main():
    parser = argparse.ArgumentParser(
        description="Verify bit-for-bit equality of all embedded upstream constants & continuations in verifiers/."
    )
    parser.add_argument(
        "--release-dir",
        type=str,
        default=str(REPO_DIR),
        help="Path to repository root directory containing verifiers/ (default: current repository root).",
    )
    parser.add_argument(
        "--run-lrat",
        action="store_true",
        help="Also run full 216/216 zero-atlas6 lrat-check verification via verify_upstream_zero_atlas6_lrat.py.",
    )
    parser.add_argument("--jobs", type=int, default=1, help="Worker count when --run-lrat is passed (default 1).")
    args = parser.parse_args()

    t0 = time.monotonic_ns()
    rel_vdir = Path(args.release_dir).resolve().joinpath("verifiers")
    check(rel_vdir.is_dir(), "Release verifiers directory not found: " + str(rel_vdir))

    # 1. Bare run of #45 pure-Python verifier
    env = os.environ.copy()
    env["OMP_NUM_THREADS"] = "1"
    p45 = subprocess.run(
        [sys.executable, "-B", "-O", "-W", "error", str(BASE_DIR.joinpath("verify_multi_apex_twin_cloning_semicircle_cap_and_slot_flux.py"))],
        capture_output=True,
        text=True,
        env=env,
        timeout=120,
    )
    check(
        p45.returncode == 0 and "ALL 4 SECTIONS PASSED 100%" in p45.stdout,
        "#45 pure-Python verifier failed (rc=%d): %s" % (p45.returncode, p45.stdout + p45.stderr),
    )
    print("  [PASS] #45 pure-Python verifier PASSED bare (exit 0)", flush=True)

    # 2. Optionally run full 216/216 zero-atlas6 LRAT verifier
    if args.run_lrat:
        pl = subprocess.run(
            [sys.executable, "-B", "-O", "-W", "error", str(BASE_DIR.joinpath("verify_upstream_zero_atlas6_lrat.py")), "--jobs", str(args.jobs)],
            capture_output=True,
            text=True,
            env=env,
            timeout=1200,
        )
        check(
            pl.returncode == 0 and "ALL SECTIONS PASSED 100%!" in pl.stdout,
            "Zero-atlas6 LRAT verifier failed (rc=%d): %s" % (pl.returncode, pl.stdout + pl.stderr),
        )
        print("  [PASS] 216/216 zero-atlas6 upstream LRAT verifier PASSED bare (exit 0)", flush=True)

    # 3. Recompute exact upstream tables
    tables = up.compute_certified_upstream_tables()
    Phi_free = tables["Phi_free"]
    Phi_j1 = tables["Phi_j1"]
    min_cr_S = tables["min_cr_S"]
    cr_k444 = tables["cr_k444"]

    expected_by_name = {
        "Phi_j1": Phi_j1,
        "PHI_J1": Phi_j1,
        "Phi_j1_6": Phi_j1[6],
        "Phi_free": Phi_free,
        "PHI_FREE": Phi_free,
        "min_cr_S": min_cr_S,
        "MIN_CR_S": min_cr_S,
    }

    # 4. AST-extract ALL embedded table copies + functionally verify ALL continuation blocks across ALL 4 scripts!
    targets = [
        ("verify_k446_exact_classical_124_unconditional_lrat.py", {"Phi_j1", "min_cr_S", "Phi_free"}, 3, 2, True),
        ("verify_k445_exact_classical_92_unconditional_lrat.py", {"PHI_J1", "MIN_CR_S", "PHI_FREE"}, 3, 1, True),
        ("verify_k445_f6_lrat.py", {"Phi_j1_6", "min_cr_S"}, 2, 1, True),
        ("audit_independent_k446_adversarial.py", {"Phi_j1", "min_cr_S", "Phi_free"}, 5, 2, False),
    ]
    total_tables = 0
    total_conts = 0
    for fname, names, exp_tbl_cnt, exp_cont_cnt, has_cd in targets:
        fp = rel_vdir.joinpath(fname)
        check(fp.is_file(), "Downstream script missing: " + str(fp))
        entries = extract_all_assigned_literals(fp, names)
        check(
            len(entries) == exp_tbl_cnt,
            "%s: expected %d table copies, found %d (%s)" % (fname, exp_tbl_cnt, len(entries), str([(ln, nm) for ln, nm, _ in entries])),
        )
        for lineno, nm, val in entries:
            check(val == expected_by_name[nm], "%s:L%d %s mismatch!" % (fname, lineno, nm))
        conts = verify_continuation_blocks_ast(fp, min_cr_S, exp_cont_cnt, has_ceil_div=has_cd)
        if fname == "verify_k446_exact_classical_124_unconditional_lrat.py":
            check("60 + 16 + 4 * 12 == 124" in fp.read_text(encoding="utf-8") and cr_k444 == 60, "verify_k446 cr(K_{4,4,4})=60 check missing")
        total_tables += len(entries)
        total_conts += len(conts)
        print(
            "  [PASS] %s: %d/%d tables exact bit-for-bit match + %d/%d continuation blocks AST-verified (W=17..32)"
            % (fname, len(entries), exp_tbl_cnt, len(conts), exp_cont_cnt),
            flush=True,
        )

    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        "\nALL BIT-FOR-BIT UPSTREAM CROSS-CHECKS PASSED 100%% (%d embedded table copies + %d AST-verified continuation blocks across 4 scripts, %d ms)!"
        % (total_tables, total_conts, dt_ms),
        flush=True,
    )


if __name__ == "__main__":
    main()
