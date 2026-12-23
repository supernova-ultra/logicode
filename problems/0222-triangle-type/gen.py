import json, random

random.seed(222)
M = 10**9
tests = [(3, 4, 5), (5, 5, 8), (1, 1, 2), (2, 2, 2), (1, 2, 3), (3, 1, 2), (2, 3, 1), (8, 5, 5), (5, 8, 5), (1, 1, 1), (10, 1, 1), (1, 10, 1),
         (M, M, M), (M, M, 1), (M, 1, M), (1, M, M), (M, M - 1, M - 2), (M, M // 2, M // 2), (4, 4, 7), (4, 4, 8), (4, 4, 9), (7, 3, 5)]
for _ in range(14):
    tests.append(tuple(random.randint(1, 12) for _ in range(3)))
for a, b, c in dict.fromkeys(tests):
    print(json.dumps({"a": a, "b": b, "c": c}))
