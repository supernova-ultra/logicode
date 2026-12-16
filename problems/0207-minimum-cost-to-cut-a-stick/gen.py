import json, random

random.seed(207)
L, M = 10**6, 100
tests = [(7, [1, 3, 4, 5]), (9, [5, 6, 1, 4, 2]), (2, [1]), (3, [1, 2]), (3, [2, 1]), (10, [5]), (10, [1, 9]), (100, [99, 1, 50]),
         (30, [13, 25, 16, 20, 26, 5, 27, 8, 23, 14, 6, 15, 21, 24, 29, 1, 19, 9, 3]), (36, [13, 17, 15, 18, 3, 22, 27, 6, 35, 7, 11, 28, 26, 20, 4, 5, 21, 10, 8])]
for _ in range(30):
    n = random.randint(2, 20)
    k = random.randint(1, min(n - 1, 8))
    tests.append((n, random.sample(range(1, n), k)))
for n, k in [(1000, 50), (L, M), (L, M), (101, M), (L, 2), (200, M)]:
    tests.append((n, random.sample(range(1, n), k)))
# Clustered cuts near one end: cutting in the given order or at the middle is far from optimal.
tests.append((L, [i for i in range(1, 101)]))
tests.append((L, [L - i for i in range(1, 101)]))
tests.append((L, sorted(random.sample(range(1, 2000), 50)) + sorted(random.sample(range(L - 2000, L), 50))))
tests.append((L, sorted(random.sample(range(1, L), M), reverse=True)))
tests.append((L, [int(L * (1 - 0.5 ** (i + 1))) for i in range(19)] + list(range(1, 82))))
for n, cs in tests:
    assert 2 <= n <= L and 1 <= len(cs) <= min(n - 1, M) and len(set(cs)) == len(cs) and all(1 <= x <= n - 1 for x in cs)
    print(json.dumps({"n": n, "cuts": cs}))
