import json, random

random.seed(185)
N, V, K = 5 * 10**4, 100, 2 * 10**9
tests = [([1, 2, 3, 4, 5], 2), ([0, 1, 2], 4), ([], 0), ([], 5), ([1], 0), ([1], K), ([1, 2], 1), ([1, 2], 2), ([1, 2], 3),
         ([1, 2, 3, 4, 5], 0), ([1, 2, 3, 4, 5], 5), ([1, 2, 3, 4, 5], 4), ([1, 2, 3, 4, 5], 6), ([1, 2, 3], K)]
for n in [10, 100, 1000, N]:
    a = [random.randint(-V, V) for _ in range(n)]
    for k in [1, n - 1, n, n + 1, random.randint(0, n), K, K - 1, random.randint(0, K)]:
        tests.append((a, k))
a = [i % 201 - V for i in range(N)]
tests.append((a, K))                       # k steps one by one: far too slow
tests.append((a, N * 40000))               # 2·10^9 exactly, a multiple of n
for t, k in tests:
    assert len(t) <= N and all(-V <= x <= V for x in t) and 0 <= k <= K
    print(json.dumps({"head": t, "k": k}))
