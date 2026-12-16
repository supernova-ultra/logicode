import json, random

random.seed(2)
LIM = 10**9
tests = [0, 1, -1, 2, -2, LIM, -LIM, LIM - 1, -(LIM - 1), -5, -8]
tests += [random.randint(-LIM, LIM) for _ in range(10)]
for n in tests:
    print(json.dumps({"n": n}))
