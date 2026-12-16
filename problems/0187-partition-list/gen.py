import json, random

random.seed(187)
N, V, X = 5 * 10**4, 100, 200
tests = [([1, 4, 3, 2, 5, 2], 3), ([2, 1], 2), ([], 0), ([1], 0), ([1], 1), ([1], 2), ([3, 1, 2], 2), ([1, 2, 3], 0),
         ([1, 2, 3], 4), ([3, 2, 1], 2), ([5, 5, 5], 5), ([1, 4, 3, 0, 2, 5, 2], 3), ([4, 3, 2, 5, 2], 3), ([-V, V], -200),
         ([-V, V], 200), ([2, 2, 1, 1], 2)]
for n in [10, 100, 1000, N]:
    a = [random.randint(-V, V) for _ in range(n)]
    for x in [0, random.randint(-V, V), -X, X, a[0], a[-1]]:
        tests.append((a, x))
    b = [random.randint(-3, 3) for _ in range(n)]
    tests.append((b, 0))
tests.append(([V - i % 201 for i in range(N)], 0))
tests.append(([i % 2 * 10 for i in range(N)], 5))  # alternating: the last "rest" node points into "less" if not cut
for t, x in tests:
    assert len(t) <= N and all(-V <= v <= V for v in t) and -X <= x <= X
    print(json.dumps({"head": t, "x": x}))
