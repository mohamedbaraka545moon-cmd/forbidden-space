import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from fsp_kdf import derive_key

CASES = [
    {"p": 5,   "C": 1.618033988749895,  "salt_hex": "00112233445566778899aabbccddeeff", "iter": 1000},
    {"p": 7,   "C": 0.7853981633974483, "salt_hex": "ffeeddccbbaa99887766554433221100", "iter": 1000},
    {"p": 11,  "C": 3.141592653589793,  "salt_hex": "0123456789abcdef0123456789abcdef", "iter": 1000},
    {"p": 103, "C": 1.618033988749895,  "salt_hex": "deadbeefdeadbeefdeadbeefdeadbeef", "iter": 1000},
]
VECTORS_PATH = os.path.join(os.path.dirname(__file__), "..", "vectors", "test_vectors.json")


def build():
    out = []
    for c in CASES:
        salt = bytes.fromhex(c["salt_hex"])
        k = derive_key(c["p"], c["C"], salt, c["iter"], 32)
        out.append({**c, "expected_key_hex": k.hex()})
    return out


def verify(vecs):
    ok = True
    for v in vecs:
        salt = bytes.fromhex(v["salt_hex"])
        k = derive_key(v["p"], v["C"], salt, v["iter"], 32)
        match = (k.hex() == v["expected_key_hex"])
        print(f"[{'OK' if match else 'FAIL'}] p={v['p']} C={v['C']} it={v['iter']}")
        ok &= match
    return ok


if __name__ == "__main__":
    os.makedirs(os.path.dirname(VECTORS_PATH), exist_ok=True)
    if not os.path.exists(VECTORS_PATH):
        with open(VECTORS_PATH, "w") as f:
            json.dump(build(), f, indent=2)
        print(f"Generated {VECTORS_PATH}")
    else:
        with open(VECTORS_PATH) as f:
            vecs = json.load(f)
        sys.exit(0 if verify(vecs) else 1)
