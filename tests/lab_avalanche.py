import os, sys, struct
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from fsp_kdf import derive_key


def hamming(a: bytes, b: bytes) -> int:
    return sum(bin(x ^ y).count("1") for x, y in zip(a, b))


def run(p=103, C=1.618033988749895, iters=10_000, trials=50):
    salt = b"\x00" * 16
    base = derive_key(p, C, salt, iters, 32)
    dists = []
    cb = struct.pack(">d", C)
    for t in range(trials):
        i = struct.unpack(">Q", cb)[0] ^ (1 << (t % 64))
        C2 = struct.unpack(">d", struct.pack(">Q", i))[0]
        if C2 == C:
            continue
        k2 = derive_key(p, C2, salt, iters, 32)
        dists.append(hamming(base, k2))
    avg = sum(dists) / len(dists)
    pct = 100.0 * avg / 256.0
    print(f"Trials: {len(dists)}")
    print(f"Avg Hamming distance: {avg:.1f} / 256 bits ({pct:.2f}%)")
    print(f"Expected for ideal crypto: ~50% (128/256)")
    print("VERDICT:", "PASS" if 45 <= pct <= 55 else "REVIEW")


if __name__ == "__main__":
    run()
