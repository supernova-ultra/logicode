import json, random

random.seed(195)
N, V, K = 10**5, 10**5, 10**9


def brute(a, k):
    best = None
    for i in range(len(a)):
        s = 0
        for j in range(i, len(a)):
            s += a[j]
            if s >= k and (best is None or j - i + 1 < best):
                best = j - i + 1
                break
    return best or -1


tests = [([1], 1), ([1, 2], 4), ([2, -1, 2], 3), ([-1], 1), ([5], 3), ([84, -37, 32, 40, 95], 167), ([17, 85, 93, -45, -21], 150),
         ([1, 1, 1], 3), ([-2, -1, 5], 5), ([2, -3, 2, 2], 4), ([3, -2, 5], 4), ([-28, 81, -20, 28, -29], 89),
         ([48, 99, 37, 4, -31], 140), ([V, -V, V], V), ([V] * 3, 3 * V), ([-V] * 3, 1)]
cnt = 0
while cnt < 30:
    n = random.randint(1, 12)
    a = [random.randint(-20, 20) for _ in range(n)]
    k = random.randint(1, 40)
    tests.append((a, k))
    cnt += 1
for n in [100, 1000, N]:
    a = [random.randint(-V, V) for _ in range(n)]
    for k in [1, V, 10 * V, 10**7, K]:
        tests.append((a, k))
    b = [random.randint(-V // 2, V) for _ in range(n)]          # drifting up: long answers
    for k in [10**6, 10**8, K]:
        tests.append((b, k))
tests.append(([V] * N, K))                                   # exactly 10^4 elements
tests.append(([V if i % 2 == 0 else -V + 1 for i in range(N)], 50000))
tests.append(([-1] * (N - 1) + [V], V))                       # only the last element
tests.append(([V] + [-1] * (N - 1), V))
# Sliding-window trap: a negative dip in the middle.
tests.append(([1] * 500 + [-V] + [1] * 500 + [V // 2] * 10, V // 2 + 5))
tests.append(([1, 1, -V] + [V // 3] * 3 + [1] * 10, V))
for a, k in tests:
    assert 1 <= len(a) <= N and all(-V <= x <= V for x in a) and 1 <= k <= K
    print(json.dumps({"nums": a, "k": k}))
