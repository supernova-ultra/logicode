import json, random

random.seed(35)
V, N = 10**4, 10**5
tests = [[1], [-1], [0], [-3, -1, -2], [-2, -1], [-1, -2], [3, -10, 4], [4, -10, 3], [2, -1, 2],
         [-2, 1, -3, 4, -1, 2, 1, -5, 4], [5, 4, -1, 7, 8], [V, -V, V], [1, -1, 1, -1, 1]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(-V, V) for _ in range(n)])
tests.append([-V] * N)                                       # all negative: answer -10^4
tests.append([random.randint(-V, -1) for _ in range(N)])
tests.append([V] * N)                                        # answer 10^9
tests.append([random.randint(-V, V // 3) for _ in range(N)])
for t in tests:
    print(json.dumps({"nums": t}))
