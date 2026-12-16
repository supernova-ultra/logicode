import json, random

random.seed(23)
V = 10**6


def arr(n, lo=-V, hi=V):
    return sorted(random.randint(lo, hi) for _ in range(n))


tests = [
    ([], [1]), ([2], []), ([], [2, 3]), ([1], [1]), ([1, 1], [1, 1]), ([1, 2], [3]), ([3], [1, 2]),
    ([1, 3, 5], [2, 4, 6]), ([1, 2, 3], [4, 5, 6]), ([4, 5, 6], [1, 2, 3]), ([-V, V], [-V, V]),
    ([-V], [V]), ([V, V], [-V]), ([0, 0, 0], [-1, 1]),
]
for _ in range(6):
    tests.append((arr(random.randint(0, 50)), arr(random.randint(1, 50))))
tests.append((arr(1000), arr(1000)))
tests.append((arr(1000), arr(999)))
tests.append((arr(1), arr(1000)))
tests.append(([], arr(1000)))
tests.append((arr(1000, -V, 0), arr(1000, 0, V)))
tests.append((arr(1000, 5, 5), arr(1000, 5, 5)))
for a, b in tests:
    print(json.dumps({"nums1": a, "nums2": b}))
