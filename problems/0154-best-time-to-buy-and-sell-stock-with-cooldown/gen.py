import json, random

random.seed(154)
N, V = 10**5, 1000
tests = [[1, 2, 3, 0, 2], [1], [1, 2], [2, 1], [1, 2, 4], [2, 1, 4], [6, 1, 6, 4, 3, 0, 2], [1, 4, 2], [1, 2, 1, 2],
         [1, 3, 1, 3, 1, 3], [3, 3, 3], [0, 1000, 0, 1000, 0, 1000], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1],
         [8, 6, 4, 3, 3, 2, 3, 5, 8, 3, 8, 2, 6]]
for n in [10, 100, 1000, N, N]:
    tests.append([random.randint(0, V) for _ in range(n)])
tests.append([random.randint(0, 3) for _ in range(N)])
tests.append([(i % 2) * V for i in range(N)])                      # zigzag: cooldown halves the trades
tests.append([(i % 3 == 1) * V for i in range(N)])                 # period 3 fits the cooldown exactly
tests.append(list(range(V + 1)) * (N // (V + 1)))
tests.append([V - i % (V + 1) for i in range(N)])
for t in tests:
    assert 1 <= len(t) <= N and all(0 <= x <= V for x in t)
    print(json.dumps({"prices": t}))
