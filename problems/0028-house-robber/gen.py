import json, random

random.seed(28)
V, N = 10**4, 10**5
tests = [[5], [0], [1, 2], [2, 1], [2, 1, 1, 2], [3, 4, 3], [5, 1, 1, 5], [1, 3, 1, 3, 100], [0, 0, 0],
         [10, 1, 1, 10, 1, 1, 10]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(0, V) for _ in range(n)])
tests.append([V] * N)                                    # answer 5·10^8
tests.append([random.choice([0, V]) for _ in range(N)])
tests.append([V if i % 3 == 0 else V - 1 for i in range(N)])
for t in tests:
    print(json.dumps({"nums": t}))
