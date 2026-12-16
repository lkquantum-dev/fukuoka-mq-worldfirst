#!/usr/bin/env python3
"""
Independent zero-dependency verifier & salted SHA-256 commitment tool
for Fukuoka MQ Challenge Type III (GF(31), m = 2n, graded reverse lex order).
"""
import hashlib
import re
import secrets
import sys


def load_challenge_type3(path: str):
    n = m = seed = None
    polys = []
    started = False
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not started:
                if "Number of variables" in s:
                    n = int(s.split(":")[1].strip())
                elif "Number of polynomials" in s:
                    m = int(s.split(":")[1].strip())
                elif s.startswith("Seed"):
                    seed = int(s.split(":")[1].strip())
                elif "*****" in s:
                    started = True
                continue
            if not s:
                continue
            toks = re.findall(r"\d+", s)
            if toks:
                polys.extend(int(t) % 31 for t in toks)
    assert n is not None and m is not None, "Missing n/m header"
    Q = (n + 1) * (n + 2) // 2
    assert len(polys) == m * Q, f"Expected {m*Q} coeffs, got {len(polys)}"
    return n, m, seed, [polys[i * Q : (i + 1) * Q] for i in range(m)]


def parse_solution_gf31(raw: str, n: int):
    vals = [int(t) % 31 for t in re.findall(r"\d+", raw)]
    assert len(vals) == n, f"Expected {n} GF(31) integers, got {len(vals)}"
    return vals


def verify_type3(n: int, m: int, polys, x):
    bad = 0
    for p in polys:
        acc = 0
        idx = 0
        for j in range(n):
            xj = x[j]
            for i in range(j + 1):
                acc += p[idx] * x[i] * xj
                idx += 1
        for i in range(n):
            acc += p[idx] * x[i]
            idx += 1
        acc += p[idx]
        if acc % 31 != 0:
            bad += 1
    return bad


def main():
    if len(sys.argv) < 3:
        print("Usage: verify_mq_type3.py <challenge-3-N-S.txt> <solution_file_or_vector> [--commit [salt_hex]]")
        sys.exit(2)
    chal_path = sys.argv[1]
    sol_arg = sys.argv[2]
    do_commit = "--commit" in sys.argv[3:]
    salt_hex = None
    if do_commit:
        ci = sys.argv.index("--commit")
        if ci + 1 < len(sys.argv):
            salt_hex = sys.argv[ci + 1]
        else:
            salt_hex = secrets.token_hex(32)

    with open(chal_path, "rb") as f:
        chal_sha256 = hashlib.sha256(f.read()).hexdigest()

    n, m, seed, polys = load_challenge_type3(chal_path)
    if sol_arg.startswith("["):
        sol_raw = sol_arg
    else:
        with open(sol_arg, "r", encoding="utf-8") as f:
            sol_raw = f.read()
    x = parse_solution_gf31(sol_raw, n)
    bad = verify_type3(n, m, polys, x)
    canon = "[" + ", ".join(str(v) for v in x) + "]"

    print(f"Challenge : {chal_path}")
    print(f"ChalSHA256: {chal_sha256}")
    print(f"Params    : Type III (GF(31)), n={n}, m={m}, Seed={seed}")
    print(f"Residual  : {bad} / {m} nonzero equations")
    print(f"STATUS    : {'PASS' if bad == 0 else 'FAIL'}")
    if bad != 0:
        sys.exit(1)

    if do_commit:
        preimage = (
            f"Fukuoka-MQ-TypeIII-n{n}-m{m}-seed{seed}|"
            f"chal_sha256={chal_sha256}|"
            f"answer={canon}|"
            f"salt={salt_hex}"
        )
        commit_hash = hashlib.sha256(preimage.encode("utf-8")).hexdigest()
        print(f"CommitHash: {commit_hash}")
        print(f"Preimage  : {preimage}")


if __name__ == "__main__":
    main()
