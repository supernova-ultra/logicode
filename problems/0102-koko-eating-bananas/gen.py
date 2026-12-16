import json, random

random.seed(102)
N, P, H = 10**4, 10**9, 10**9


def hours(piles, k):
    return sum((p + k - 1) // k for p in piles)


tests = [([3, 6, 7, 11], 8), ([30, 11, 23, 4, 20], 5), ([30, 11, 23, 4, 20], 6), ([1], 1), ([1], 10**9),
         ([10**9], 1), ([10**9], 2), ([10**9], 10**9), ([10**9], 10**9 - 1), ([2, 2], 2), ([2, 2], 3),
         ([2, 2], 4), ([312884470], 312884469), ([5, 5, 5, 5], 5), ([1, 1, 1, 999999999], 10)]
for n in [10, 100, 1000]:
    piles = [random.randint(1, 10**6) for _ in range(n)]
    total = sum(piles)
    for h in [n, n + 1, random.randint(n, total), total, total + 5]:
        tests.append((piles, min(h, H)))
big = [random.randint(1, P) for _ in range(N)]
for h in [N, N + 1, 10**6, 5 * 10**8, H]:
    tests.append((big, h))
tests.append(([P] * N, N))                          # hours(k) reaches 10^13 for small k
tests.append(([P] * N, H))
tests.append(([1] * N, N))
tests.append(([random.randint(1, 100) for _ in range(N)], H))
for piles, h in tests:
    assert 1 <= len(piles) <= N and len(piles) <= h <= H and all(1 <= p <= P for p in piles)
    print(json.dumps({"piles": piles, "h": h}))
