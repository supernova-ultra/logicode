import json, random

random.seed(122)
V = 10**9


def case(m, n, lo=-V, hi=V):
    a = sorted(random.randint(lo, hi) for _ in range(m))
    b = sorted(random.randint(lo, hi) for _ in range(n))
    return (a + [0] * n, m, b, n)


tests = [([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3), ([1], 1, [], 0), ([0], 0, [1], 1), ([2, 0], 1, [1], 1),
         ([1, 0], 1, [2], 1), ([4, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3), ([1, 2, 3, 0, 0, 0], 3, [4, 5, 6], 3),
         ([-1, 0, 0, 0], 1, [-1, -1, -1], 3), ([0, 0, 0], 0, [-5, 0, 5], 3), ([-3, 0, 7, 0, 0], 3, [-3, 7], 2),
         ([5, 5, 5, 0, 0], 3, [5, 5], 2)]
for m, n in [(5, 5), (0, 50), (50, 0), (100, 100), (199, 1), (1, 199), (150, 50)]:
    tests.append(case(m, n))
    tests.append(case(m, n, -3, 3))
tests.append(([-V] * 100 + [0] * 100, 100, [V] * 100, 100))
tests.append(([V] * 100 + [0] * 100, 100, [-V] * 100, 100))
for a, m, b, n in tests:
    assert len(a) == m + n and len(b) == n and 1 <= m + n <= 200
    assert a[:m] == sorted(a[:m]) and b == sorted(b) and all(x == 0 for x in a[m:])
    print(json.dumps({"nums1": a, "m": m, "nums2": b, "n": n}))
