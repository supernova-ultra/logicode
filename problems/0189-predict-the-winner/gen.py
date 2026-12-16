import json, random

random.seed(189)
N, V = 1000, 10**7


def win(a):
    n = len(a)
    dp = a[:]
    for l in range(n - 2, -1, -1):
        for r in range(l + 1, n):
            dp[r] = max(a[l] - dp[r], a[r] - dp[r - 1])
    return dp[n - 1] >= 0


tests = [[1, 5, 2], [1, 5, 233, 7], [0], [7], [1, 1], [2, 4, 55, 6, 8], [1, 1, 1], [0, 0, 7, 6, 5, 6, 1],
         [3, 9, 1, 2], [1, 3, 1], [10, 17, 11, 16, 17, 9, 14, 17, 18, 13, 11, 4, 17, 18, 15, 3, 13, 9, 11, 14]]
# Odd-length random arrays: both answers should appear.
seen = {True: 0, False: 0}
while min(seen.values()) < 6:
    n = random.choice([3, 5, 7, 9, 21, 51])
    a = [random.randint(0, 20) for _ in range(n)]
    w = win(a)
    if seen[w] < 6:
        seen[w] += 1
        tests.append(a)
for n in [100, 999, N]:
    for v in [10, V]:
        tests.append([random.randint(0, v) for _ in range(n)])
# Large odd n where player 1 loses (big values in the "wrong" places), checked by the brute DP.
for _ in range(40):
    a = [random.randint(0, 10) for _ in range(N - 1)]
    a[N // 2] = V
    if not win(a):
        tests.append(a)
        break
tests.append([V] * N)

tests.append([V if i % 2 else 0 for i in range(N - 1)])        # odd n, all big values on even positions
# Greedy-trap families: the bigger end hides a huge middle value.
tests.append([1, 5, V, 7] * 3 + [2])
for t in tests:
    assert 1 <= len(t) <= N and all(0 <= x <= V for x in t)
    print(json.dumps({"nums": t}))
