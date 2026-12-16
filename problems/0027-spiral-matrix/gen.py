import json, random

random.seed(27)


def rect(m, n):
    return [[random.randint(-100, 100) for _ in range(n)] for _ in range(m)]


tests = [[[5]], [[1, 2, 3]], [[1], [2], [3]], [[1, 2], [3, 4]], [[1, 2, 3], [4, 5, 6]], [[1, 2], [3, 4], [5, 6]],
         [[1, 2, 3, 4, 5]], [[i * 4 + j for j in range(4)] for i in range(4)]]
for m, n in [(5, 7), (7, 5), (2, 50), (50, 2), (1, 100), (100, 1), (99, 100), (100, 100)]:
    tests.append(rect(m, n))
for t in tests:
    print(json.dumps({"matrix": t}))
