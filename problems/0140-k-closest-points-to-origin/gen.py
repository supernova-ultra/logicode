import json, random

random.seed(140)
N, V = 10**5, 10**4
d = lambda p: p[0] ** 2 + p[1] ** 2


def unique_k(points, k):
    ds = sorted(d(p) for p in points)
    return k == len(points) or ds[k - 1] != ds[k]


def rnd(n, v=V):
    return [[random.randint(-v, v), random.randint(-v, v)] for _ in range(n)]


def make(points, k):
    while not unique_k(points, k):
        k = random.randint(1, len(points))
    return points, k


tests = [([[1, 3], [-2, 2]], 1), ([[3, 3], [5, -1], [-2, 4]], 2), ([[0, 0]], 1), ([[1, 1], [2, 2]], 2),
         ([[1, 0], [0, 2], [-3, 0]], 2), ([[10000, 10000], [-10000, -10000], [0, 1]], 1),
         ([[2, 2], [2, 2], [3, 3]], 2), ([[1, 2], [2, 1], [5, 5]], 2)]
for n in [10, 100, 1000, N, N]:
    tests.append(make(rnd(n), random.randint(1, n)))
tests.append(make(rnd(N), 1))
tests.append(make(rnd(N), N))
tests.append(make(rnd(N, 30), 1000))                   # many equal distances, k picked so the cut is clean
tests.append(make([[i % 200 - 100, i // 200 - 250] for i in range(N)], 777))
for pts, k in tests:
    assert 1 <= k <= len(pts) <= N and all(-V <= c <= V for p in pts for c in p) and unique_k(pts, k)
    print(json.dumps({"points": pts, "k": k}))
