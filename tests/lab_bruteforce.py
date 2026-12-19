import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from fsp_kdf import derive_key

SPACE = 2 ** 130
SECONDS_PER_YEAR = 60 * 60 * 24 * 365.25


def measure(p, iters, n=5):
    salt = b"\x00" * 16
    t0 = time.perf_counter()
    for i in range(n):
        derive_key(p, 1.0 + i * 1e-3, salt, iters, 32)
    dt = time.perf_counter() - t0
    return n / dt


if __name__ == "__main__":
    for iters in (1000, 10_000, 100_000, 500_000):
        rate = measure(103, iters)
        years = SPACE / rate / SECONDS_PER_YEAR
        print(f"iter={iters:>7}  rate={rate:8.1f} key/s  "
              f"years_to_2^130={years:.2e}")
