import json, random

random.seed(111)
N, V = 3 * 10**4, 10**4
tests = [[7, 1, 5, 3, 6, 4], [1, 2, 3, 4, 5], [7, 6, 4, 3, 1], [5], [0], [1, 2], [2, 1], [3, 3, 3],
         [1, 5, 1, 5, 1, 5], [0, 10000], [10000, 0, 10000], [2, 1, 2, 0, 1], [6, 1, 3, 2, 4, 7],
         [1, 3, 2, 8, 4, 9]]                                  # one long trade 1→9 gives only 8
for n in [10, 100, 1000]:
    tests.append([random.randint(0, V) for _ in range(n)])
    tests.append([random.randint(0, 20) for _ in range(n)])
tests.append([random.randint(0, V) for _ in range(N)])
tests.append([0 if i % 2 == 0 else V for i in range(N)])     # profit 1.5 · 10^8
tests.append(list(range(V + 1)) + [V] * (N - V - 1))
tests.append([V - i % (V + 1) for i in range(N)])
tests.append([V] * N)
walk, x = [], V // 2
for _ in range(N):
    x = min(V, max(0, x + random.randint(-50, 50)))
    walk.append(x)
tests.append(walk)
for t in tests:
    assert 1 <= len(t) <= N and all(0 <= x <= V for x in t)
    print(json.dumps({"prices": t}))
