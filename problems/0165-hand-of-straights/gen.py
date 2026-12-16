import json, random

random.seed(165)
N, V = 10**5, 10**9


def good(groups, k, lo, hi):
    hand = []
    for _ in range(groups):
        x = random.randint(lo, hi - k + 1)
        hand += range(x, x + k)
    random.shuffle(hand)
    return hand


def broken(hand):
    h = hand[:]
    i = random.randrange(len(h))
    h[i] = min(V, h[i] + random.choice([1, -1, 7])) if h[i] > 0 else h[i] + 1
    return h


tests = [([1, 2, 3, 6, 2, 3, 4, 7, 8], 3), ([1, 2, 3, 4, 5], 4), ([1], 1), ([5, 5], 1), ([1, 1, 2, 2], 2),
         ([1, 1, 2, 3], 2), ([2, 1], 2), ([1, 3], 2), ([8, 10, 12], 3), ([1, 2, 3, 3, 4, 4, 5, 6], 4),
         ([1, 1, 2, 2, 3, 3], 3), ([1, 2, 2, 3, 3, 4], 3), ([0, 1000000000], 2), ([999999999, 1000000000], 2),
         ([1, 2, 3, 2, 3, 4, 3, 4, 5], 3), ([1, 2, 3, 2, 3, 4, 3, 4, 6], 3)]
for groups, k, lo, hi in [(5, 3, 0, 20), (50, 4, 0, 100), (1000, 10, 0, 10**4), (N // 5, 5, 0, 1000),
                          (N // 100, 100, 0, V), (1, N, 0, V), (N // 2, 2, V - 10, V), (N, 1, 0, V)]:
    h = good(groups, k, lo, hi)
    tests.append((h, k))
    if k > 1:
        tests.append((broken(h), k))
h = good(N // 1000, 1000, 0, 10**6)
tests.append((h, 1000))
tests.append((h, 999 if len(h) % 999 == 0 else 500))
tests.append(([0] * (N // 2) + [1] * (N // 2), 2))                  # many copies: list scans get long
tests.append(([x for x in range(10) for _ in range(N // 10)], 10))
tests.append(([x for x in range(10) for _ in range(N // 10)][:-1] + [10], 10))
tests.append((list(range(N)), N))
tests.append((list(range(N - 1)) + [N], N))
for h, k in tests:
    assert 1 <= len(h) <= N and all(0 <= x <= V for x in h) and 1 <= k <= len(h)
    print(json.dumps({"hand": h, "groupSize": k}))
