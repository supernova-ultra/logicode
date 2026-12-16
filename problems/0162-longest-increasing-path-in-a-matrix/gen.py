import json, random

random.seed(162)
M, V = 200, 2**31 - 1


def rnd(m, n, v):
    return [[random.randint(0, v) for _ in range(n)] for _ in range(m)]


def snake(m, n):
    g = [[0] * n for _ in range(m)]
    k = 0
    for i in range(m):
        cols = range(n) if i % 2 == 0 else range(n - 1, -1, -1)
        for j in cols:
            g[i][j] = k
            k += 1
    return g


def spiral(n):
    g = [[0] * n for _ in range(n)]
    i = j = d = 0
    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    seen = set()
    for k in range(n * n):
        g[i][j] = V - k                         # decreasing along the spiral: the path runs inward-out
        seen.add((i, j))
        x, y = i + dirs[d][0], j + dirs[d][1]
        if not (0 <= x < n and 0 <= y < n) or (x, y) in seen:
            d = (d + 1) % 4
            x, y = i + dirs[d][0], j + dirs[d][1]
        i, j = x, y
    return g


tests = [[[9, 9, 4], [6, 6, 8], [2, 1, 1]], [[3, 4, 5], [3, 2, 6], [2, 2, 1]], [[1]], [[1, 2]], [[2, 1]], [[1, 1]],
         [[7, 7], [7, 7]], [[1, 2, 3], [6, 5, 4], [7, 8, 9]], [[0, 2147483647]], [[2147483647], [0], [2147483647]]]
for m, n, v in [(5, 5, 10), (20, 20, 100), (50, 50, V), (M, M, 5), (M, M, V), (1, M, V), (M, 1, 3)]:
    tests.append(rnd(m, n, v))
tests.append(snake(M, M))                       # path of 40 000 cells
tests.append(spiral(M))
tests.append([[7] * M for _ in range(M)])
tests.append([[i + j for j in range(M)] for i in range(M)])
tests.append([[(i * M + j) % 3 for j in range(M)] for i in range(M)])
for g in tests:
    assert 1 <= len(g) <= M and 1 <= len(g[0]) <= M and all(len(r) == len(g[0]) for r in g)
    assert all(0 <= x <= V for r in g for x in r)
    print(json.dumps({"matrix": g}))
