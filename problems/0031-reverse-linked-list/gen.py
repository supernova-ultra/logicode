import json, random

random.seed(31)
V = 5000
tests = [[], [7], [1, 2], [2, 1], [5, 5, 5], [-5000, 0, 5000]]
for n in [10, 100, 1000, 50000]:
    tests.append([random.randint(-V, V) for _ in range(n)])
tests.append([i % 10001 - 5000 for i in range(50000)])
for t in tests:
    print(json.dumps({"head": t}))
