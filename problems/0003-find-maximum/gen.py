import json, random

random.seed(3)
LIM = 10**9
tests = [
    [0], [-LIM], [LIM], [-1, -1, -1], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5],
    [-7, -3, -9, -3], [LIM, -LIM, LIM],
]
for n in [10, 100, 1000]:
    tests.append([random.randint(-LIM, LIM) for _ in range(n)])
tests.append([random.randint(-LIM, -1) for _ in range(1000)])
tests.append([random.randint(-LIM, LIM) for _ in range(100000)])
tests.append([random.randint(-LIM, -1) for _ in range(100000)])
for t in tests:
    print(json.dumps({"nums": t}))
