import json, random

random.seed(79)
N, V = 10**5, 10**4
tests = [([1, 3, -1, -3, 5, 3, 6, 7], 3), ([1], 1), ([1, -1], 1), ([1, -1], 2), ([9, 11], 2), ([4, -2], 2),
         ([7, 2, 4], 2), ([1, 3, 1, 2, 0, 5], 3), ([5, 5, 5, 5], 2), ([-7, -8, 7, 5, 7, 1, 6, 0], 4)]
for n in [10, 100, 1000, N]:
    for k in sorted({1, 2, n // 3, n // 2, n}):
        if k >= 1:
            tests.append(([random.randint(-V, V) for _ in range(n)], k))
tests.append(([-V + i * 2 * V // N for i in range(N)], N // 2))      # increasing
tests.append(([V - i * 2 * V // N for i in range(N)], N // 2))      # decreasing: the deque grows to k
t = [V] * N
tests.append((t, 777))
t = [random.randint(-V, V) for _ in range(N)]
tests.append((t, N - 1))
for nums, k in tests:
    assert 1 <= k <= len(nums) and all(-V <= x <= V for x in nums)
    print(json.dumps({"nums": nums, "k": k}))
