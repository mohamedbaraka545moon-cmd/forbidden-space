import hmac, hashlib, time


def naive(a: bytes, b: bytes) -> bool:
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if x != y:
            return False
    return True


def bench(fn, trials=2000):
    k = hashlib.sha256(b"correct").digest()
    w = hashlib.sha256(b"wrong").digest()
    ts = []
    for _ in range(trials):
        t0 = time.perf_counter_ns()
        fn(k, w)
        ts.append(time.perf_counter_ns() - t0)
    ts.sort()
    return ts[len(ts) // 2], ts[int(len(ts) * 0.95)]


if __name__ == "__main__":
    for name, fn in [("naive", naive), ("hmac.compare_digest", hmac.compare_digest)]:
        med, p95 = bench(fn)
        print(f"{name:>22}: median={med} ns  p95={p95} ns")
