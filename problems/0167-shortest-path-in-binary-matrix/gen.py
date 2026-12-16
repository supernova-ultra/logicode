import json, random

random.seed(167)
M = 300


def rnd(n, p):
    g = [[1 if random.random() < p else 0 for _ in range(n)] for _ in range(n)]
    g[0][0] = g[n - 1][n - 1] = 0
    return g


def serpentine(n):
    """Walls with gaps at alternating ends: the path must zigzag the whole grid."""
    g = [[0] * n for _ in range(n)]
    for r in range(1, n - 1, 2):
        for c in range(n):
            g[r][c] = 1
        g[r][n - 1 if (r // 2) % 2 == 0 else 0] = 0
    return g


tests = [[[0, 1], [1, 0]], [[0, 0, 0], [1, 1, 0], [1, 1, 0]], [[1, 0, 0], [1, 1, 0], [1, 1, 0]], [[0]], [[1]],
         [[0, 0], [0, 1]], [[0, 1], [1, 1]], [[0, 0, 0], [0, 1, 0], [0, 0, 0]], [[0, 1, 1], [1, 1, 1], [1, 1, 0]],
         [[0, 0, 1, 0], [1, 0, 1, 0], [1, 0, 1, 0], [0, 1, 0, 0]]]
for n, p in [(5, 0.3), (10, 0.4), (50, 0.4), (100, 0.45), (M, 0.3), (M, 0.4), (M, 0.45), (M, 0.6)]:
    tests.append(rnd(n, p))
tests.append([[0] * M for _ in range(M)])                       # straight diagonal: 300
tests.append(serpentine(M))
tests.append(serpentine(M - 1))
g = [[0] * M for _ in range(M)]
for i in range(M):
    g[i][M - 1 - i] = 1               # a one-cell anti-diagonal wall leaks: diagonal steps slip through it
tests.append(g)
g = [row[:] for row in g]
for i in range(1, M):
    g[i][M - i] = 1                   # two layers thick: now it really blocks
tests.append(g)
for g in tests:
    assert 1 <= len(g) <= M and all(len(r) == len(g) for r in g)
    print(json.dumps({"grid": g}))
