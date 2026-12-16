import json, random

random.seed(172)
N, V = 10**5, 10**9
tests = [[1, 2, 1], [1, 2, 3, 4, 3], [5], [-1], [1, 1], [1, 1, 1, 1], [2, 1], [3, 2, 1], [1, 2, 3], [5, 4, 3, 2, 1],
         [1, 5, 3, 6, 8], [100, 1, 11, 1, 120, 111, 123, 1, -1, -100], [-2, -1, -2], [0, -1, 0], [V, -V], [-V, V, -V]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(-V, V) for _ in range(n)])
    tests.append([random.randint(-3, 3) for _ in range(n)])
tests.append(list(range(N)))                       # increasing: last one wraps to -1
tests.append(list(range(N, 0, -1)))                # decreasing: every answer wraps to the first element
tests.append([7] * N)                              # all equal: all -1
tests.append([V] + [-V] * (N - 1))                 # every answer wraps to the start
tests.append([-V] * (N - 1) + [V])
tests.append([V - i for i in range(N - 1)] + [V])  # long decreasing run then the max: O(n²) wrap scan is slow
tests.append([i % 1000 for i in range(N)])
tests.append([(N - i) % 1000 for i in range(N)])
for t in tests:
    assert 1 <= len(t) <= N and all(-V <= x <= V for x in t)
    print(json.dumps({"nums": t}))
