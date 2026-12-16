import json, random

random.seed(20)
tests = [([1], 1), ([2, 1], 1), ([2, 1], 2), ([3, 3, 2], 2), ([-1, -1], 2), ([5, 5, 5, 5], 3), ([-10000, 10000], 2)]
for n in [10, 100, 1000, 100000, 100000]:
    nums = [random.randint(-10**4, 10**4) for _ in range(n)]
    for k in [1, n, random.randint(1, n), (n + 1) // 2]:
        tests.append((nums, k))
tests.append((list(range(-50000, 50000)) [::7], 5000))
tests.append(([7] * 100000, 54321))
tests.append((list(range(10**4, -10**4, -1)) * 5, 50000))
for nums, k in tests:
    print(json.dumps({"nums": nums, "k": k}))
