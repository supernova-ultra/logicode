import json, random

random.seed(1)
LIM = 2 * 10**9
tests = [(0, 0), (LIM, LIM), (-LIM, -LIM), (LIM, -LIM), (2147, -2147), (1, -1)]
for _ in range(10):
    tests.append((random.randint(-LIM, LIM), random.randint(-LIM, LIM)))
for a, b in tests:
    print(json.dumps({"a": a, "b": b}))
