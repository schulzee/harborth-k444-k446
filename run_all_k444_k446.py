#!/usr/bin/env python3
"""
AI-Provenance & Review Status: Generated and audited by AI agents; zero human peer review yet. Independent human verification is encouraged.

Unified Fail-Closed Verification Runner for:
  Unconditional Classical Crossing Numbers cr(K_{4,4,4}) = 60, cr(K_{4,4,5}) = 92,
  and cr(K_{4,4,6}) = 124 (harborth-k444-k446 v1.0.0)

Modes:
  --fast (default, < 15s):
      1. Inline AST hygiene check (zero assert, zero float, zero true division '/')
         across this runner and all 9 LRAT/constant/cleanroom/calibration/audit scripts.
      2. verifiers/verify_upstream_constants_match.py:
           - Runs #45 pure-Python copositivity verifier bare
           - Verifies 13/13 embedded upstream table copies + 6/6 AST continuation blocks
      3. verifiers/verify_upstream_zero_atlas6_lrat.py --skip-lrat
      4. verifiers/verify_k446_exact_classical_124_unconditional_lrat.py --skip-sec3
      5. verifiers/verify_k445_exact_classical_92_unconditional_lrat.py --skip-sec3
      6. verifiers/verify_k445_f6_lrat.py --skip-sec3

  --full (--jobs N, default 2; ~58 min on 2 cores):
      Runs steps 1-2 above plus the COMPLETE 9,098 / 9,098 lrat-check VERIFIED
      proof chain (216 upstream + 4,774 K_{4,4,6} + 2,285 K_{4,4,5} F!=6 + 1,823 K_{4,4,5} F=6)
      and all 3,240 exact integer dual LP certificates.

Optional Add-Ons (combinable with --fast or --full):
  --check-sha256       Strictly verify SHA256SUMS manifest (exact inventory, zero symlinks/strays)
  --with-calibration   Run 17/17 external published ground-truth CNF calibration (~2 min)
  --with-cleanroom     Run 50/50 independent second-encoder cross-verification (~10 min)

Safe under (Python >= 3.10):
    OMP_NUM_THREADS=1 python3 -B -O -W error run_all_k444_k446.py --fast
    OMP_NUM_THREADS=1 python3 -B -O -W error run_all_k444_k446.py --full --jobs 2
"""
import argparse
import ast
import hashlib
import os
import re
import subprocess
import sys
import time
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
VERIFIERS_DIR = REPO_DIR.joinpath("verifiers")

STRICT_AST_SCRIPTS = [
    "run_all_k444_k446.py",
    "verifiers/verify_upstream_zero_atlas6_lrat.py",
    "verifiers/verify_upstream_constants_match.py",
    "verifiers/verify_k446_exact_classical_124_unconditional_lrat.py",
    "verifiers/verify_k445_exact_classical_92_unconditional_lrat.py",
    "verifiers/verify_k445_f6_lrat.py",
    "verifiers/verify_cleanroom_second_encoder_k445_k446.py",
    "verifiers/verify_cnf_model_external_ground_truth_calibration.py",
    "verifiers/audit_independent_k445_adversarial.py",
    "verifiers/audit_independent_k446_adversarial.py",
]


def check(cond, msg):
    if not cond:
        raise RuntimeError("RUNNER VERIFICATION FAILURE: " + msg)


