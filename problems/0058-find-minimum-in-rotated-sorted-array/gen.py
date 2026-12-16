import json, random

random.seed(58)
N, V = 10**5, 10**9


def rotated(n, k):
    a = sorted(random.sample(range(-V, V + 1), n))
    return a[k:] + a[:k]


tests = [[1], [-V], [3, 4, 5, 1, 2], [4, 5, 6, 7, 0, 1, 2], [11, 13, 15, 17], [2, 1], [1, 2], [3, 1, 2], [2, 3, 1],
         [V, -V]]
for n in [3, 10, 100, 1000, N]:
    for k in sorted({0, 1, n // 2, n - 1, random.randrange(n)}):
        tests.append(rotated(n, k))
for t in tests:
    print(json.dumps({"nums": t}))
