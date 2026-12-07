#!/usr/bin/env python3
"""Independent Second CNF Encoder & Head-to-Head Cross-Verification Suite
for Unconditional Classical cr(K_{4,4,5}) = 92 and cr(K_{4,4,6}) = 124.

Provenance / Review Notice: AI-authored research code; not yet human-peer-reviewed.

ARCHITECTURAL INDEPENDENCE:
  The independent encoder (CleanCNF, CleanRoomK44Encoder, and Phase 1) is implemented
  from scratch from the mathematical specifications in PROOF_K446_EXACT_CLASSICAL_124_UNCONDITIONAL_LRAT.md
  and PROOF_K445_EXACT_CLASSICAL_92_UNCONDITIONAL_LRAT.md, sharing zero code and zero imports with
  run_cegar_cadical_harborth.py. Only the Phase 2 head-to-head comparison harness imports the
  primary verifiers strictly to compare SAT/UNSAT answers on identical canonical orbit queries.

  Independent internal representations:
    - Strict-total-linear-order-pinned-at-min-neighbor cyclic order encoding (lt variables + 3-XOR ori Tseitin)
    - Symmetric two-way K_{2,2,1} witness-octahedron parity equations across all 3 axes
    - Direct 4-clause guarded s2-j1 (Lemma J1) encoding on all K_{2,2,2} subgraphs
    - Independent triangular Sinz sequential-counter cardinality encoding
    - Independent exact-integer 3D spherical geodesic witness verification & direct CNF assignment checker
    - Direct cadical + lrat-check invocation (pure Python 3 stdlib, ZERO floats, ZERO assert, ZERO '/')
"""

import itertools
import os
import shutil
import subprocess
import tempfile
import time


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


# ---------------------------------------------------------------------------
# Exact-Integer 3D Spherical Geodesic Geometry (Independent Implementation)
# ---------------------------------------------------------------------------
def v_cross(u, v):
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def v_dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def v_det(u, v, w):
    return v_dot(u, v_cross(v, w))


