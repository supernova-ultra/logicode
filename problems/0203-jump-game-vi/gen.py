import json, random

random.seed(203)
N, V = 10**5, 10**4
tests = [([1, -1, -2, 4, -7, 3], 2), ([10, -5, -2, 4, 0, 3], 3), ([1, -5, -20, 4, -1, 3, -6, -3], 2), ([5], 1), ([-5], 3),
         ([1, 2], 1), ([-1, -2, -3], 1), ([-1, -2, -3], 2), ([0, -1, 5, -100, -1, 10], 2), ([3, -10, -1, -10, 3], 3),
         ([2, -1, -1, -1, 100, -100, -100, 1], 3), ([V, -V, -V, V], 2)]
for _ in range(30):
    n = random.randint(1, 12)
    tests.append(([random.randint(-10, 10) for _ in range(n)], random.randint(1, 5)))
for n, k in [(1000, 10), (N, 1), (N, 2), (N, 100), (N, 3000), (N, N), (N, 50000)]:
    tests.append(([random.randint(-V, V) for _ in range(n)], k))
# Mostly negative with rare positives: the deque must track exact window edges.
tests.append(([random.choice([-V, -V, -V, V]) for _ in range(N)], 4))
tests.append(([-V] * N, N))                    # jump straight to the end
tests.append(([-1] * N, 1))                    # must land on every index: -10^5
tests.append(([V] * N, 1))                     # 10^4 · 10^5 = 10^9: the largest score, still fits in 32 bits
# Decreasing values: a deque that never pops from the back grows to k.
tests.append((list(range(V, V - N // 10, -1)) * 10, 5000))
tests.append(([0] + [-V] * (N - 2) + [0], N - 1))
tests.append(([0] + [-V] * (N - 2) + [0], N - 2))
for a, k in tests:
    assert 1 <= len(a) <= N and 1 <= k <= N and all(-V <= x <= V for x in a)
    print(json.dumps({"nums": a, "k": k}))
