import json, random

random.seed(182)
N, V = 5 * 10**4, 5000
tests = [[1, 1, 2], [1, 1, 2, 3, 3], [], [1], [1, 1], [1, 1, 1], [1, 2, 3], [-1, -1, 0, 0, 0, 1], [5, 5, 5, 5, 6],
         [1, 2, 2], [1, 2, 2, 2], [-5000, -5000, 5000, 5000]]
for n in [10, 100, 1000, N]:
    for spread in [3, 100, V]:
        tests.append(sorted(random.randint(-spread, spread) for _ in range(n)))
tests.append([7] * N)
tests.append(list(range(-V, -V + N)) if N <= 2 * V + 1 else sorted(i % (2 * V + 1) - V for i in range(N)))
tests.append([i // 2 - V for i in range(2 * V)])
tests.append([-V] + [0] * (N - 2) + [V])
for t in tests:
    assert len(t) <= N and t == sorted(t) and all(-V <= x <= V for x in t)
    print(json.dumps({"head": t}))
