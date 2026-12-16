import json, random

random.seed(157)
V = 10**4


def rnd(n, lo=-V, hi=V):
    return [[random.randint(lo, hi) for _ in range(i + 1)] for i in range(n)]


def greedy_trap(n):
    """Cheap steps on the left lead into an expensive bottom; the right side pays off."""
    t = [[0] * (i + 1) for i in range(n)]
    for i in range(n):
        for j in range(i + 1):
            t[i][j] = 1 if j == 0 else 2
    t[-1] = [V] * (n - 1) + [-V]
    return t


tests = [[[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]], [[-10]], [[1], [2, 3], [100, 100, 1]], [[1], [-5, -2], [3, 6, 1]],
         [[-1], [2, 3], [1, -1, -3]], [[0], [0, 0]], [[10000], [10000, -10000]]]
for n in [5, 10, 50, 100, 200, 200]:
    tests.append(rnd(n))
tests.append(rnd(200, 0, 3))
tests.append(rnd(200, -V, -V + 5))
tests.append([[V] * (i + 1) for i in range(200)])
tests.append([[-V] * (i + 1) for i in range(200)])
tests.append(greedy_trap(200))
tests.append(greedy_trap(7))
for t in tests:
    assert 1 <= len(t) <= 200 and all(len(r) == i + 1 for i, r in enumerate(t))
    assert all(-V <= x <= V for r in t for x in r)
    print(json.dumps({"triangle": t}))
