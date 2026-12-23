import json, random

random.seed(213)
N, M = 10**5, 10**9
tests = [([1, 2, 2, 1], [2, 2]), ([4, 9, 5], [9, 4, 9, 8, 4]), ([1, 3], [2, 4]), ([0], [0]), ([0], [M]), ([M, M], [M, 0, M]),
         ([7] * 5, [7] * 3)]
for _ in range(15):
    k = random.randint(1, 15)
    tests.append(([random.randint(0, k) for _ in range(random.randint(1, 12))],
                  [random.randint(0, k) for _ in range(random.randint(1, 12))]))
base = random.sample(range(M), N)
other = random.sample(base, N // 2) + random.sample(range(M), N // 2)
random.shuffle(other)
tests += [(base, other), (list(range(N)), list(range(N, 2 * N))), (list(range(N)), list(range(N - 1, -1, -1))), ([5] * N, [5] * N)]
for a, b in tests:
    print(json.dumps({"nums1": a, "nums2": b}))
