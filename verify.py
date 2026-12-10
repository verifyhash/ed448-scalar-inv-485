#!/usr/bin/env python3
"""Standalone zero-dependency verifier for the VerifyHash Ed448 scalar inversion chain."""
import os, re, random

L = 2**446 - 0x8335dc163bb124b65129c96fde933d8d723a70aadc873d6d54a7bb0d
TARGET = L - 2
HERE = os.path.dirname(os.path.abspath(__file__))

def verify_acc(path):
    env = {"x": 1}
    S = M = 0
    ret = None
    with open(path) as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("//") or line.startswith("#"):
                continue
            if line.startswith("return "):
                ret = env[line.split()[1]]
                continue
            lhs, rhs = [p.strip() for p in line.split("=", 1)]
            if rhs.isdigit():
                env[lhs] = int(rhs)
            elif rhs.startswith("double("):
                env[lhs] = env[rhs[7:-1].strip()] * 2
                S += 1
            elif rhs.startswith("shift("):
                a, k = [p.strip() for p in rhs[6:-1].split(",")]
                k = int(k)
                env[lhs] = env[a] << k
                S += k
            elif rhs.startswith("add(shift("):
                m = re.match(r"add\(shift\((\w+),\s*(\d+)\),\s*(\w+)\)", rhs)
                k = int(m.group(2))
                env[lhs] = (env[m.group(1)] << k) + env[m.group(3)]
                S += k
                M += 1
            elif rhs.startswith("add("):
                a, b = [p.strip() for p in rhs[4:-1].split(",")]
                env[lhs] = env[a] + env[b]
                M += 1
            else:
                raise ValueError(f"Unrecognized instruction: {line}")
    assert ret == TARGET, f"Exponent mismatch: got {hex(ret)}, expected {hex(TARGET)}"
    return ret, S, M

def main():
    acc_path = os.path.join(HERE, "ed448_scalar_inv_439s_46m.acc")
    exp, S, M = verify_acc(acc_path)
    rng = random.Random(2026)
    for _ in range(100):
        x = rng.randrange(1, L)
        inv = pow(x, exp, L)
        assert (x * inv) % L == 1
    print(f"[PASS] Ed448 L - 2 verified exact + 100/100 random modular inverses")
    print(f"       Ops: {S + M} = {S}S + {M}M | S/M=0.80: {0.8*S+M:.2f} | S/M=0.92: {0.92*S+M:.2f}")

if __name__ == "__main__":
    main()
