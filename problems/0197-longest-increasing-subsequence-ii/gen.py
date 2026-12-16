import json, random

random.seed(197)
N = V = 10**5
tests = [([4, 2, 1, 4, 3, 4, 5, 8, 15], 3), ([7, 4, 5, 1, 8, 12, 4, 7], 5), ([1, 5], 1), ([1], 1), ([5, 5, 5], 3),
         ([1, 2, 2, 3], 1), ([3, 2, 1], V), ([1, 3, 5, 7], 1), ([1, 3, 5, 7], 2), ([1, 100000], 99999), ([1, 100000], 99998),
         ([10, 1, 11, 2, 12, 3], 1), ([10, 1, 11, 2, 12, 3], 10), ([2, 4, 3, 5], 2)]
for _ in range(25):
    n = random.randint(1, 12)
    tests.append(([random.randint(1, 15) for _ in range(n)], random.randint(1, 6)))
for n, hi, k in [(1000, 1000, 5), (N, V, 1), (N, V, 10), (N, V, 1000), (N, V, V), (N, 50, 3), (N, V, 300)]:
    tests.append(([random.randint(1, hi) for _ in range(n)], k))
tests.append((list(range(1, N + 1)), 1))                      # answer 10^5
tests.append((list(range(1, N + 1)), V))
tests.append((list(range(N, 0, -1)), V))                      # answer 1
tests.append(([1 + (i * 7) % V for i in range(N)], 7))
tests.append(([(i // 2) + 1 for i in range(N)], 1))           # duplicates in pairs: strictness matters
tests.append(([1 + 2 * i for i in range(N // 2)] + [2 + 2 * i for i in range(N // 2)], 2))
# Long chains of +k: a "< k" mistake breaks them.
tests.append(([1 + 37 * i for i in range(2700)], 37))
for a, k in tests:
    assert 1 <= len(a) <= N and all(1 <= x <= V for x in a) and 1 <= k <= V
    print(json.dumps({"nums": a, "k": k}))
