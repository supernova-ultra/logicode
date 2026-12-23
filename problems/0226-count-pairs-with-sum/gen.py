import json, random

random.seed(226)
N, M = 5 * 10**4, 10**9
tests = [([1, 5, 3, 3, 3], 6), ([2, 2, 2, 2], 4), ([3], 6), ([1, 2], 3), ([1, 2], 4), ([0, 0, 0], 0), ([-1, 1, -1, 1], 0), ([M, -M, M], 0),
         ([-M, -M], -M), ([M, M - 1], M)]
for _ in range(14):
    r = random.randint(1, 6)
    tests.append(([random.randint(-r, r) for _ in range(random.randint(1, 12))], random.randint(-r, r)))
tests += [([5] * N, 10), ([random.randint(-1000, 1000) for _ in range(N)], 7), (random.sample(range(-M, M), N), 0), (list(range(N)), N)]
for a, t in tests:
    print(json.dumps({"nums": a, "target": t}))
