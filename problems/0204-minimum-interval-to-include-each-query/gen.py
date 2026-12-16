import json, random

random.seed(204)
N, V = 10**5, 10**7


def rand_iv(n, maxlen, hi=V):
    out = []
    for _ in range(n):
        l = random.randint(1, hi)
        out.append([l, min(hi, l + random.randint(0, maxlen))])
    return out


tests = [([[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]), ([[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22]), ([[1, 1]], [1]),
         ([[1, 1]], [2]), ([[5, 10]], [4, 5, 10, 11]), ([[1, V]], [1, V, V // 2]), ([[1, 3], [1, 3]], [3, 3, 1]),
         ([[1, 10], [3, 4], [6, 7]], [5, 4, 6, 2, 8]), ([[4, 5], [5, 8], [1, 9], [8, 10], [1, 6]], [7, 9, 3, 9, 3])]
for _ in range(30):
    n = random.randint(1, 8)
    tests.append((rand_iv(n, 6, 20), [random.randint(1, 22) for _ in range(random.randint(1, 8))]))
for n, q, maxlen, hi in [(1000, 1000, 100, 10**4), (N, N, 1000, V), (N, N, 10, 10**6), (N, N, V, V), (N, N, 50, 2 * 10**5)]:
    tests.append((rand_iv(n, maxlen, hi), [random.randint(1, hi) for _ in range(q)]))
# Nested intervals around one point: every query sees all of them (a naive scan is 10^10).
tests.append(([[V // 2 - i, V // 2 + i] for i in range(N)], [V // 2 + random.randint(-N, N) for _ in range(N)]))
# Long intervals first in left order, short ones later: stale heap entries must be skipped correctly.
iv = [[1, V]] + [[2 * i + 1, 2 * i + 2] for i in range(N - 1)]
tests.append((iv, [random.randint(1, 3 * N) for _ in range(N)]))
tests.append(([[i, i] for i in range(1, N + 1)], list(range(N, 0, -1))))
tests.append(([[1, 2]] * N, [3] * N))
for iv, qs in tests:
    assert 1 <= len(iv) <= N and 1 <= len(qs) <= N
    assert all(1 <= l <= r <= V for l, r in iv) and all(1 <= x <= V for x in qs)
    print(json.dumps({"intervals": iv, "queries": qs}))
