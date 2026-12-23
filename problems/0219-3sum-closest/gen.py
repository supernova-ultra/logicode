import json, random

random.seed(219)
N, M, T = 1000, 10**4, 10**5
tests = [([-1, 2, 1, -4], 1), ([0, 0, 0], 5), ([1, 1, 1, 3], 4), ([1, 1, 1, 0], -100), ([M, M, M], -T), ([-M, -M, -M], T),
         ([-3, -2, -5, 3, -4], -1), ([10, 20, 30, 40], 95), ([0, 2, 4, 6], 9)]
for _ in range(25):
    n = random.randint(3, 9)
    tests.append(([random.randint(-12, 12) for _ in range(n)], random.randint(-25, 25)))
# Even numbers and an odd target: ties between target - 1 and target + 1.
for _ in range(6):
    tests.append(([2 * random.randint(-8, 8) for _ in range(7)], 2 * random.randint(-10, 10) + 1))
even = [2 * random.randint(-M // 2, M // 2) for _ in range(N)]
tests += [(even, 12345), ([random.randint(-M, M) for _ in range(N)], 30001), ([random.randint(1, 5) for _ in range(N)], 16),
          ([3 * i for i in range(N)], 4001), ([random.randint(-M, M) for _ in range(N)], T)]
for a, t in tests:
    print(json.dumps({"nums": a, "target": t}))
