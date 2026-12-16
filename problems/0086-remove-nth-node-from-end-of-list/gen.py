import json, random

random.seed(86)
N, V = 10**5, 10**4
tests = [([1, 2, 3, 4, 5], 2), ([1], 1), ([1, 2], 1), ([1, 2], 2), ([1, 2, 3], 3), ([1, 2, 3], 1), ([5, 5, 5], 2),
         ([-V, V], 1)]
for L in [10, 100, 1000, N]:
    t = [random.randint(-V, V) for _ in range(L)]
    for n in sorted({1, 2, L // 2, L - 1, L} - {0}):
        tests.append((t, n))
for head, n in tests:
    assert 1 <= n <= len(head)
    print(json.dumps({"head": head, "n": n}))
