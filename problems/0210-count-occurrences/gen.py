import json, random

random.seed(210)
M = 10**9
tests = [([3, 7, 3, 1, 3], 3), ([5, 6], 4), ([1], 1), ([1], 2), ([0, 0, 0, 0], 0), ([-1, 1, -1], -1), ([M, -M, M], M),
         ([2, 1, 1, 1], 1), ([1, 1, 1, 2], 2)]
for _ in range(12):
    n = random.randint(1, 30)
    a = [random.randint(-3, 3) for _ in range(n)]
    tests.append((a, random.randint(-3, 3)))
a = [random.randint(-M, M) for _ in range(10**5)]
tests += [(a, a[777]), ([7] * 10**5, 7), ([random.randint(0, 1) for _ in range(10**5)], 1)]
for a, t in tests:
    print(json.dumps({"nums": a, "target": t}))
