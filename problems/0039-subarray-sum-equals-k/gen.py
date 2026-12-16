import json, random

random.seed(39)
N, V = 10**5, 1000
tests = [([1], 1), ([1], 0), ([0], 0), ([-1], -1), ([1, 1, 1], 2), ([1, 2, 3], 3), ([1, -1, 0], 0),
         ([3, 4, 7, 2, -3, 1, 4, 2], 7), ([0, 0, 0], 0), ([5, -5, 5, -5], 0), ([1000] * 5, 10**8),
         ([-1000, 1000], -1000), ([2, 2, 2], 4)]
for n in [10, 100, 1000]:
    tests.append(([random.randint(-3, 3) for _ in range(n)], random.randint(-3, 3)))
tests.append(([0] * N, 0))                                          # answer n(n+1)/2 > 2^31
tests.append(([random.choice([1, -1]) for _ in range(N)], 0))
tests.append(([random.randint(-V, V) for _ in range(N)], random.randint(-2000, 2000)))
tests.append(([random.randint(0, 2) for _ in range(N)], 10))
tests.append(([1] * N, 50000))
tests.append(([V] * N, 10**8))                                      # the whole array only
tests.append(([random.randint(-V, V) for _ in range(N)], -10**8))   # no answer
for nums, k in tests:
    print(json.dumps({"nums": nums, "k": k}))
