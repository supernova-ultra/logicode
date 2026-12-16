import json, random

random.seed(192)
N, V = 300, 10**4


def distinct(pts):
    seen, out = set(), []
    for p in pts:
        t = tuple(p)
        if t not in seen and all(-V <= c <= V for c in t):
            seen.add(t)
            out.append(list(t))
    return out


tests = [[[1, 1], [2, 2], [3, 3]], [[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]], [[0, 0]], [[0, 0], [5, 7]],
         [[0, 0], [0, 1], [0, 2], [1, 0]], [[0, 0], [1, 0], [2, 0], [0, 1]], [[-V, -V], [V, V], [0, 0]],
         [[0, 0], [1, 1], [2, 2], [1, -1], [2, -2], [3, -3]],
         [[2, 3], [3, 3], [-5, 3]], [[1, 1], [2, 2], [-1, -1], [3, 4]]]
for n in [5, 20, 100, N]:
    tests.append(distinct([[random.randint(-V, V), random.randint(-V, V)] for _ in range(n)]))
    tests.append(distinct([[random.randint(-3, 3), random.randint(-3, 3)] for _ in range(n)]))
# A planted line with a rational slope among random points.
for (a, b), k in [((3, 7), 40), ((-5, 2), 90), ((1, 0), 60), ((0, 1), 70), ((9999, 10000), 3)]:
    x0, y0 = random.randint(-100, 100), random.randint(-100, 100)
    line = [[x0 + t * a, y0 + t * b] for t in range(-(k // 2), k - k // 2)]
    rest = [[random.randint(-V, V), random.randint(-V, V)] for _ in range(N - k)]
    tests.append(distinct(line + rest)[:N])
# Float trap: slopes that differ by about 1e-8 must not merge.
pts = [[0, 0], [9999, 10000], [-9999, -10000], [9998, 9999], [-9998, -9999], [10000, 9999]]
tests.append(pts)
pts = [[0, 0]] + [[V - i, V - i - 1] for i in range(150)]          # one long near-diagonal line
pts += [[V - i, V - i] for i in range(1, 149)]                      # and the diagonal itself
tests.append(distinct(pts)[:N])
pts = [[i, i * i % 97] for i in range(N)]                            # parabola-ish, few collinear
tests.append(distinct(pts))
tests.append([[x, y] for x in range(-8, 9) for y in range(-8, 9)][:N])  # dense grid
for t in tests:
    assert 1 <= len(t) <= N and len({tuple(p) for p in t}) == len(t) and all(-V <= c <= V for p in t for c in p)
    print(json.dumps({"points": t}))
