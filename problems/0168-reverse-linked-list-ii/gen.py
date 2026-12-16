import json, random

random.seed(168)
N, V = 5 * 10**4, 5000
val = lambda: random.randint(-V, V)
tests = [([1, 2, 3, 4, 5], 2, 4), ([5], 1, 1), ([3, 5], 1, 2), ([3, 5], 2, 2), ([1, 2, 3], 1, 3), ([1, 2, 3], 1, 1),
         ([1, 2, 3], 3, 3), ([1, 2, 3, 4], 1, 3), ([1, 2, 3, 4], 2, 4), ([7, 7, 7, 1], 1, 4)]
for n in [10, 100, 1000, N]:
    a = [val() for _ in range(n)]
    l = random.randint(1, n); r = random.randint(l, n)
    tests.append((a, l, r))
a = [i % (2 * V + 1) - V for i in range(N)]
tests += [(a, 1, N), (a, 1, 1), (a, N, N), (a, 1, N - 1), (a, 2, N), (a, N // 2, N // 2 + 1)]
for t, l, r in tests:
    assert 1 <= len(t) <= N and 1 <= l <= r <= len(t) and all(-V <= x <= V for x in t)
    print(json.dumps({"head": t, "left": l, "right": r}))
