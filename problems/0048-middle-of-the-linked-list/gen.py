import json, random

random.seed(48)
N, V = 10**5, 10**5
tests = [[1], [1, 2], [2, 1], [1, 2, 3], [1, 2, 3, 4], [1, 2, 3, 4, 5], [1, 2, 3, 4, 5, 6], [-V, V]]
for n in [9, 10, 99, 100, 1001, N - 1, N]:
    tests.append([random.randint(-V, V) for _ in range(n)])
tests.append(list(range(N)))
for t in tests:
    print(json.dumps({"head": t}))
