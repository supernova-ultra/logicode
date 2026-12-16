import json, random

random.seed(13)
tests = [[5], [1, 2], [2, 1], [3, 3, 3], [2, 4, 1], [3, 2, 6, 5, 0, 3], [1, 10000], [10000, 0, 10000]]
for n in [10, 100, 1000, 100000]:
    tests.append([random.randint(0, 10**4) for _ in range(n)])
tests.append(list(range(10**4, 0, -1)) * 10)
tests.append([10**4 - i // 10 for i in range(100000)])
for t in tests:
    print(json.dumps({"prices": t}))
