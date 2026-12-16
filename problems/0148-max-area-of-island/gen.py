import json, random

random.seed(148)
M = 300
EX = [[0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
      [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
      [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
      [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0]]


def rnd(m, n, p):
    return [[1 if random.random() < p else 0 for _ in range(n)] for _ in range(m)]


def snake(m, n):
    g = [[0] * n for _ in range(m)]
    for i in range(0, m, 2):
        for j in range(n):
            g[i][j] = 1
        if i + 1 < m:
            g[i + 1][n - 1 if (i // 2) % 2 == 0 else 0] = 1
    return g


tests = [EX, [[0] * 8], [[1]], [[0]], [[1, 1], [1, 1]], [[1, 0], [0, 1]], [[1, 0, 1]], [[1], [1], [0], [1]],
         [[0, 1, 0], [1, 1, 1], [0, 1, 0]], [[1, 0, 1], [0, 1, 0], [1, 0, 1]]]
for m, n in [(5, 5), (20, 30), (100, 100), (M, M), (1, M), (M, 1)]:
    for p in [0.3, 0.5, 0.6]:
        tests.append(rnd(m, n, p))
tests.append([[1] * M for _ in range(M)])
tests.append([[(i + j) % 2 for j in range(M)] for i in range(M)])        # checkerboard: diagonals don't join
tests.append(snake(M, M))
for g in tests:
    assert 1 <= len(g) <= M and all(len(r) == len(g[0]) for r in g) and 1 <= len(g[0]) <= M
    print(json.dumps({"grid": g}))