def verify_sha256sums():
    """Fail-closed verification of SHA256SUMS against physical repository files (excluding .git/)."""
    manifest = REPO_DIR.joinpath("SHA256SUMS")
    check(manifest.is_file() and not manifest.is_symlink(), "SHA256SUMS missing or is a symlink")
    raw_lines = manifest.read_text(encoding="utf-8").splitlines()
    entries = {}
    for lineno, line in enumerate(raw_lines, 1):
        if not line.strip():
            continue
        m = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        check(m is not None, "Malformed SHA256SUMS line %d: %r" % (lineno, line))
        digest, rel = m.group(1), m.group(2)
        check(rel not in entries, "Duplicate SHA256SUMS entry: " + rel)
        check(not rel.startswith("/") and ".." not in Path(rel).parts, "Unsafe SHA256SUMS path: " + rel)
        entries[rel] = digest
    check(len(entries) > 0, "SHA256SUMS is empty")

    physical = set()
    for dirpath, dirnames, filenames in os.walk(REPO_DIR, followlinks=False):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for d in dirnames:
            dp = Path(dirpath).joinpath(d)
            check(not dp.is_symlink(), "Symlink directory rejected: " + str(dp))
        for fn in filenames:
            fp = Path(dirpath).joinpath(fn)
            check(not fp.is_symlink(), "Symlink file rejected: " + str(fp))
            rel = fp.relative_to(REPO_DIR).as_posix()
            if rel == "SHA256SUMS":
                continue
            physical.add(rel)

    missing = sorted(set(entries.keys()) - physical)
    stray = sorted(physical - set(entries.keys()))
    check(not missing, "Missing files listed in SHA256SUMS: " + str(missing))
    check(not stray, "Stray files not listed in SHA256SUMS: " + str(stray))

    for rel, expected in sorted(entries.items()):
        h = hashlib.sha256()
        with REPO_DIR.joinpath(rel).open("rb") as f:
            while True:
                chunk = f.read(65536)
                if not chunk:
                    break
                h.update(chunk)
        got = h.hexdigest()
        check(got == expected, "SHA-256 mismatch on %s: got %s, expected %s" % (rel, got, expected))

    print("  [PASS] SHA256SUMS strictly verified (%d/%d files exact match, 0 symlinks, 0 strays)" % (len(entries), len(entries)), flush=True)


def verify_ast_hygiene():
    """Verify zero assert, zero float constants/calls, zero '/' across strict AST scripts."""
    for rel in STRICT_AST_SCRIPTS:
        fp = REPO_DIR.joinpath(*rel.split("/"))
        check(fp.is_file(), "Missing script for AST check: " + rel)
        tree = ast.parse(fp.read_text(encoding="utf-8"))
        asserts = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Assert)]
        fconsts = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and type(n.value).__name__ == "float"]
        fnames = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == "float"]
        fdivs = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)]
        check(
            not asserts and not fconsts and not fnames and not fdivs,
            "AST hygiene violation in %s: asserts=%s fconsts=%s fnames=%s fdivs=%s"
            % (rel, asserts, fconsts, fnames, fdivs),
        )
    print(
        "  [PASS] AST hygiene verified on %d/%d strict scripts (0 asserts, 0 floats, 0 '/' true divisions)"
        % (len(STRICT_AST_SCRIPTS), len(STRICT_AST_SCRIPTS)),
        flush=True,
    )


