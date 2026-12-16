import json, random

random.seed(178)
N, V = 10**5, 10**4
tests = [[5, 2, 6, 1], [-1], [-1, -1], [1, 2], [2, 1], [1, 1, 1], [3, 2, 1], [1, 2, 3], [2, 0, 1], [-V, V], [V, -V],
         [0, 0, 1, 0, -1, 0], [26, 78, 27, 100, 33, 67, 90, 23, 66, 5, 38, 7, 35, 23, 52, 22, 83, 51, 98, 69, 81, 32, 78]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(-V, V) for _ in range(n)])
    tests.append([random.randint(-3, 3) for _ in range(n)])
tests.append(list(range(V, V - N, -1)) if N <= 2 * V + 1 else [V - i % (2 * V + 1) for i in range(N)])
tests.append([V - i * (2 * V) // (N - 1) for i in range(N)])      # non-increasing over the whole range
tests.append([-V + i * (2 * V) // (N - 1) for i in range(N)])     # non-decreasing: answers come from ties only
tests.append([7] * N)                                          # all equal: all zeros
tests.append([V] * (N // 2) + [-V] * (N // 2))                  # big answers: 5·10^4 each
tests.append([random.choice([-V, V]) for _ in range(N)])
for t in tests:
    assert 1 <= len(t) <= N and all(-V <= x <= V for x in t)
    print(json.dumps({"nums": t}))
