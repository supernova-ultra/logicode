import json, random

random.seed(224)
N, M = 10**5, 10**9
tests = [[50, 80, 70, 80], [5, 5, 5], [1, 2], [2, 1], [0], [0, 0], [0, 1], [1, 0], [M, M - 1, M], [3, 2, 1], [1, 2, 3], [9, 9, 1], [1, 9, 9]]
for _ in range(12):
    tests.append([random.randint(0, 8) for _ in range(random.randint(1, 9))])
tests += [[random.randint(0, M) for _ in range(N)], [M] * N, [M] * (N - 1) + [0], list(range(N)), list(range(N, 0, -1))]
for a in tests:
    print(json.dumps({"nums": a}))