def run_step(label, script_rel, extra_args, banner_regex, timeout_s):
    """Run one verifier subprocess under -B -O -W error, checking rc==0, empty stderr, and banner."""
    t0 = time.monotonic_ns()
    fp = REPO_DIR.joinpath(*script_rel.split("/"))
    check(fp.is_file(), "Verifier script missing: " + script_rel)
    cmd = [sys.executable, "-B", "-O", "-W", "error", str(fp)] + list(extra_args)
    env = os.environ.copy()
    env["OMP_NUM_THREADS"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    print("\n--- [%s] %s %s ---" % (label, script_rel, " ".join(extra_args)), flush=True)
    pr = subprocess.run(cmd, cwd=str(REPO_DIR), capture_output=True, text=True, env=env, timeout=timeout_s)
    dt_ms = (time.monotonic_ns() - t0) // 1_000_000
    if pr.returncode != 0:
        sys.stdout.write(pr.stdout)
        sys.stderr.write(pr.stderr)
        check(False, "%s exited with code %d" % (label, pr.returncode))
    if pr.stderr:
        sys.stdout.write(pr.stdout)
        sys.stderr.write(pr.stderr)
        check(False, "%s emitted non-empty stderr (%d bytes)" % (label, len(pr.stderr)))
    lines = [ln.strip() for ln in pr.stdout.splitlines() if ln.strip()]
    tail = lines[-1] if lines else ""
    check(
        re.fullmatch(banner_regex, tail) is not None,
        "%s final banner mismatch:\n  got:      %r\n  expected: %r" % (label, tail, banner_regex),
    )
    print("  [PASS] %s (%d ms): %s" % (label, dt_ms, tail), flush=True)
    return dt_ms


def main():
    parser = argparse.ArgumentParser(
        description="Unified fail-closed verifier runner for cr(K_{4,4,4})=60, cr(K_{4,4,5})=92, cr(K_{4,4,6})=124."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--fast",
        action="store_true",
        help="Fast structural/constant/LP verification (< 15s, skips SAT calibrations and all 9,098 LRAT runs; default).",
    )
    mode.add_argument(
        "--full",
        action="store_true",
        help="Full unconditional verification including all 9,098 / 9,098 lrat-check proofs.",
    )
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker count for --full LRAT runs (default 2).")
    parser.add_argument("--check-sha256", action="store_true", help="Strictly verify SHA256SUMS manifest.")
    parser.add_argument(
        "--with-calibration",
        action="store_true",
        help="Also run 17/17 external published ground-truth CNF calibration.",
    )
    parser.add_argument(
        "--with-cleanroom",
        action="store_true",
        help="Also run 50/50 independent second-encoder cross-verification.",
    )
    args = parser.parse_args()
    check(args.jobs >= 1, "--jobs must be >= 1")

    full_mode = bool(args.full)
    t_all = time.monotonic_ns()
    print("=== harborth-k444-k446 Unified Verification Runner (mode=%s, jobs=%d) ===" % ("FULL" if full_mode else "FAST", args.jobs), flush=True)

    if args.check_sha256:
        verify_sha256sums()

    verify_ast_hygiene()

    run_step(
        "Upstream Constants & #45 Sync",
        "verifiers/verify_upstream_constants_match.py",
        [],
        r"ALL BIT-FOR-BIT UPSTREAM CROSS-CHECKS PASSED 100% \(13 embedded table copies \+ 6 AST-verified continuation blocks across 4 scripts, \d+ ms\)!",
        timeout_s=180,
    )

    if full_mode:
        run_step(
            "Upstream Zero-atlas6 (#47/#79/#61, cr(K_{4,4,4})=60)",
            "verifiers/verify_upstream_zero_atlas6_lrat.py",
            ["--jobs", str(args.jobs)],
            r"ALL SECTIONS PASSED 100%! ZERO-atlas6 UPSTREAM DEPENDENCIES \(#47, #79, #61: cr\(K_\{4,4,4\}\)=60, Phi_free, Phi_j1, min_cr_S\) VERIFIED \(216/216 LRAT proofs, \d+ KB LRAT, \d+ ms\)",
            timeout_s=3600,
        )
        run_step(
            "K_{4,4,6} = 124 (#107, 4,774 LRAT + 1,866 LP)",
            "verifiers/verify_k446_exact_classical_124_unconditional_lrat.py",
            ["--jobs", str(args.jobs)],
            r"ALL SECTIONS PASSED 100%! cr\(K_\{4,4,6\}\) = 124 = H\(4,4,6\) UNCONDITIONALLY VERIFIED \(4774 LRAT proofs, \d+ KB LRAT, 1866 exact integer dual LP certs, \d+ ms\)",
            timeout_s=14400,
        )
        run_step(
            "K_{4,4,5} = 92 F!=6 (#111, 2,285 LRAT + 1,032 LP)",
            "verifiers/verify_k445_exact_classical_92_unconditional_lrat.py",
            ["--jobs", str(args.jobs)],
            r"ALL SECTIONS PASSED 100%! UNCONDITIONAL EXACT CLASSICAL cr\(K_\{4,4,5\}\) = 92 = H\(4,4,5\) \(F=0\.\.5 & F>=7; combine with verify_k445_f6_lrat\.py for F=6\) VERIFIED \(2285 LRAT proofs, \d+ KB LRAT, 1032 exact integer dual LP certs, \d+ ms\)",
            timeout_s=7200,
        )
        run_step(
            "K_{4,4,5} = 92 F=6 (#111, 1,823 LRAT + 342 LP)",
            "verifiers/verify_k445_f6_lrat.py",
            ["--jobs", str(args.jobs)],
            r"ALL SECTIONS PASSED 100%! F = 6 CLOSURE OF cr\(K_\{4,4,5\}\) = 92 = H\(4,4,5\) UNCONDITIONALLY VERIFIED \(1823 LRAT proofs, \d+ KB LRAT, 342 exact integer dual LP certs, \d+ ms\)",
            timeout_s=3600,
        )
    else:
        run_step(
            "Upstream Zero-atlas6 FAST (--skip-lrat)",
            "verifiers/verify_upstream_zero_atlas6_lrat.py",
            ["--skip-lrat"],
            r"PARTIAL CHECK PASSED \(skip-lrat; NOT a full 216-LRAT upstream verification\) \(\d+ ms\)",
            timeout_s=180,
        )
        run_step(
            "K_{4,4,6} = 124 FAST (--skip-sec3)",
            "verifiers/verify_k446_exact_classical_124_unconditional_lrat.py",
            ["--skip-sec3"],
            r"PARTIAL CHECK PASSED \(skip-sec3; NOT a full unconditional proof\) \(0 LRAT proofs, 0 KB LRAT, 1866 exact integer dual LP certs, \d+ ms\)",
            timeout_s=180,
        )
        run_step(
            "K_{4,4,5} = 92 F!=6 FAST (--skip-sec3)",
            "verifiers/verify_k445_exact_classical_92_unconditional_lrat.py",
            ["--skip-sec3"],
            r"PARTIAL CHECK PASSED \(skip-sec3; NOT a full unconditional F=0\.\.5 & F>=7 verification\) \(0 LRAT proofs, 0 KB LRAT, 1032 exact integer dual LP certs, \d+ ms\)",
            timeout_s=180,
        )
        run_step(
            "K_{4,4,5} = 92 F=6 FAST (--skip-sec3)",
            "verifiers/verify_k445_f6_lrat.py",
            ["--skip-sec3"],
            r"PARTIAL CHECK PASSED \(skip-sec3; NOT a full unconditional F=6 closure\) \(0 LRAT proofs, 0 KB LRAT, 342 exact integer dual LP certs, \d+ ms\)",
            timeout_s=180,
        )

    if args.with_calibration:
        run_step(
            "External Published Ground-Truth Calibration (17/17)",
            "verifiers/verify_cnf_model_external_ground_truth_calibration.py",
            [],
            r"ALL 17/17 EXTERNAL PUBLISHED GROUND-TRUTH CALIBRATIONS PASSED 100%! \(17/17 exact SAT models verified \+ 17/17 UNSAT lrat-check VERIFIED, \d+ KB LRAT, \d+ ms\)",
            timeout_s=1800,
        )

    if args.with_cleanroom:
        run_step(
            "Independent Second CNF Encoder Cross-Check (50/50)",
            "verifiers/verify_cleanroom_second_encoder_k445_k446.py",
            [],
            r"ALL PHASES PASSED 100% in \d+ ms",
            timeout_s=3600,
        )

    dt_all = (time.monotonic_ns() - t_all) // 1_000_000
    print("", flush=True)
    if full_mode:
        print(
            "FULL VERIFICATION PASSED 100%%! cr(K_{4,4,4})=60, cr(K_{4,4,5})=92, cr(K_{4,4,6})=124 "
            "(9,098/9,098 LRAT proofs + 3,240 exact integer dual LP certs + 13/13 constant sync + 6/6 AST continuations, %d ms)"
            % dt_all,
            flush=True,
        )
    else:
        print(
            "FAST PARTIAL CHECK PASSED 100%%! (AST hygiene + 13/13 constant sync + 6/6 AST continuations + #45 + 3,240 dual LP certs; NOT a full run — pass --full for positive SAT calibrations and all 9,098 LRAT proofs, %d ms)"
            % dt_all,
            flush=True,
        )


if __name__ == "__main__":
    main()
