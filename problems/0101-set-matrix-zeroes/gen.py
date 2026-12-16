import json, random

random.seed(101)
LO, HI = -2**31, 2**31 - 1


def grid(m, n, zeros, lo=LO, hi=HI):
    g = [[random.randint(lo, hi) or 1 for _ in range(n)] for _ in range(m)]
    for _ in range(zeros):
        g[random.randrange(m)][random.randrange(n)] = 0
    return g


tests = [[[1, 1, 1], [1, 0, 1], [1, 1, 1]], [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]], [[0]], [[5]],
         [[1, 0]], [[1], [0]], [[1, 2], [3, 4]], [[0, 0], [0, 0]],
         [[1, 2, 3], [4, 0, 6], [7, 8, 9], [0, 1, 1]],
         [[1, 1, 1], [0, 1, 2]],                          # zero only in the first column
         [[1, 0, 3], [4, 5, 6]],                          # zero only in the first row
         [[1, 2, 3, 4], [5, 0, 7, 8], [0, 10, 11, 12], [13, 14, 15, 0]],
         [[-1], [2], [3]], [[LO, HI], [HI, 0]]]
for m, n in [(3, 5), (10, 10), (50, 20), (1, 200), (200, 1)]:
    tests.append(grid(m, n, max(1, (m * n) // 40)))
tests.append(grid(200, 200, 0))
tests.append(grid(200, 200, 1))
tests.append(grid(200, 200, 30))
tests.append(grid(200, 200, 2000, -5, 5))
g = grid(200, 200, 0)
g[0][0] = 0
tests.append(g)
g = grid(200, 200, 0)
g[199][199] = 0
tests.append(g)
for g in tests:
    assert 1 <= len(g) <= 200 and all(len(r) == len(g[0]) and 1 <= len(r) <= 200 for r in g)
    print(json.dumps({"matrix": g}))
