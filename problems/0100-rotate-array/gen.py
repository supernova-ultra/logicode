import json, random

random.seed(100)
N = 10**5
LO, HI = -2**31, 2**31 - 1
tests = [([1, 2, 3, 4, 5, 6, 7], 3), ([-1, -100, 3, 99], 2), ([1, 2], 5), ([1], 0), ([1], 100000),
         ([1, 2, 3], 0), ([1, 2, 3], 3), ([1, 2, 3], 1), ([1, 2, 3], 2), ([1, 2, 3, 4, 5, 6], 4),
         ([LO, HI, 0], 1), ([5, 4, 3, 2, 1], 7), ([1, 2, 3, 4, 5, 6], 2)]
for n in [10, 100, 1000]:
    for k in [1, n - 1, random.randint(0, 10**5)]:
        tests.append(([random.randint(LO, HI) for _ in range(n)], k))
tests.append((list(range(N)), 1))
tests.append((list(range(N)), N - 1))
tests.append((list(range(N)), N))
tests.append(([random.randint(LO, HI) for _ in range(N)], 37199))
tests.append(([random.randint(-9, 9) for _ in range(N - 1)], 100000))       # k > n
tests.append(([random.randint(LO, HI) for _ in range(N)], 0))
for nums, k in tests:
    assert 1 <= len(nums) <= N and 0 <= k <= 10**5 and all(LO <= x <= HI for x in nums)
    print(json.dumps({"nums": nums, "k": k}))
