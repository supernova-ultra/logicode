import json, random

random.seed(190)
N, V, K = 10**5, 10**9, 2**31 - 1


def brute_small(a, k):
    for i in range(len(a)):
        s = a[i]
        for j in range(i + 1, len(a)):
            s += a[j]
            if s % k == 0:
                return True
    return False


tests = [([23, 2, 4, 6, 7], 6), ([23, 2, 6, 4, 7], 6), ([23, 2, 6, 4, 7], 13), ([0], 1), ([0, 0], 1), ([5, 0, 0], 3),
         ([1, 0], 2), ([1, 0], 1), ([1, 2, 3], 5), ([1, 2, 3], 6), ([1, 2, 3], 7), ([5], 5), ([5, 5], 5), ([0, 1, 0], 2),
         ([2, 4, 3], 6), ([1, 2, 12], 6), ([23, 6, 9], 6), ([6], 6), ([1, 1], 2), ([V, V], V), ([V - 1, 1], V), ([V, V], 2 * V),
         ([V, V], K), ([1, 3, 0, 6], 6), ([0, 5, 0], 5)]
# Small random cases with both answers.
cnt = {True: 0, False: 0}
while min(cnt.values()) < 10:
    n = random.randint(2, 12)
    a = [random.randint(0, 30) for _ in range(n)]
    k = random.randint(1, 200)
    b = brute_small(a, k)
    if cnt[b] < 10:
        cnt[b] += 1
        tests.append((a, k))
# Large false cases: k bigger than any prefix difference except trivial ones.
for n in [1000, N]:
    a = [random.randint(1, V) for _ in range(n)]
    tests.append((a, K))
    tests.append((a, random.randint(10**6, K)))
    tests.append((a, 1))                                    # always true for n >= 2
    tests.append((a, 2))
# All prefixes distinct mod k: false, and an O(n²) check is slow.
tests.append(([1] * N, N + 7))
tests.append(([1] * N, N))                                  # only the whole array works
tests.append(([1] * (N - 1) + [0], N - 1))
tests.append(([V] * N, K))
tests.append(([0] + [1] * (N - 1), 10**6))                  # the single 0 at the start must not count
for a, k in tests:
    assert 1 <= len(a) <= N and all(0 <= x <= V for x in a) and 1 <= k <= K
    print(json.dumps({"nums": a, "k": k}))