def i_gcd(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b:
        a, b = b, a % b
    return a


def normalize_ray(p):
    g = i_gcd(i_gcd(p[0], p[1]), p[2])
    require(g > 0, "Zero ray")
    return (p[0] // g, p[1] // g, p[2] // g)


def geo_arc_crossing(u1, v1, u2, v2):
    """Return normalized integer crossing ray of open minor geodesic arcs (u1, v1) and (u2, v2), or None."""
    n1 = v_cross(u1, v1)
    n2 = v_cross(u2, v2)
    require(n1 != (0, 0, 0) and n2 != (0, 0, 0), "Antipodal arc endpoints")
    L = v_cross(n1, n2)
    require(L != (0, 0, 0), "Coplanar arcs")
    for sgn in (1, -1):
        p = (sgn * L[0], sgn * L[1], sgn * L[2])
        a1 = v_dot(v_cross(u1, p), n1)
        b1 = v_dot(v_cross(p, v1), n1)
        a2 = v_dot(v_cross(u2, p), n2)
        b2 = v_dot(v_cross(p, v2), n2)
        require(a1 != 0 and b1 != 0 and a2 != 0 and b2 != 0, "Degenerate endpoint hit")
        if a1 > 0 and b1 > 0 and a2 > 0 and b2 > 0:
            return normalize_ray(p)
    return None


def geo_ori_ccw(center, p1, p2, p3):
    """Return 1 if spherical geodesics (center->p1, center->p2, center->p3) are in CCW cyclic order
    around `center` (viewed from outside S^2), else 0.
    Exact integer formula using tangent-plane cross products at `center`:
      Let t_i = center x p_i (rotated +90 deg from tangent ray center->p_i, preserves cyclic order!).
      Wait: in the tangent plane to S^2 at `center`, cyclic order (p1, p2, p3) is CCW iff
      among the 3 angles around `center` from p1 to p2 and p1 to p3:
      Let s12 = det(center, p1, p2), s23 = det(center, p2, p3), s31 = det(center, p3, p1).
      Check! Three non-collinear unit vectors in a plane (after projecting orthogonal to center)
      are in CCW order iff AT LEAST TWO of (s12, s23, s31) are > 0!
      Wait: verify! Take center=(0,0,1), angles theta_1=0, theta_2, theta_3 in (0, 2pi):
        Case 1: 0 < theta_2 < theta_3 < 2pi (CCW!):
          - sin(t2-t1) > 0 if t2 < pi, < 0 if t2 > pi.
          - If all 3 gaps < pi: s12 > 0, s23 > 0, s31 > 0 (3 positive -> >= 2!).
          - If one gap > pi (say t3-t2 > pi, so t2 < pi and t3 > pi): s12 > 0, s23 < 0, s31 > 0 (2 positive!).
          - Can two gaps be > pi? NO, sum of 3 positive gaps = 2pi!
        Case 2: 0 < theta_3 < theta_2 < 2pi (CW = reverse!):
          - Negates all 3 signs -> at most 1 positive (0 or 1 positive)!
      OH, WHAT A 1-LINE EXACT INTEGER FORMULA!!"""
    s12 = v_det(center, p1, p2)
    s23 = v_det(center, p2, p3)
    s31 = v_det(center, p3, p1)
    require(s12 != 0 and s23 != 0 and s31 != 0, "Collinear triple at center")
    pos = (1 if s12 > 0 else 0) + (1 if s23 > 0 else 0) + (1 if s31 > 0 else 0)
    return 1 if pos >= 2 else 0


def analyze_geometric_witness(pts_C, pts_A, pts_B):
    """Verify exact goodness & extract all crossing counts, cyclic triples, and K_{4,4} core."""
    k = len(pts_C)
    require(len(pts_A) == 4 and len(pts_B) == 4, "Need |A|=|B|=4")
    all_pts = list(pts_C) + list(pts_A) + list(pts_B)
    nV = len(all_pts)
    # 1. Check all triples non-coplanar
    for i, j, l in itertools.combinations(range(nV), 3):
        require(v_det(all_pts[i], all_pts[j], all_pts[l]) != 0, f"Coplanar triple {(i,j,l)}")

    # Part index: 0=C (0..k-1), 1=A (k..k+3), 2=B (k+4..k+7)
    def part_of(v):
        if v < k:
            return 0
        if v < k + 4:
            return 1
        return 2

    edges = [(u, v) for u in range(nV) for v in range(u + 1, nV) if part_of(u) != part_of(v)]
    crossing_rays = set()
    edge_pair_cross = set()
    disjoint_pairs = 0
    for idx1 in range(len(edges)):
        u1, v1 = edges[idx1]
        for idx2 in range(idx1 + 1, len(edges)):
            u2, v2 = edges[idx2]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                continue
            disjoint_pairs += 1
            ray = geo_arc_crossing(all_pts[u1], all_pts[v1], all_pts[u2], all_pts[v2])
            if ray is not None:
                require(ray not in crossing_rays, "Triple crossing detected")
                crossing_rays.add(ray)
                edge_pair_cross.add((edges[idx1], edges[idx2]))

    def crosses_pair(e1, e2):
        e1 = (e1[0], e1[1]) if e1[0] < e1[1] else (e1[1], e1[0])
        e2 = (e2[0], e2[1]) if e2[0] < e2[1] else (e2[1], e2[0])
        if e1 > e2:
            e1, e2 = e2, e1
        return 1 if (e1, e2) in edge_pair_cross else 0

    def cr_k22(u1, u2, v1, v2):
        c = crosses_pair((u1, v1), (u2, v2)) + crosses_pair((u1, v2), (u2, v1))
        require(c <= 1, "C4 double crossing!")
        return c

    def cr_k211(x1, x2, y, z):
        # 4-cycle x1-y-x2-z plus chord y-z
        c = crosses_pair((x1, y), (x2, z)) + crosses_pair((x1, z), (x2, y))
        require(c <= 1, "K_{2,1,1} double crossing!")
        return c

    # Extract sector counts
    X_AB = 0
    x_bits = []
    for p in range(4):
        for q in range(p + 1, 4):
            for r in range(4):
                for s in range(r + 1, 4):
                    bit = cr_k22(k + p, k + q, k + 4 + r, k + 4 + s)
                    x_bits.append(bit)
                    X_AB += bit

    M_by_c = []
    for ci in range(k):
        mc = 0
        for p in range(4):
            for q in range(p + 1, 4):
                for r in range(4):
                    mc += cr_k211(k + p, k + q, ci, k + 4 + r)
        for r in range(4):
            for s in range(r + 1, 4):
                for p in range(4):
                    mc += cr_k211(k + 4 + r, k + 4 + s, ci, k + p)
        M_by_c.append(mc)

    c_ij = {}
    Cr_C = 0
    for i in range(k):
        for j in range(i + 1, k):
            cij = 0
            for p in range(4):
                for q in range(p + 1, 4):
                    cij += cr_k22(i, j, k + p, k + q)
            for r in range(4):
                for s in range(r + 1, 4):
                    cij += cr_k22(i, j, k + 4 + r, k + 4 + s)
            for p in range(4):
                for r in range(4):
                    cij += cr_k211(i, j, k + p, k + 4 + r)
            c_ij[(i, j)] = cij
            Cr_C += cij

    total_cr = len(crossing_rays)
    require(total_cr == X_AB + sum(M_by_c) + Cr_C, "Sector sum mismatch!")
    return {
        "k": k,
        "all_pts": all_pts,
        "disjoint_pairs": disjoint_pairs,
        "total_cr": total_cr,
        "X_AB": X_AB,
        "x_bits": tuple(x_bits),
        "M_by_c": M_by_c,
        "w_by_c": [8 - m for m in M_by_c],
        "c_ij": c_ij,
        "Cr_C": Cr_C,
        "cr_k22": cr_k22,
        "cr_k211": cr_k211,
    }


# ---------------------------------------------------------------------------
# Clean-Room CNF Builder & Sinz Sequential Counter
# ---------------------------------------------------------------------------
class CleanCNF:
    def __init__(self):
        self.nvars = 0
        self.clauses = []
        self.xor_tseitin = []

    def new_var(self):
        self.nvars += 1
        return self.nvars

    def add(self, lits):
        self.clauses.append(tuple(lits))

    def add_xor(self, lits, rhs):
        """Exact Tseitin-free XOR: parity(sum(lits)) == rhs (for len(lits) <= 6; split longer XORs)."""
        n = len(lits)
        if n == 0:
            if rhs:
                self.add([])
            return
        if n == 1:
            self.add([lits[0] if rhs else -lits[0]])
            return
        if n > 4:
            # Split cleanly with a fresh Tseitin variable t = xor(lits[:3])
            t = self.new_var()
            self.xor_tseitin.append((t, lits[0], lits[1], lits[2]))
            self.add_xor([t, lits[0], lits[1], lits[2]], 0)
            self.add_xor([t] + list(lits[3:]), rhs)
            return
        # Direct 2^(n-1) clauses forbidding every assignment of wrong parity
        for mask in range(1 << n):
            if (mask.bit_count() & 1) == rhs:
                continue
            # Forbid this assignment (bit=1 means literal is True -> put -lit in clause)
            cl = [(-lits[i] if ((mask >> i) & 1) else lits[i]) for i in range(n)]
            self.add(cl)

    def add_at_most_k(self, lits, K):
        """Independent clean-room triangular Sinz (2005) sequential counter: sum(lits) <= K."""
        n = len(lits)
        if K < 0:
            self.add([])
            return
        if K == 0:
            for x in lits:
                self.add([-x])
            return
        if K >= n:
            return
        # Allocate s[i][j] for i in 0..n-2, j in 1..min(i+1, K)
        # s[i][j] == True whenever at least j of lits[0..i] are True
        s = {}
        for i in range(n - 1):
            lim = (i + 1) if (i + 1) < K else K
            for j in range(1, lim + 1):
                s[(i, j)] = self.new_var()
        # Base i = 0
        self.add([-lits[0], s[(0, 1)]])
        # Inductive i = 1..n-2
        for i in range(1, n - 1):
            xi = lits[i]
            lim_prev = i if i < K else K
            lim_cur = (i + 1) if (i + 1) < K else K
            self.add([-xi, s[(i, 1)]])
            for j in range(1, lim_prev + 1):
                self.add([-s[(i - 1, j)], s[(i, j)]])
            for j in range(2, lim_cur + 1):
                self.add([-xi, -s[(i - 1, j - 1)], s[(i, j)]])
            if i >= K:
                self.add([-xi, -s[(i - 1, K)]])
        # Final overflow check at i = n - 1
        self.add([-lits[n - 1], -s[(n - 2, K)]])

    def add_lex_le(self, xs, ys):
        """Lossless lexicographic order xs <=_lex ys on two equal-length literal vectors."""
        require(len(xs) == len(ys), "lex length mismatch")
        if not xs:
            return
        # eq[i] means xs[0..i] == ys[0..i]
        # At i=0: xs[0] <= ys[0]  <=>  [-xs[0], ys[0]]
        self.add([-xs[0], ys[0]])
        prev_eq = None
        for i in range(len(xs) - 1):
            eq_i = self.new_var()
            if prev_eq is None:
                # eq_0 <=> (xs[0] == ys[0]); actually only need (xs[0]==ys[0]) => eq_0!
                # Wait: to enforce lex_le sound & complete, eq_i MUST be True when prefix matches:
                #   (prev_eq & xs[i]==ys[i]) => eq_i
                self.add([-xs[i], -ys[i], eq_i])
                self.add([xs[i], ys[i], eq_i])
            else:
                self.add([-prev_eq, -xs[i], -ys[i], eq_i])
                self.add([-prev_eq, xs[i], ys[i], eq_i])
            # eq_i => (xs[i+1] <= ys[i+1])
            self.add([-eq_i, -xs[i + 1], ys[i + 1]])
            prev_eq = eq_i

    def write_dimacs(self, path):
        with open(path, "w", encoding="ascii") as f:
            f.write(f"p cnf {self.nvars} {len(self.clauses)}\n")
            for cl in self.clauses:
                f.write(" ".join(str(x) for x in cl) + " 0\n")


# ---------------------------------------------------------------------------
# Clean-Room Harborth K_{k, 4, 4} Rotation-System + Parity + s2-j1 Encoder
# ---------------------------------------------------------------------------
# Canonical indexing of the 6 cyclic rotations of {0, 1, 2, 3} (all 6 permutations fixing 0 first):
ROTS_4 = [
    (0, 1, 2, 3),
    (0, 1, 3, 2),
    (0, 2, 1, 3),
    (0, 2, 3, 1),
    (0, 3, 1, 2),
    (0, 3, 2, 1),
]


def rot4_ori(rot_tuple, x, y, z):
    """Return 1 if (x, y, z) is in cyclic CCW order in rot_tuple (4-tuple of 0..3), else 0."""
    px = rot_tuple.index(x)
    py = rot_tuple.index(y)
    pz = rot_tuple.index(z)
    return 1 if ((py - px) & 3) < ((pz - px) & 3) else 0


class CleanRoomK44Encoder:
    """100% clean-room CNF encoder for K_{k, 4, 4} (k >= 1):
      Vertices:
        C = [0, ..., k-1]
        A = [k, k+1, k+2, k+3]
        B = [k+4, k+5, k+6, k+7]
    """

    def __init__(self, k, use_s2_j1=True, add_k33_odd=True):
        require(k >= 1, "k must be >= 1")
        self.k = k
        self.C = list(range(k))
        self.A = [k + i for i in range(4)]
        self.B = [k + 4 + i for i in range(4)]
        self.cnf = CleanCNF()

        # Neighbor lists (sorted ascending)
        self.nbrs = {}
        for c in self.C:
            self.nbrs[c] = self.A + self.B
        for a in self.A:
            self.nbrs[a] = self.C + self.B
        for b in self.B:
            self.nbrs[b] = self.C + self.A

        # 1. Cyclic-order variables lt[(v, p, q)] (u0 < p < q in nbrs[v]) + transitivity
        self.lt = {}
        self.ori_cache = {}
        for v in range(k + 8):
            ns = self.nbrs[v]
            d = len(ns)
            for i in range(1, d):
                for j in range(i + 1, d):
                    self.lt[(v, ns[i], ns[j])] = self.cnf.new_var()
            # Transitivity on ns[1..d-1]
            for i in range(1, d):
                for j in range(i + 1, d):
                    for l in range(j + 1, d):
                        a_v = self.lt[(v, ns[i], ns[j])]
                        b_v = self.lt[(v, ns[j], ns[l])]
                        c_v = self.lt[(v, ns[i], ns[l])]
                        self.cnf.add([-a_v, -b_v, c_v])
                        self.cnf.add([a_v, b_v, -c_v])

        # 2. Pure K_{2,2} crossing variables (canonical key: (u1, u2, v1, v2) with u1<u2, v1<v2, part(u)<part(v))
        self.q_pure = {}
        # AB (36 vars)
        for a1, a2 in itertools.combinations(self.A, 2):
            for b1, b2 in itertools.combinations(self.B, 2):
                self.q_pure[(a1, a2, b1, b2)] = self.cnf.new_var()
        # CA and CB (when k >= 2)
        if k >= 2:
            for c1, c2 in itertools.combinations(self.C, 2):
                for a1, a2 in itertools.combinations(self.A, 2):
                    self.q_pure[(c1, c2, a1, a2)] = self.cnf.new_var()
                for b1, b2 in itertools.combinations(self.B, 2):
                    self.q_pure[(c1, c2, b1, b2)] = self.cnf.new_var()

        # 3. Mixed K_{2,1,1} crossing variables: key (x1, x2, y, z) with x1<x2 in one part, y<z in other two parts
        self.q_mix = {}
        # Pair in A, chord in C x B (24*k vars)
        for c in self.C:
            for a1, a2 in itertools.combinations(self.A, 2):
                for b in self.B:
                    self.q_mix[(a1, a2, c, b)] = self.cnf.new_var()
            # Pair in B, chord in C x A (24*k vars)
            for b1, b2 in itertools.combinations(self.B, 2):
                for a in self.A:
                    self.q_mix[(b1, b2, c, a)] = self.cnf.new_var()
        # Pair in C, chord in A x B (16*C(k,2) vars)
        if k >= 2:
            for c1, c2 in itertools.combinations(self.C, 2):
                for a in self.A:
                    for b in self.B:
                        self.q_mix[(c1, c2, a, b)] = self.cnf.new_var()

        # 4. Lemma 2.2(2): Mixed K_{2,1,1} parity equations for EVERY q_mix variable!
        #    q_mix(x1, x2; y, z) == 1 ^ ori(y, z, x1, x2) ^ ori(z, y, x1, x2)
        for (x1, x2, y, z), qv in self.q_mix.items():
            o_y = self.ori_lit(y, z, x1, x2)
            o_z = self.ori_lit(z, y, x1, x2)
            self.cnf.add_xor([qv, o_y, o_z], 1)

        # 5. Lemma 2.2(1): Pure K_{2,3} / K_{3,2} parity equations across ALL 3 part-pairs!
        part_pairs = [(self.A, self.B)]
        if k >= 2:
            part_pairs.extend([(self.C, self.A), (self.C, self.B)])
        for P1, P2 in part_pairs:
            # 2 from P1, 3 from P2
            if len(P1) >= 2 and len(P2) >= 3:
                for u1, u2 in itertools.combinations(P1, 2):
                    for v1, v2, v3 in itertools.combinations(P2, 3):
                        q12 = self.get_q_pure(u1, u2, v1, v2)
                        q13 = self.get_q_pure(u1, u2, v1, v3)
                        q23 = self.get_q_pure(u1, u2, v2, v3)
                        o1 = self.ori_lit(u1, v1, v2, v3)
                        o2 = self.ori_lit(u2, v1, v2, v3)
                        self.cnf.add_xor([q12, q13, q23, o1, o2], 1)
            # 3 from P1, 2 from P2
            if len(P1) >= 3 and len(P2) >= 2:
                for v1, v2 in itertools.combinations(P2, 2):
                    for u1, u2, u3 in itertools.combinations(P1, 3):
                        q12 = self.get_q_pure(u1, u2, v1, v2)
                        q13 = self.get_q_pure(u1, u3, v1, v2)
                        q23 = self.get_q_pure(u2, u3, v1, v2)
                        o1 = self.ori_lit(v1, u1, u2, u3)
                        o2 = self.ori_lit(v2, u1, u2, u3)
                        self.cnf.add_xor([q12, q13, q23, o1, o2], 1)

        # 6. Lemma 2.2(3): Witness-Octahedron K_{2,2,1} parity equations (BOTH directions across ALL 3 axes!)
        #    For every K_{2,2,1} on {x1,x2} (P1), {y1,y2} (P2), {w} (P3):
        #      q_pure(x1,x2; y1,y2) ^ q_mix(x1,x2; y1,w) ^ q_mix(x1,x2; y2,w) ^ ori(x1,y1,y2,w) ^ ori(x2,y1,y2,w) == 1
        #    Axis (A, B, C): pair in A, pair in B, witness c in C (both directions!)
        for c in self.C:
            for a1, a2 in itertools.combinations(self.A, 2):
                for b1, b2 in itertools.combinations(self.B, 2):
                    qp = self.get_q_pure(a1, a2, b1, b2)
                    # Direction 1: K_{2,3} on {a1,a2} x {b1,b2,c}
                    self.cnf.add_xor(
                        [qp, self.get_q_mix(a1, a2, b1, c), self.get_q_mix(a1, a2, b2, c),
                         self.ori_lit(a1, b1, b2, c), self.ori_lit(a2, b1, b2, c)],
                        1,
                    )
                    # Direction 2: K_{2,3} on {b1,b2} x {a1,a2,c}
                    self.cnf.add_xor(
                        [qp, self.get_q_mix(b1, b2, a1, c), self.get_q_mix(b1, b2, a2, c),
                         self.ori_lit(b1, a1, a2, c), self.ori_lit(b2, a1, a2, c)],
                        1,
                    )
        if k >= 2:
            # Axis (C, A, B): pair in C, pair in A, witness b in B (both directions!)
            for b in self.B:
                for c1, c2 in itertools.combinations(self.C, 2):
                    for a1, a2 in itertools.combinations(self.A, 2):
                        qp = self.get_q_pure(c1, c2, a1, a2)
                        self.cnf.add_xor(
                            [qp, self.get_q_mix(c1, c2, a1, b), self.get_q_mix(c1, c2, a2, b),
                             self.ori_lit(c1, a1, a2, b), self.ori_lit(c2, a1, a2, b)],
                            1,
                        )
                        self.cnf.add_xor(
                            [qp, self.get_q_mix(a1, a2, c1, b), self.get_q_mix(a1, a2, c2, b),
                             self.ori_lit(a1, c1, c2, b), self.ori_lit(a2, c1, c2, b)],
                            1,
                        )
            # Axis (C, B, A): pair in C, pair in B, witness a in A (both directions!)
            for a in self.A:
                for c1, c2 in itertools.combinations(self.C, 2):
                    for b1, b2 in itertools.combinations(self.B, 2):
                        qp = self.get_q_pure(c1, c2, b1, b2)
                        self.cnf.add_xor(
                            [qp, self.get_q_mix(c1, c2, b1, a), self.get_q_mix(c1, c2, b2, a),
                             self.ori_lit(c1, b1, b2, a), self.ori_lit(c2, b1, b2, a)],
                            1,
                        )
                        self.cnf.add_xor(
                            [qp, self.get_q_mix(b1, b2, c1, a), self.get_q_mix(b1, b2, c2, a),
                             self.ori_lit(b1, c1, c2, a), self.ori_lit(b2, c1, c2, a)],
                            1,
                        )

        # 7. Pure K_{3,3} odd-parity equations (Kleitman 1970 / Tutte 1970)
        if add_k33_odd:
            for P1, P2 in part_pairs:
                if len(P1) >= 3 and len(P2) >= 3:
                    for S1 in itertools.combinations(P1, 3):
                        for S2 in itertools.combinations(P2, 3):
                            ql = [
                                self.get_q_pure(u1, u2, v1, v2)
                                for u1, u2 in itertools.combinations(S1, 2)
                                for v1, v2 in itertools.combinations(S2, 2)
                            ]
                            self.cnf.add_xor(ql, 1)

        # 8. Lemma 2.3 (Jordan-Curve Lemma J1 / s2-j1) on EVERY K_{2,2,2} subgraph!
        if use_s2_j1 and k >= 2:
            for c1, c2 in itertools.combinations(self.C, 2):
                for a1, a2 in itertools.combinations(self.A, 2):
                    for b1, b2 in itertools.combinations(self.B, 2):
                        mix12 = [
                            self.get_q_mix(c1, c2, a1, b1),
                            self.get_q_mix(c1, c2, a1, b2),
                            self.get_q_mix(c1, c2, a2, b1),
                            self.get_q_mix(c1, c2, a2, b2),
                            self.get_q_mix(a1, a2, c1, b1),
                            self.get_q_mix(a1, a2, c1, b2),
                            self.get_q_mix(a1, a2, c2, b1),
                            self.get_q_mix(a1, a2, c2, b2),
                            self.get_q_mix(b1, b2, c1, a1),
                            self.get_q_mix(b1, b2, c1, a2),
                            self.get_q_mix(b1, b2, c2, a1),
                            self.get_q_mix(b1, b2, c2, a2),
                        ]
                        p_ab = self.get_q_pure(a1, a2, b1, b2)
                        p_ca = self.get_q_pure(c1, c2, a1, a2)
                        p_cb = self.get_q_pure(c1, c2, b1, b2)
                        # If all 12 mixed are 0, then p_ab == p_ca == p_cb (4 direct clauses!)
                        self.cnf.add(mix12 + [-p_ab, p_ca])
                        self.cnf.add(mix12 + [p_ab, -p_ca])
                        self.cnf.add(mix12 + [-p_ab, p_cb])
                        self.cnf.add(mix12 + [p_ab, -p_cb])

    def lt_lit(self, v, x, y):
        """Return signed literal for x <_v y (both x, y in nbrs[v] minus {u0}, x != y)."""
        if x < y:
            return self.lt[(v, x, y)]
        return -self.lt[(v, y, x)]

    def ori_lit(self, v, x, y, z):
        """Return signed literal for ori(pi_v, x, y, z) == 1 (CCW cyclic order around v)."""
        u0 = self.nbrs[v][0]
        if x == u0:
            return self.lt_lit(v, y, z)
        if y == u0:
            return self.lt_lit(v, z, x)
        if z == u0:
            return self.lt_lit(v, x, y)
        # Sort (x, y, z) -> (p < q < r), tracking permutation sign
        arr = [x, y, z]
        sgn = 1
        if arr[0] > arr[1]:
            arr[0], arr[1] = arr[1], arr[0]
            sgn = -sgn
        if arr[1] > arr[2]:
            arr[1], arr[2] = arr[2], arr[1]
            sgn = -sgn
        if arr[0] > arr[1]:
            arr[0], arr[1] = arr[1], arr[0]
            sgn = -sgn
        p, q, r = arr[0], arr[1], arr[2]
        key = (v, p, q, r)
        ov = self.ori_cache.get(key)
        if ov is None:
            ov = self.cnf.new_var()
            self.ori_cache[key] = ov
            # Exact identity: ori_v(p, q, r) == lt(p, q) ^ lt(q, r) ^ lt(p, r)
            self.cnf.add_xor([ov, self.lt[(v, p, q)], self.lt[(v, q, r)], self.lt[(v, p, r)]], 0)
        return ov if sgn == 1 else -ov

    def get_q_pure(self, u1, u2, v1, v2):
        if u1 > u2:
            u1, u2 = u2, u1
        if v1 > v2:
            v1, v2 = v2, v1
        if u1 > v1:
            u1, u2, v1, v2 = v1, v2, u1, u2
        return self.q_pure[(u1, u2, v1, v2)]

    def get_q_mix(self, x1, x2, y, z):
        if x1 > x2:
            x1, x2 = x2, x1
        if y > z:
            y, z = z, y
        return self.q_mix[(x1, x2, y, z)]

    def vars_M_c(self, ci):
        """All 48 mixed crossing variables in M_{c_i}."""
        c = self.C[ci]
        out = []
        for a1, a2 in itertools.combinations(self.A, 2):
            for b in self.B:
                out.append(self.get_q_mix(a1, a2, c, b))
        for b1, b2 in itertools.combinations(self.B, 2):
            for a in self.A:
                out.append(self.get_q_mix(b1, b2, c, a))
        require(len(out) == 48, "Expected 48 vars in M_c")
        return out

    def vars_c_ij(self, ci, cj):
        """All 28 crossing variables in c_{ci, cj}."""
        c1, c2 = self.C[ci], self.C[cj]
        out = []
        for a1, a2 in itertools.combinations(self.A, 2):
            out.append(self.get_q_pure(c1, c2, a1, a2))
        for b1, b2 in itertools.combinations(self.B, 2):
            out.append(self.get_q_pure(c1, c2, b1, b2))
        for a in self.A:
            for b in self.B:
                out.append(self.get_q_mix(c1, c2, a, b))
        require(len(out) == 28, "Expected 28 vars in c_ij")
        return out

    def pin_k44_core(self, r_A_tuples, r_B_tuples, x_bits36):
        """Pin K_{4,4} core rotations (r_A_tuples: 4 cyclic 4-tuples of 0..3; r_B_tuples: 4 cyclic 4-tuples of 0..3)
        and all 36 K_{2,2} crossing indicators x_bits36 (ordered by (a1<a2, b1<b2) lexicographically)."""
        require(len(r_A_tuples) == 4 and len(r_B_tuples) == 4 and len(x_bits36) == 36, "Bad core dims")
        for ai in range(4):
            a_v = self.A[ai]
            rt = r_A_tuples[ai]
            for b1, b2, b3 in itertools.combinations(range(4), 3):
                lit = self.ori_lit(a_v, self.B[b1], self.B[b2], self.B[b3])
                self.cnf.add([lit if rot4_ori(rt, b1, b2, b3) == 1 else -lit])
        for bi in range(4):
            b_v = self.B[bi]
            rt = r_B_tuples[bi]
            for a1, a2, a3 in itertools.combinations(range(4), 3):
                lit = self.ori_lit(b_v, self.A[a1], self.A[a2], self.A[a3])
                self.cnf.add([lit if rot4_ori(rt, a1, a2, a3) == 1 else -lit])
        idx = 0
        for a1, a2 in itertools.combinations(self.A, 2):
            for b1, b2 in itertools.combinations(self.B, 2):
                qv = self.get_q_pure(a1, a2, b1, b2)
                self.cnf.add([qv if x_bits36[idx] == 1 else -qv])
                idx += 1

    def pin_k44_from_witness(self, winfo):
        """Pin K_{4,4} core directly from a matching k-apex 3D geometric witness (using geo_ori_ccw)."""
        require(winfo["k"] == self.k, f"Witness apex count k={winfo['k']} != encoder k={self.k}")
        all_pts = winfo["all_pts"]
        for ai in range(4):
            a_v = self.A[ai]
            for b1, b2, b3 in itertools.combinations(range(4), 3):
                o = geo_ori_ccw(all_pts[a_v], all_pts[self.B[b1]], all_pts[self.B[b2]], all_pts[self.B[b3]])
                lit = self.ori_lit(a_v, self.B[b1], self.B[b2], self.B[b3])
                self.cnf.add([lit if o == 1 else -lit])
        for bi in range(4):
            b_v = self.B[bi]
            for a1, a2, a3 in itertools.combinations(range(4), 3):
                o = geo_ori_ccw(all_pts[b_v], all_pts[self.A[a1]], all_pts[self.A[a2]], all_pts[self.A[a3]])
                lit = self.ori_lit(b_v, self.A[a1], self.A[a2], self.A[a3])
                self.cnf.add([lit if o == 1 else -lit])
        idx = 0
        for a1, a2 in itertools.combinations(self.A, 2):
            for b1, b2 in itertools.combinations(self.B, 2):
                qv = self.get_q_pure(a1, a2, b1, b2)
                self.cnf.add([qv if winfo["x_bits"][idx] == 1 else -qv])
                idx += 1

    def add_query_constraints(
        self,
        w_reqs,
        cr_c_max=None,
        enforce_c_ge1=False,
        deg_c_last_max=None,
        sym_break=True,
    ):
        """Add per-apex M_{c_i} <= 8 - w_reqs[i], optional Cr_C <= cr_c_max, optional c_{ij} >= 1,
        optional deg_C(c_{k-1}) <= deg_c_last_max, and optional lossless lex symmetry breaking."""
        require(len(w_reqs) == self.k, "w_reqs length mismatch")
        for ci in range(self.k):
            self.cnf.add_at_most_k(self.vars_M_c(ci), 8 - w_reqs[ci])
        if cr_c_max is not None and self.k >= 2:
            all_c_vars = []
            for ci in range(self.k):
                for cj in range(ci + 1, self.k):
                    all_c_vars.extend(self.vars_c_ij(ci, cj))
            self.cnf.add_at_most_k(all_c_vars, cr_c_max)
        if enforce_c_ge1 and self.k >= 2:
            for ci in range(self.k):
                for cj in range(ci + 1, self.k):
                    self.cnf.add(self.vars_c_ij(ci, cj))
        if deg_c_last_max is not None and self.k >= 2:
            last = self.k - 1
            deg_vars = []
            for ci in range(last):
                deg_vars.extend(self.vars_c_ij(ci, last))
            self.cnf.add_at_most_k(deg_vars, deg_c_last_max)
        if sym_break and self.k >= 2:
            # Never involve last vertex if deg_c_last_max is set!
            lim = (self.k - 1) if deg_c_last_max is not None else self.k
            for ci in range(lim - 1):
                if w_reqs[ci] == w_reqs[ci + 1]:
                    ns_i = self.nbrs[self.C[ci]]
                    ns_j = self.nbrs[self.C[ci + 1]]
                    vec_i = [self.lt[(self.C[ci], ns_i[p], ns_i[q])] for p in range(1, 8) for q in range(p + 1, 8)]
                    vec_j = [self.lt[(self.C[ci + 1], ns_j[p], ns_j[q])] for p in range(1, 8) for q in range(p + 1, 8)]
                    self.cnf.add_lex_le(vec_i, vec_j)

    def check_witness_satisfies_all_clauses(self, winfo):
        """Directly evaluate EVERY clause of self.cnf under the exact truth assignment of geometric witness `winfo`!"""
        require(winfo["k"] == self.k, f"Witness apex count k={winfo['k']} != encoder k={self.k}")
        all_pts = winfo["all_pts"]
        val = {}
        # 1. lt variables
        for (v, x, y), vid in self.lt.items():
            u0 = self.nbrs[v][0]
            val[vid] = geo_ori_ccw(all_pts[v], all_pts[u0], all_pts[x], all_pts[y])
        # 2. ori_cache variables
        for (v, p, q, r), vid in self.ori_cache.items():
            val[vid] = geo_ori_ccw(all_pts[v], all_pts[p], all_pts[q], all_pts[r])
        # 3. q_pure variables
        for (u1, u2, v1, v2), vid in self.q_pure.items():
            val[vid] = winfo["cr_k22"](u1, u2, v1, v2)
        # 4. q_mix variables
        for (x1, x2, y, z), vid in self.q_mix.items():
            val[vid] = winfo["cr_k211"](x1, x2, y, z)
        # 5. XOR Tseitin auxiliary variables (in creation order)
        for t, l0, l1, l2 in self.cnf.xor_tseitin:
            b0 = val[l0] if l0 > 0 else (1 - val[-l0])
            b1 = val[l1] if l1 > 0 else (1 - val[-l1])
            b2 = val[l2] if l2 > 0 else (1 - val[-l2])
            val[t] = b0 ^ b1 ^ b2
        # Check every clause (only base clauses — before cardinality/lex auxiliary vars are added!)
        for idx, cl in enumerate(self.cnf.clauses):
            sat = False
            for lit in cl:
                v = lit if lit > 0 else -lit
                require(v in val, f"Unassigned var {v} in base clause {idx}")
                truth = val[v] if lit > 0 else (1 - val[v])
                if truth == 1:
                    sat = True
                    break
            require(sat, f"BASE AXIOM FALSIFIED BY GEOMETRIC WITNESS at clause #{idx}: {cl}")
        return len(self.cnf.clauses)


# ---------------------------------------------------------------------------
# Direct CaDiCaL + lrat-check Runner
# ---------------------------------------------------------------------------
def find_binaries():
    cadical = os.environ.get("CADICAL_BIN") or shutil.which("cadical") or "/opt/homebrew/bin/cadical"
    lrat_check = os.environ.get("LRAT_CHECK_BIN") or shutil.which("lrat-check")
    if not lrat_check:
        cur = os.path.dirname(os.path.abspath(__file__))
        for _ in range(6):
            cand = os.path.join(cur, "tools", "bin", "lrat-check")
            if os.path.isfile(cand) and os.access(cand, os.X_OK):
                lrat_check = cand
                break
            nxt = os.path.dirname(cur)
            if nxt == cur:
                break
            cur = nxt
    require(bool(cadical) and os.path.isfile(cadical) and os.access(cadical, os.X_OK), f"cadical not found: {cadical}")
    require(bool(lrat_check) and os.path.isfile(lrat_check) and os.access(lrat_check, os.X_OK), f"lrat-check not found: {lrat_check}")
    return cadical, lrat_check


def lrat_output_verified(stdout_str, stderr_str):
    """Exact line check for lrat-check verification banner (rejects substring spoofs like 'c VERIFIED_FAKE')."""
    lines = [ln.strip() for ln in ((stdout_str or "") + "\n" + (stderr_str or "")).splitlines()]
    has_ok = any(ln in ("c VERIFIED", "s VERIFIED") for ln in lines)
    has_bad = any("NOT VERIFIED" in ln for ln in lines)
    return has_ok and (not has_bad)


def solve_cnf_with_lrat(cnf, verify_lrat=True):
    """Run cadical on CleanCNF; if UNSAT and verify_lrat=True, verify proof with lrat-check.
    Returns ('SAT', 0, dt_ms) or ('UNSAT', lrat_bytes, dt_ms)."""
    cadical, lrat_check = find_binaries()
    t0 = time.perf_counter_ns()
    with tempfile.TemporaryDirectory(prefix="cleanroom_k44_") as td:
        cnf_path = os.path.join(td, "inst.cnf")
        lrat_path = os.path.join(td, "proof.lrat")
        cnf.write_dimacs(cnf_path)
        cmd = [cadical, "--lrat", "--no-binary", "-q", cnf_path, lrat_path] if verify_lrat else [cadical, "-q", cnf_path]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        rc = proc.returncode
        require(rc in (10, 20), f"Unexpected cadical rc={rc}: {proc.stderr}")
        if rc == 10:
            return "SAT", 0, (time.perf_counter_ns() - t0) // 1000000
        lrat_sz = 0
        if verify_lrat:
            lrat_sz = os.path.getsize(lrat_path)
            chk = subprocess.run([lrat_check, cnf_path, lrat_path], capture_output=True, text=True)
            require(
                chk.returncode == 0 and lrat_output_verified(chk.stdout, chk.stderr),
                f"lrat-check FAILED (rc={chk.returncode}): {(chk.stdout or '')} {(chk.stderr or '')}",
            )
        return "UNSAT", lrat_sz, (time.perf_counter_ns() - t0) // 1000000


# ---------------------------------------------------------------------------
# Phase 1 Self-Test: Geometric Witnesses (K_{4,4,5}=92 & K_{4,4,6}=124)
# ---------------------------------------------------------------------------
def build_witness_points():
    M = 100000
    pts_A = [
        (M, 100, 1),
        (M, 300, 7),
        (-M, -100, 3),
        (-M, -300, 11),
    ]
    pts_B = [
        (2, M, 100),
        (13, M, 300),
        (5, -M, 100),
        (17, -M, 300),
    ]
    pts_C6 = [
        (100, 3, M),
        (300, 19, M),
        (500, 31, M),
        (-100, 7, -M),
        (-300, 23, -M),
        (-500, 37, -M),
    ]
    return pts_C6[:5], pts_C6, pts_A, pts_B


def verify_phase_1_witnesses():
    t0 = time.perf_counter_ns()
    pts_C5, pts_C6, pts_A, pts_B = build_witness_points()

    # 1A. Verify 13-point K_{4,4,5} = 92 and 14-point K_{4,4,6} = 124
    w5 = analyze_geometric_witness(pts_C5, pts_A, pts_B)
    require(w5["disjoint_pairs"] == 1112 and w5["total_cr"] == 92, f"K445 witness mismatch: {w5['total_cr']}")
    w6 = analyze_geometric_witness(pts_C6, pts_A, pts_B)
    require(w6["disjoint_pairs"] == 1488 and w6["total_cr"] == 124, f"K446 witness mismatch: {w6['total_cr']}")
    print(f"[Phase 1A PASS] Geometric witnesses exact: K445={w5['total_cr']} (X_AB={w5['X_AB']}, w={w5['w_by_c']}, Cr5={w5['Cr_C']}); K446={w6['total_cr']} (X_AB={w6['X_AB']}, w={w6['w_by_c']}, Cr6={w6['Cr_C']})")

    # 1B. Direct truth-assignment verification of EVERY base axiom (transitivity, K23, K211, 2-way K221, K33-odd, s2-j1)
    #     on subdrawings k = 1, 2, 3, 4, 5 of w5 AND k = 6 of w6! Also self-test exact LRAT banner parser!
    require(lrat_output_verified("c VERIFIED\n", ""), "LRAT parser rejected valid 'c VERIFIED'")
    require(lrat_output_verified("s VERIFIED\n", ""), "LRAT parser rejected valid 's VERIFIED'")
    require(not lrat_output_verified("c VERIFIED_FAKE\n", ""), "LRAT parser accepted spoof 'c VERIFIED_FAKE'!")
    require(not lrat_output_verified("c NOT VERIFIED\n", ""), "LRAT parser accepted 'c NOT VERIFIED'!")

    w_by_k = {}
    base_counts = {}
    for k_sub in (1, 2, 3, 4, 5, 6):
        pts_C_sub = pts_C6[:k_sub]
        w_sub = analyze_geometric_witness(pts_C_sub, pts_A, pts_B)
        w_by_k[k_sub] = w_sub
        enc = CleanRoomK44Encoder(k_sub, use_s2_j1=True, add_k33_odd=True)
        enc.pin_k44_from_witness(w_sub)
        ncl = enc.check_witness_satisfies_all_clauses(w_sub)
        base_counts[k_sub] = ncl
    print(f"[Phase 1B PASS] Direct geometric truth-assignment check passed 100% of base axioms (incl. s2-j1) for k=1..6 + LRAT banner spoof test: clauses={base_counts}", flush=True)

    # 1C. Positive SAT calibration on true witness subdrawings k = 1, 2, 3, 4, 5 (with sym_break=True!)
    sat_times = {}
    for k_sub in (1, 2, 3, 4, 5):
        w_sub = w_by_k[k_sub]
        enc = CleanRoomK44Encoder(k_sub, use_s2_j1=True, add_k33_odd=True)
        enc.pin_k44_from_witness(w_sub)
        deg_last = None
        if k_sub == 5:
            deg_last = sum(w_sub["c_ij"][(i, 4)] for i in range(4))
        enc.add_query_constraints(
            w_reqs=w_sub["w_by_c"],
            cr_c_max=(w_sub["Cr_C"] if k_sub >= 2 else None),
            enforce_c_ge1=False,
            deg_c_last_max=deg_last,
            sym_break=True,
        )
        res, _, dt = solve_cnf_with_lrat(enc.cnf, verify_lrat=False)
        require(res == "SAT", f"Positive SAT calibration FAILED on true geometric witness at k={k_sub}!")
        sat_times[k_sub] = dt
    print(f"[Phase 1C PASS] Positive SAT calibration passed 5/5 (k=1..5) on true geometric witness (ms={sat_times})", flush=True)

    # 1D. Negative UNSAT + lrat-check calibration at tighter impossible bounds on the EXACT matching k-apex
    #     X_AB = 4 witness core! MANDATORY GUARD: BEFORE every negative bound, solve the pinned base core
    #     WITHOUT the negative bound and require SAT!
    #     (i) k=1: base core SAT; adding w_0 >= 1 on X_AB = 4 core MUST be UNSAT (w_max(0) = 0!)
    enc1_base = CleanRoomK44Encoder(1, use_s2_j1=True, add_k33_odd=True)
    enc1_base.pin_k44_from_witness(w_by_k[1])
    res1b, _, dt1b = solve_cnf_with_lrat(enc1_base.cnf, verify_lrat=False)
    require(res1b == "SAT", "Base-core SAT guard FAILED at k=1!")
    enc1 = CleanRoomK44Encoder(1, use_s2_j1=True, add_k33_odd=True)
    enc1.pin_k44_from_witness(w_by_k[1])
    enc1.add_query_constraints(w_reqs=[1], sym_break=True)
    res1, sz1, dt1 = solve_cnf_with_lrat(enc1.cnf, verify_lrat=True)
    require(res1 == "UNSAT", "Expected UNSAT for k=1 w>=1 on X_AB=4 core!")

    #     (ii) k=2: base core SAT; adding c_{01} == 0 and M_0 + M_1 <= 15 (Lemma 2.4 -> UNSAT!)
    enc2_base = CleanRoomK44Encoder(2, use_s2_j1=True, add_k33_odd=True)
    enc2_base.pin_k44_from_witness(w_by_k[2])
    res2b, _, dt2b = solve_cnf_with_lrat(enc2_base.cnf, verify_lrat=False)
    require(res2b == "SAT", "Base-core SAT guard FAILED at k=2!")
    enc2_pin = CleanRoomK44Encoder(2, use_s2_j1=True, add_k33_odd=True)
    enc2_pin.pin_k44_from_witness(w_by_k[2])
    enc2_pin.cnf.add_at_most_k(enc2_pin.vars_c_ij(0, 1), 0)
    enc2_pin.cnf.add_at_most_k(enc2_pin.vars_M_c(0) + enc2_pin.vars_M_c(1), 15)
    res2, sz2, dt2 = solve_cnf_with_lrat(enc2_pin.cnf, verify_lrat=True)
    require(res2 == "UNSAT", "Expected UNSAT for pinned K_{2,4,4} c_{01}=0, M_0+M_1<=15 (Lemma 2.4)!")

    #     (iii) k=3: base core SAT; adding w=(0, 0, 0), Cr_3 <= 8 (strictly below cr(K_{3,8}) = 12!) -> UNSAT!
    enc3_base = CleanRoomK44Encoder(3, use_s2_j1=True, add_k33_odd=True)
    enc3_base.pin_k44_from_witness(w_by_k[3])
    res3b, _, dt3b = solve_cnf_with_lrat(enc3_base.cnf, verify_lrat=False)
    require(res3b == "SAT", "Base-core SAT guard FAILED at k=3!")
    enc3 = CleanRoomK44Encoder(3, use_s2_j1=True, add_k33_odd=True)
    enc3.pin_k44_from_witness(w_by_k[3])
    enc3.add_query_constraints(w_reqs=[0, 0, 0], cr_c_max=8, enforce_c_ge1=False, sym_break=True)
    res3, sz3, dt3 = solve_cnf_with_lrat(enc3.cnf, verify_lrat=True)
    require(res3 == "UNSAT", "Expected UNSAT for k=3 Cr_3 <= 8 (< cr(K_{3,8})=12)!")

    dt_ms = (time.perf_counter_ns() - t0) // 1000000
    print(
        f"[Phase 1D PASS] Base-core SAT guards 3/3 PASSED ({dt1b}/{dt2b}/{dt3b} ms) & Negative UNSAT + lrat-check 3/3 VERIFIED: "
        f"k=1 w>=1 [{sz1//1024} KB, {dt1} ms], "
        f"k=2 Lemma 2.4 (c01=0, M0+M1<=15) [{sz2//1024} KB, {dt2} ms], "
        f"k=3 Cr3<=8 [{sz3//1024} KB, {dt3} ms] (Phase 1 total {dt_ms} ms)",
        flush=True,
    )


# ---------------------------------------------------------------------------
# Phase 2: 50-Query Stratified Head-to-Head Comparison vs Original Encoder
# ---------------------------------------------------------------------------
def build_cleanroom_query(k, rA, rB, x_mask, ws, cr_max, deg4_max=None, enforce_c_ge1=False):
    enc = CleanRoomK44Encoder(k, use_s2_j1=True, add_k33_odd=True)
    rA_t = [ROTS_4[ci] for ci in rA]
    rB_t = [ROTS_4[ci] for ci in rB]
    x_bits = [(x_mask >> idx) & 1 for idx in range(36)]
    enc.pin_k44_core(rA_t, rB_t, x_bits)
    enc.add_query_constraints(
        w_reqs=list(ws),
        cr_c_max=cr_max,
        enforce_c_ge1=enforce_c_ge1,
        deg_c_last_max=deg4_max,
        sym_break=True,
    )
    return enc.cnf


def build_stratified_50_queries(orbs_49, orbs_f6):
    """50 stratified queries spanning K_{1,4,4}, K_{2,4,4}, K_{3,4,4}, K_{4,4,4}, K_{4,4,5}
    and w_1 in {4, 5, 6, 7, 8, 9, 10}, mixing tight SAT and UNSAT boundary cases."""
    def get_orb(w1, idx):
        pool = orbs_f6[w1] if w1 == 10 else orbs_49[w1]
        return pool[idx]

    specs = [
        # --- K_{1,4,4} (12 queries, w_1 = 4..10) ---
        ("Q01_K144_w4_sat",   1, 4,   0, (0,), None, None, False),
        ("Q02_K144_w4_unsat", 1, 4,   0, (1,), None, None, False),
        ("Q03_K144_w5_sat",   1, 5,   0, (1,), None, None, False),
        ("Q04_K144_w5_unsat", 1, 5,   0, (2,), None, None, False),
        ("Q05_K144_w6_bdy",   1, 6,   0, (2,), None, None, False),
        ("Q06_K144_w6_unsat", 1, 6,   0, (3,), None, None, False),
        ("Q07_K144_w7_bdy",   1, 7,   0, (2,), None, None, False),
        ("Q08_K144_w7_unsat", 1, 7,   0, (4,), None, None, False),
        ("Q09_K144_w8_unsat", 1, 8,   0, (5,), None, None, False),
        ("Q10_K144_w9_unsat", 1, 9,   0, (5,), None, None, False),
        ("Q11_K144_w10_t0a",  1, 10,  0, (2,), None, None, False),
        ("Q12_K144_w10_t0b",  1, 10, 700, (2,), None, None, False),
        # --- K_{2,4,4} (12 queries, w_1 = 5..10) ---
        ("Q13_K244_w5_lo",    2, 5,   0, (1, 1), 5,  None, False),
        ("Q14_K244_w5_hi",    2, 5,   0, (1, 1), 8,  None, False),
        ("Q15_K244_w6_22_6",  2, 6,   0, (2, 2), 6,  None, False),
        ("Q16_K244_w6_20_5",  2, 6,   5, (2, 0), 5,  None, False),
        ("Q17_K244_w6_22_9",  2, 6,   5, (2, 2), 9,  None, False),
        ("Q18_K244_w7_21_5",  2, 7,  10, (2, 1), 5,  None, False),
        ("Q19_K244_w8_22_6",  2, 8,   0, (2, 2), 6,  None, False),
        ("Q20_K244_w8_22_8",  2, 8,  50, (2, 2), 8,  None, False),
        ("Q21_K244_w9_22_5",  2, 9,  20, (2, 2), 5,  None, False),
        ("Q22_K244_w10_22_6", 2, 10, 10, (2, 2), 6,  None, False),
        ("Q23_K244_w10_22_6b",2, 10, 200,(2, 2), 6,  None, False),
        ("Q24_K244_w10_22_10",2, 10, 200,(2, 2), 10, None, False),
        # --- K_{3,4,4} (16 queries, w_1 = 5..10) ---
        ("Q25_K344_w5_111",   3, 5,   0, (1, 1, 1), 21, None, False),
        ("Q26_K344_w5_110u",  3, 5,   0, (1, 1, 0), 15, None, False),
        ("Q27_K344_w5_110s",  3, 5,   0, (1, 1, 0), 16, None, False),
        ("Q28_K344_w5_100",   3, 5,   2, (1, 0, 0), 14, None, False),
        ("Q29_K344_w6_210",   3, 6,   0, (2, 1, 0), 16, None, False),
        ("Q30_K344_w6_22m1",  3, 6,   0, (2, 2, -1), 15, None, False),
        ("Q31_K344_w6_200",   3, 6,   0, (2, 0, 0), 14, None, False),
        ("Q32_K344_w6_111u",  3, 6,  10, (1, 1, 1), 18, None, False),
        ("Q33_K344_w6_111s",  3, 6,  10, (1, 1, 1), 20, None, False),
        ("Q34_K344_w7_211",   3, 7,   0, (2, 1, 1), 16, None, False),
        ("Q35_K344_w7_220",   3, 7,   1, (2, 2, 0), 16, None, False),
        ("Q36_K344_w8_221",   3, 8,   0, (2, 2, 1), 17, None, False),
        ("Q37_K344_w8_111",   3, 8,   5, (1, 1, 1), 15, None, False),
        ("Q38_K344_w9_221",   3, 9,   0, (2, 2, 1), 16, None, False),
        ("Q39_K344_w9_111",   3, 9,  10, (1, 1, 1), 14, None, False),
        ("Q40_K344_w10_211",  3, 10,  0, (2, 1, 1), 14, None, False),
        # --- K_{4,4,4} (7 queries, w_1 = 5, 6) ---
        ("Q41_K444_w5_o0",    4, 5,   0, (1, 1, 1, 0), 35, None, False),
        ("Q42_K444_w5_o1",    4, 5,   1, (1, 1, 1, 0), 35, None, False),
        ("Q43_K444_w5_o2",    4, 5,   2, (1, 1, 1, 0), 35, None, False),
        ("Q44_K444_w5_o0_hi", 4, 5,   0, (1, 1, 1, 0), 38, None, False),
        ("Q45_K444_w6_222m1", 4, 6,   0, (2, 2, 2, -1), 36, None, False),
        ("Q46_K444_w6_222m2", 4, 6,   0, (2, 2, 2, -2), 29, None, False),
        ("Q47_K444_w6_2100",  4, 6,   0, (2, 1, 0, 0), 31, None, False),
        # --- K_{4,4,5} (3 queries, w_1 = 5, exact flagship deg4<=12 & c_ij>=1!) ---
        ("Q48_K445_w5_o0_u",  5, 5,   0, (1, 1, 1, 0, -1), 48, 12, True),
        ("Q49_K445_w5_o1_u",  5, 5,   1, (1, 1, 1, 0, -1), 48, 12, True),
        ("Q50_K445_w5_o0_s",  5, 5,   0, (1, 1, 1, 0, -1), 54, 16, True),
    ]
    require(len(specs) == 50, f"Expected 50 queries, got {len(specs)}")
    return [(lbl, k, w1, oidx, get_orb(w1, oidx), ws, cr_max, deg4, cge1) for lbl, k, w1, oidx, ws, cr_max, deg4, cge1 in specs]


def verify_phase_2_head_to_head():
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import verify_k445_exact_classical_92_unconditional_lrat as orig445
    import verify_k445_f6_lrat as origf6

    t0 = time.perf_counter_ns()
    cadical, _ = find_binaries()
    orbs_49 = orig445.verify_section_2()
    orbs_f6 = origf6.verify_section_2()
    queries = build_stratified_50_queries(orbs_49, orbs_f6)

    n_sat = 0
    n_unsat = 0
    total_lrat_kb = 0
    total_clean_ms = 0
    total_orig_ms = 0
    by_k = {1: [0, 0], 2: [0, 0], 3: [0, 0], 4: [0, 0], 5: [0, 0]}  # [sat, unsat]

    print("\n=== Phase 2: 50-Query Clean-Room vs Original Head-to-Head Soundness Audit ===", flush=True)
    for qi, (lbl, k, w1, oidx, (rA, rB, x_mask), ws, cr_max, deg4, cge1) in enumerate(queries, 1):
        # 1. Solve with 100% CLEAN-ROOM encoder (+ lrat-check on EVERY UNSAT!)
        cnf_clean = build_cleanroom_query(k, rA, rB, x_mask, ws, cr_max, deg4_max=deg4, enforce_c_ge1=cge1)
        st_clean, lrat_bytes, dt_clean = solve_cnf_with_lrat(cnf_clean, verify_lrat=True)
        total_clean_ms += dt_clean

        # 2. Solve with ORIGINAL black-box encoder
        t_o = time.perf_counter_ns()
        if k == 1:
            enc_orig = orig445.build_k144_enc(w1, rA, rB, x_mask, ws[0])
        elif k == 2:
            enc_orig = orig445.build_k244_enc(w1, rA, rB, x_mask, ws, cr_max)
        elif k == 3:
            enc_orig = orig445.build_k344_enc(w1, rA, rB, x_mask, ws, cr_max)
        elif k == 4:
            enc_orig = orig445.build_k444_enc(w1, rA, rB, x_mask, ws, cr_max)
        else:
            enc_orig = orig445.build_k445_enc(w1, rA, rB, x_mask, ws, cr_max, deg4_max=deg4, enforce_c_ge1=cge1)
        with tempfile.TemporaryDirectory(prefix="orig_k44_") as td:
            rc_orig = orig445.solve_sat_status(enc_orig, td, cadical, timeout=360)
        require(rc_orig in (10, 20), f"Original solver unexpected rc={rc_orig} on {lbl}")
        st_orig = "SAT" if rc_orig == 10 else "UNSAT"
        dt_orig = (time.perf_counter_ns() - t_o) // 1000000
        total_orig_ms += dt_orig

        # HARD STOP RULE: immediate failure on ANY disagreement!
        if st_clean != st_orig:
            raise RuntimeError(
                f"HARD STOP DISAGREEMENT on {lbl} (k={k}, w1={w1}, orb={oidx}, ws={ws}, cr_max={cr_max}, deg4={deg4}, cge1={cge1}): "
                f"CLEAN-ROOM={st_clean} vs ORIGINAL={st_orig}!"
            )

        if st_clean == "SAT":
            n_sat += 1
            by_k[k][0] += 1
            lrat_str = "-"
        else:
            n_unsat += 1
            by_k[k][1] += 1
            total_lrat_kb += lrat_bytes // 1024
            lrat_str = f"{lrat_bytes // 1024}KB VERIFIED"

        print(
            f"  [{qi:02d}/50 AGREE {st_clean:5s}] {lbl:20s} (k={k}, w1={w1:2d}, orb={oidx:3d}, ws={str(ws):17s}, cr={str(cr_max):4s}) "
            f"| clean={dt_clean:6d}ms ({cnf_clean.nvars}v/{len(cnf_clean.clauses)}c, lrat={lrat_str}) | orig={dt_orig:6d}ms",
            flush=True,
        )

    dt_tot = (time.perf_counter_ns() - t0) // 1000000
    print(
        f"\n[Phase 2 PASS] 50 / 50 (100.000%) EXACT AGREEMENT (ZERO DISAGREEMENTS!): "
        f"SAT={n_sat}, UNSAT={n_unsat} (all {n_unsat}/{n_unsat} clean-room LRAT proofs lrat-check VERIFIED, {total_lrat_kb} KB); "
        f"by_k(SAT,UNSAT)={by_k}; clean={total_clean_ms} ms, orig={total_orig_ms} ms, wall={dt_tot} ms",
        flush=True,
    )


def main():
    t0 = time.perf_counter_ns()
    verify_phase_1_witnesses()
    verify_phase_2_head_to_head()
    dt_ms = (time.perf_counter_ns() - t0) // 1000000
    print(f"ALL PHASES PASSED 100% in {dt_ms} ms", flush=True)


if __name__ == "__main__":
    main()
