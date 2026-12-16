import json, random

random.seed(184)
N, V = 5 * 10**4, 100
tests = [[1, 2, 3, 4], [], [1], [1, 2, 3], [1, 2], [1, 2, 3, 4, 5], [5, 5, 5, 5], [0, 100], [1, 2, 3, 4, 5, 6]]
for n in [7, 10, 101, 1000, N - 1, N]:
    tests.append([random.randint(0, V) for _ in range(n)])
tests.append([i % 101 for i in range(N)])
for t in tests:
    assert len(t) <= N and all(0 <= x <= V for x in t)
    print(json.dumps({"head": t}))
