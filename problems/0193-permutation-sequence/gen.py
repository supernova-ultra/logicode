import json, random
from math import factorial

random.seed(193)
tests = [(3, 3), (4, 9), (3, 1), (1, 1), (2, 1), (2, 2), (3, 6), (4, 1), (4, 24), (5, 61), (9, 362880), (9, 1), (9, 54494)]
for n in range(5, 18):
    f = factorial(n)
    for k in sorted({1, 2, f, f - 1, f // 2, f // 2 + 1, factorial(n - 1), factorial(n - 1) + 1, random.randint(1, f)}):
        tests.append((n, k))
tests.append((17, factorial(17)))
tests.append((16, 2**31))               # needs 64-bit k
tests.append((17, 2**40 + 12345))
for n, k in tests:
    assert 1 <= n <= 17 and 1 <= k <= factorial(n) and k < 2**53
    print(json.dumps({"n": n, "k": k}))
