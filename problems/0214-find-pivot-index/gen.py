import json, random

random.seed(214)
N, M = 10**5, 10**4
tests = [[1, 7, 3, 6, 5, 6], [1, 2, 3], [2, 1, -1], [5], [0], [0, 0, 0], [1, 1], [1, -1, 5], [-1, -1, 0, 1, 1, 0], [-1, -1, -1, 0, 1, 1],
         [10, -10, 3, 4, -4], [0, 1], [1, 0]]
for _ in range(20):
    tests.append([random.randint(-3, 3) for _ in range(random.randint(1, 9))])
half = [random.randint(-M, M) for _ in range(N // 2 - 1)]
tests += [[1] * (N - 1), [1] * N, half + [7] + half[::-1], [random.randint(1, M) for _ in range(N)], [0] * (N - 1) + [1],
          [1] + [0] * (N - 2) + [2]]
for a in tests:
    print(json.dumps({"nums": a}))
