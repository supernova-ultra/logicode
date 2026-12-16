import json, random

random.seed(160)
V = 10**6
INT_MAX = 2**31 - 1


def mst(pts):
    n = len(pts)
    dist = [float("inf")] * n
    used = [False] * n
    dist[0] = 0
    total = 0
    for _ in range(n):
        u = min((d, v) for v, d in enumerate(dist) if not used[v])[1]
        used[u] = True
        total += dist[u]
        for v in range(n):
            if not used[v]:
                dist[v] = min(dist[v], abs(pts[u][0] - pts[v][0]) + abs(pts[u][1] - pts[v][1]))
    return total


def rnd(n, v):
    s = set()
    while len(s) < n:
        s.add((random.randint(-v, v), random.randint(-v, v)))
    return [list(p) for p in sorted(s, key=lambda _: random.random())]


tests = [[[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]], [[3, 12], [-2, 5], [-4, 1]], [[0, 0]], [[0, 0], [1, 1]],
         [[-1000000, -1000000], [1000000, 1000000]], [[0, 0], [1, 0], [2, 0], [3, 0]], [[2, -3], [-17, -8], [13, 8], [-17, -15]]]
for n, v in [(10, 10), (100, 1000), (500, V), (1000, V), (1000, V), (1000, 100), (1000, 20)]:
    tests.append(rnd(n, v))
tests.append([[i, 0] for i in range(1000)])
tests.append([[i * 2000 - V, (i % 2) * 2000] for i in range(1000)])
grid = [[x * 1000, y * 1000] for x in range(32) for y in range(32)][:1000]
tests.append(grid)
for t in tests:
    assert 1 <= len(t) <= 1000 and len({tuple(p) for p in t}) == len(t)
    assert all(-V <= c <= V for p in t for c in p)
    assert mst(t) <= INT_MAX, mst(t)
    print(json.dumps({"points": t}))
