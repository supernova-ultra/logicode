import json, random

random.seed(77)
N = 10**5
tests = [[2, 0, 2, 1, 1, 0], [2, 0, 1], [0], [1], [2], [2, 2], [1, 0], [2, 1, 0], [0, 1, 2], [2, 2, 0, 0],
         [1, 2, 0, 2, 1, 0, 0, 2]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(0, 2) for _ in range(n)])
tests.append([2] * N)
tests.append([2] * (N // 2) + [0] * (N // 2))
tests.append([2, 1, 0] * (N // 3))
tests.append([random.choice([0, 2]) for _ in range(N)])
for t in tests:
    print(json.dumps({"nums": t}))
