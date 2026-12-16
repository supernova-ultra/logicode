import json, random

random.seed(15)
tests = [[1], [0, 0, 0], [1, 2, 3], [0, 0, 1], [1, 0, 0], [-1, 0, -2, 0, 2147483647, -2147483648]]
for n in [10, 100, 1000, 100000]:
    tests.append([random.choice([0, 0, random.randint(-10**9, 10**9)]) for _ in range(n)])
tests.append([0] * 50000 + list(range(1, 50001)))
tests.append(list(range(1, 50001)) + [0] * 50000)
for t in tests:
    print(json.dumps({"nums": t}))
