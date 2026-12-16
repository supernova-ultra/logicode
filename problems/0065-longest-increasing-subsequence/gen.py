import json, random

random.seed(65)
N, V = 10**5, 10**9
tests = [[1], [10, 9, 2, 5, 3, 7, 101, 18], [0, 1, 0, 3, 2, 3], [7, 7, 7, 7, 7, 7, 7], [1, 2], [2, 1], [1, 1],
         [4, 10, 4, 3, 8, 9], [3, 5, 6, 2, 5, 4, 19, 5, 6, 7, 12], [-V, V], [1, 3, 6, 7, 9, 4, 10, 5, 6]]
for n in [10, 100, 1000, N]:
    tests.append([random.randint(-V, V) for _ in range(n)])
tests.append(list(range(-N // 2, N // 2)))                       # all increasing
tests.append(list(range(N, 0, -1)))                              # all decreasing
tests.append([5] * N)
tests.append([random.randint(1, 50) for _ in range(N)])          # many equal values
t = []
for block in range(316):                                         # long decreasing blocks, increasing between them
    t += list(range(block * 1000 + 316, block * 1000, -1))
tests.append(t[:N])
for t in tests:
    print(json.dumps({"nums": t}))
