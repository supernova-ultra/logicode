import json, random

random.seed(179)
N, V = 300, 10**9


def sorted_matrix(n, step_max, start):
    """Rows and columns non-decreasing: m[i][j] = max(up, left) + random step."""
    m = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            base = start if i == j == 0 else max(m[i - 1][j] if i else -V - 1, m[i][j - 1] if j else -V - 1)
            m[i][j] = base + (random.randint(0, step_max) if (i or j) else 0)
    return m


tests = [([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8), ([[-5]], 1), ([[1, 2], [1, 3]], 2), ([[1, 2], [1, 3]], 3),
         ([[1, 1], [1, 1]], 4), ([[-V, V], [V, V]], 1), ([[-V, V], [V, V]], 2), ([[-V, -V], [-V, -V]], 3),
         ([[1, 3, 5], [6, 7, 12], [11, 14, 14]], 6), ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 9)]
for n, step in [(3, 5), (10, 3), (50, 10), (100, 1000), (200, 2), (N, 0), (N, 1), (N, 10), (N, 10000)]:
    start = random.randint(-V, -V // 2)
    m = sorted_matrix(n, step, start)
    assert m[-1][-1] <= V
    for k in sorted({1, n * n, random.randint(1, n * n), (n * n + 1) // 2}):
        tests.append((m, k))
# Values that cross zero: the middle of a negative range must round down, not toward zero.
m = sorted_matrix(N, 3_300_000, -V)
assert m[-1][-1] <= V and m[-1][-1] > 0
for k in (1, N * N // 4, N * N // 2, N * N):
    tests.append((m, k))
# Mostly negative values: the middle must round down, not toward zero.
m = sorted_matrix(N, 5, -V)
tests.append((m, N * N // 3))
tests.append(([[-V] * N for _ in range(N - 1)] + [[V] * N], N * N - N + 1))
tests.append(([[(-V if i + j < N else V) for j in range(N)] for i in range(N)], N * (N + 1) // 2))
for m, k in tests:
    n = len(m)
    assert 1 <= n <= N and all(len(r) == n for r in m) and 1 <= k <= n * n
    assert all(-V <= x <= V for r in m for x in r)
    assert all(m[i][j] <= m[i][j + 1] for i in range(n) for j in range(n - 1))
    assert all(m[i][j] <= m[i + 1][j] for i in range(n - 1) for j in range(n))
    print(json.dumps({"matrix": m, "k": k}))
