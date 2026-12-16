import json, random

random.seed(155)
LIM = 2 * 10**9


def count(g):
    """Paths, and the largest dp value seen anywhere (JS/32-bit safety)."""
    n = len(g[0])
    dp = [0] * n
    dp[0] = 1
    peak = 1
    for row in g:
        for j in range(n):
            if row[j]:
                dp[j] = 0
            elif j:
                dp[j] += dp[j - 1]
            peak = max(peak, dp[j])
    return dp[-1], peak


def rnd(m, n, p):
    return [[1 if random.random() < p else 0 for _ in range(n)] for _ in range(m)]


def fits(g):
    # Every intermediate value must fit a signed 32-bit int too: some solutions keep a 2-D int table.
    return count(g)[1] <= LIM


def carved(m, n, paths, q):
    """All walls, then several random right/down paths opened, then a few extra cells opened."""
    g = [[1] * n for _ in range(m)]
    for _ in range(paths):
        i = j = 0
        g[0][0] = 0
        while (i, j) != (m - 1, n - 1):
            if i == m - 1 or (j < n - 1 and random.random() < n / (m + n)):
                j += 1
            else:
                i += 1
            g[i][j] = 0
    for i in range(m):
        for j in range(n):
            if g[i][j] and random.random() < q:
                g[i][j] = 0
    return g


def good(maker):
    while True:
        g = maker()
        c, _ = count(g)
        if fits(g) and c > 0:
            return g


tests = [[[0, 0, 0], [0, 1, 0], [0, 0, 0]], [[0, 1], [0, 0]], [[1, 0]], [[0]], [[1]], [[0, 0], [0, 1]],
         [[0, 0], [1, 1], [0, 0]], [[0, 1, 0, 0]], [[0], [1], [0]], [[0, 0, 0, 0, 0]], [[0, 0], [0, 0]]]
for m, n, p in [(5, 5, 0.2), (10, 10, 0.1), (15, 15, 0.15), (2, 100, 0.02), (20, 12, 0.2)]:
    tests.append(good(lambda: rnd(m, n, p)))
tests.append([[0] * 17 for _ in range(17)])                       # C(32, 16) = 601 080 390
tests.append([[0] * 18 for _ in range(17)])                       # C(33, 16) = 1 166 803 110
tests.append([[0] * 100])
tests.append([[0] for _ in range(100)])
for m, n, paths, q in [(100, 100, 2, 0.0), (100, 100, 3, 0.0), (100, 100, 4, 0.0), (100, 100, 3, 0.0),
                       (100, 50, 3, 0.0), (60, 100, 3, 0.0), (40, 40, 3, 0.0)]:
    tests.append(good(lambda: carved(m, n, paths, q)))
g = good(lambda: carved(100, 100, 2, 0.0))
g = [row[:] for row in g]
g[99][99] = 1                                                     # the end is blocked
tests.append(g)
g = good(lambda: carved(100, 100, 2, 0.0))
g = [row[:] for row in g]
g[0][0] = 1                                                       # the start is blocked
tests.append(g)
g = [[0] * 100 for _ in range(100)]
for j in range(100):
    g[50][j] = 1                                                  # a full wall: 0 paths, small values only
for i in range(51, 100):
    for j in range(100):
        g[i][j] = 1 if (i + j) % 7 else 0
tests.append(g if fits(g) else [[0, 1], [1, 0]])
for g in tests:
    assert 1 <= len(g) <= 100 and 1 <= len(g[0]) <= 100 and fits(g)
    print(json.dumps({"obstacleGrid": g}))
