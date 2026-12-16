import json, random

random.seed(139)
N, V = 10**5, 10**9
tests = [[2, 7, 4, 1, 8, 1], [1], [3, 3], [1, 2], [10, 4, 2, 10], [5, 5, 5], [1000000000, 1], [9, 3, 2, 10],
         [31, 26, 33, 21, 40], [1, 1, 1, 1, 1, 1, 1]]
for n in [10, 100, 1000, N, N]:
    tests.append([random.randint(1, V) for _ in range(n)])
tests.append([random.randint(1, 10) for _ in range(N)])
tests.append([V] * (N - 1) + [1])
tests.append(list(range(1, N + 1)))
tests.append([2 ** (i % 30) for i in range(N)])
# Pairs of equal stones plus one: sorting once and smashing neighbours is wrong, the heap order matters.
tests.append([random.randint(1, 1000) for _ in range(N)])
for t in tests:
    assert 1 <= len(t) <= N and all(1 <= x <= V for x in t)
    print(json.dumps({"stones": t}))
