import json, random

random.seed(217)
N = 10**5
tests = [([1, 1, 0, 0, 1, 1, 1, 0, 1], 2), ([0, 0, 1, 1, 0], 0), ([0, 0, 0], 3), ([0], 0), ([1], 0), ([0], 1), ([1], 1), ([0, 0], 1),
         ([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2)]
for _ in range(20):
    n = random.randint(1, 15)
    tests.append(([random.randint(0, 1) for _ in range(n)], random.randint(0, min(n, 4))))
rnd = lambda p: [1 if random.random() < p else 0 for _ in range(N)]
tests += [(rnd(0.5), 1000), (rnd(0.99), 10), (rnd(0.01), 50000), ([0] * N, 0), ([0] * N, N // 2), ([1] * N, 0), ([0, 1] * (N // 2), N // 4)]
for a, k in tests:
    print(json.dumps({"nums": a, "k": k}))
