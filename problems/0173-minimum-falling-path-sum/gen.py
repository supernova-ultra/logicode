import json, random

random.seed(173)
N, V = 500, 100
rnd = lambda n, lo=-V, hi=V: [[random.randint(lo, hi) for _ in range(n)] for _ in range(n)]
tests = [[[2, 1, 3], [6, 5, 4], [7, 8, 9]], [[-19, 57], [-40, -5]], [[5]], [[-100]], [[1, 2], [3, 4]],
         [[0, 1, 9], [9, 9, 0], [9, 9, 0]],                       # greedy start trap
         [[1, 0, 100], [100, 100, 0], [100, 100, 0]],
         [[100, -42, -46, -41], [31, 97, 10, -10], [-58, -51, 82, 89], [51, 81, 69, -51]],
         [[-1, -1, -1], [-1, -1, -1], [-1, -1, -1]],
         [[0, 0, 0, 0, 1], [100, 100, 100, 100, 0], [100, 100, 100, 0, 100], [100, 100, 0, 100, 100], [100, 0, 100, 100, 100]]]
for n in [3, 5, 10, 50, 200, N]:
    tests.append(rnd(n))
    tests.append(rnd(n, 0, 5))
tests.append(rnd(N, -V, -V + 3))
tests.append([[V] * N for _ in range(N)])
tests.append([[-V] * N for _ in range(N)])               # -50000
# A diagonal corridor of -100 that the greedy-per-row choice misses.
m = [[V] * N for _ in range(N)]
for r in range(N):
    m[r][min(r, N - 1)] = -V
m[0][N - 1] = -V + 1
tests.append(m)
# Zig-zag corridor near the border (edge handling).
m = [[V] * N for _ in range(N)]
for r in range(N):
    m[r][r % 2] = -V
tests.append(m)
m = [[V] * N for _ in range(N)]
for r in range(N):
    m[r][N - 1 - r % 2] = -V
tests.append(m)
for t in tests:
    n = len(t)
    assert 1 <= n <= N and all(len(row) == n and all(-V <= x <= V for x in row) for row in t)
    print(json.dumps({"matrix": t}))
