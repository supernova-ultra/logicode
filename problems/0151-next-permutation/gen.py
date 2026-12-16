import json, random

random.seed(151)
N = 10**5
tests = [[1, 2, 3], [3, 2, 1], [1, 1, 5], [1, 3, 5, 4, 2], [1], [1, 1], [1, 2], [2, 1], [1, 5, 1], [5, 1, 1],
         [2, 3, 1], [1, 3, 2], [2, 2, 0, 4, 3, 1], [4, 2, 0, 2, 3, 2, 0], [0, 0, 4, 2, 1, 0], [100, 99, 100]]
for n in [5, 10, 100, 1000, N]:
    tests.append([random.randint(0, 3) for _ in range(n)])
    tests.append([random.randint(0, 100) for _ in range(n)])
tests.append(sorted([random.randint(0, 100) for _ in range(N)], reverse=True))       # wraps around
tests.append(sorted([random.randint(0, 100) for _ in range(N)]))                     # last two swap
t = sorted([random.randint(0, 100) for _ in range(N - 1)], reverse=True)
tests.append([0] + t)                                                                # change at the very front
tests.append([7] * N)
for t in tests:
    assert 1 <= len(t) <= N and all(0 <= x <= 100 for x in t)
    print(json.dumps({"nums": t}))
