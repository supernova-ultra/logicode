import json, random

random.seed(26)


def square(n, lo=-1000, hi=1000):
    return [[random.randint(lo, hi) for _ in range(n)] for _ in range(n)]


tests = [[[7]], [[1, 2], [3, 4]], [[0, 0], [0, 1]], [[-1000, 1000], [1000, -1000]]]
tests.append([[i * 5 + j for j in range(5)] for i in range(5)])
for n in [3, 6, 7, 50, 199, 200]:
    tests.append(square(n))
tests.append([[1] * 200 for _ in range(200)])
for t in tests:
    print(json.dumps({"matrix": t}))
