import subprocess, sys, os

HERE = os.path.dirname(__file__)
SCRIPTS = ["test_vectors.py", "lab_avalanche.py",
           "lab_bruteforce.py", "lab_constant_time.py"]


if __name__ == "__main__":
    failures = 0
    for s in SCRIPTS:
        print("=" * 60)
        print(f"RUNNING: {s}")
        print("=" * 60)
        result = subprocess.run([sys.executable, os.path.join(HERE, s)])
        if result.returncode != 0:
            failures += 1
    print("\n" + "=" * 60)
    print(f"SUMMARY: {len(SCRIPTS) - failures}/{len(SCRIPTS)} passed")
    print("=" * 60)
    sys.exit(0 if failures == 0 else 1)
