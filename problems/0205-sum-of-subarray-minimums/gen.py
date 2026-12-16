import json, random

random.seed(205)
N = V = 10**5
tests = [[3, 1, 2, 4], [11, 81, 94, 43, 3], [2, 2, 2], [1], [V], [1, 2], [2, 1], [1, 1], [3, 3, 1, 3, 3], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5],
         [2, 9, 7, 8, 3, 4, 6, 1], [4, 4, 2, 2, 4, 4]]
for _ in range(30):
    n = random.randint(1, 12)
    tests.append([random.randint(1, 5) for _ in range(n)])
for n, hi in [(1000, 1000), (N, V), (N, 3), (N, 100)]:
    tests.append([random.randint(1, hi) for _ in range(n)])
tests.append([V] * N)                           # all equal: double counting explodes
tests.append(list(range(1, N + 1)))             # increasing: the stack never pops
tests.append(list(range(N, 0, -1)))
tests.append([1 if i == N // 2 else V for i in range(N)])
tests.append([(i % 2) * (V - 1) + 1 for i in range(N)])
for t in tests:
    assert 1 <= len(t) <= N and all(1 <= x <= V for x in t)
    print(json.dumps({"arr": t}))
