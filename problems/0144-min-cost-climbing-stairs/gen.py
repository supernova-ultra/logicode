import json, random

random.seed(144)
N = 10**5
tests = [[10, 15, 20], [1, 100, 1, 1, 1, 100, 1, 1, 100, 1], [0, 0], [5, 3], [3, 5], [999, 999], [1, 2, 3],
         [0, 1, 1, 0], [10, 1, 1, 10], [1, 999, 999, 1], [999, 0, 999, 0, 999]]
for n in [10, 100, 1000, N, N]:
    tests.append([random.randint(0, 999) for _ in range(n)])
tests.append([999] * N)
tests.append([0] * N)
tests.append([999 if i % 3 else 0 for i in range(N)])        # forces mixing 1- and 2-steps
tests.append([random.choice([0, 999]) for _ in range(N)])
for t in tests:
    assert 2 <= len(t) <= N and all(0 <= x <= 999 for x in t)
    print(json.dumps({"cost": t}))
