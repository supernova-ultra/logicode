import json, random

random.seed(128)


def perm_grid(n):
    v = random.sample(range(n * n), n * n)
    return [v[i * n:(i + 1) * n] for i in range(n)]


def snake(n):
    """A spiral of low values from the start to the end, with high walls elsewhere: a long path wins."""
    order, seen, (i, j), d = [], set(), (0, 0), 0
    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for _ in range(n * n):
        order.append((i, j)); seen.add((i, j))
        x, y = i + dirs[d][0], j + dirs[d][1]
        if not (0 <= x < n and 0 <= y < n) or (x, y) in seen:
            d = (d + 1) % 4
            x, y = i + dirs[d][0], j + dirs[d][1]
        i, j = x, y
    g = [[0] * n for _ in range(n)]
    for k, (a, b) in enumerate(order):
        g[a][b] = k
    return g


def corridor(n):
    """Low values along a winding corridor; everything else is higher."""
    g = [[0] * n for _ in range(n)]
    path = []
    for r in range(n):
        cols = range(n) if r % 4 == 0 else (range(n - 1, -1, -1) if r % 4 == 2 else [n - 1 if r % 4 == 1 else 0])
        path += [(r, c) for c in cols]
    rest = [(i, j) for i in range(n) for j in range(n) if (i, j) not in set(path)]
    vals = list(range(n * n))
    low, high = vals[:len(path)], vals[len(path):]
    random.shuffle(low); random.shuffle(high)
    for (i, j), v in zip(path, low):
        g[i][j] = v
    for (i, j), v in zip(rest, high):
        g[i][j] = v
    return g


tests = [[[0, 2], [1, 3]],
         [[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]],
         [[0]], [[3, 2], [0, 1]], [[0, 1], [2, 3]], [[1, 0], [2, 3]], [[3, 1], [2, 0]]]
for n in [3, 5, 10, 20, 35, 50, 50, 50]:
    tests.append(perm_grid(n))
tests.append(snake(50))
tests.append(snake(7))
tests.append(corridor(49))
tests.append(corridor(50))
g = perm_grid(50)                                      # start is the highest cell
flat = [x for r in g for x in r]
i = flat.index(2499)
g[0][0], g[i // 50][i % 50] = g[i // 50][i % 50], g[0][0]
tests.append(g)
for g in tests:
    n = len(g)
    assert 1 <= n <= 50 and all(len(r) == n for r in g)
    assert sorted(x for r in g for x in r) == list(range(n * n))
    print(json.dumps({"grid": g}))
