import time
import random
from editdistance import brute_force_edit, dynamic_edit, apply_edit

def run_benchmark_dp(n):
    s = ''.join(random.choices('abcd', k=n))
    t = ''.join(random.choices('abcd', k=n))
    start = time.time()
    edit = dynamic_edit(s, t)
    elapsed = time.time() - start
    print(f"DP n={n} time={elapsed:.4f}s ops={len(edit)}")

def run_benchmark_bf(alphabet, n):
    s = ''.join(random.choices(alphabet, k=n))
    t = ''.join(random.choices(alphabet, k=n))
    start = time.time()
    edit = brute_force_edit(alphabet, s, t)
    elapsed = time.time() - start
    print(f"BruteForce n={n} s='{s}' t='{t}' time={elapsed:.4f}s ops={len(edit)}")

if __name__ == "__main__":
    print("=== Dynamic Programming Benchmark ===")
    for n in [100, 200, 400, 800, 1600]:
        run_benchmark_dp(n)

    print("\n=== Brute Force Benchmark ===")
    for n in [1, 2, 3, 4, 5]:
        run_benchmark_bf("abcd", n)