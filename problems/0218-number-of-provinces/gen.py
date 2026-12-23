import json, random

random.seed(218)


def matrix(n, edges):
    m = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for a, b in edges:
        m[a][b] = m[b][a] = 1
    return m


tests = [matrix(3, [(0, 1)]), matrix(3, []), matrix(3, [(0, 1), (1, 2)]), matrix(1, []), matrix(2, []), matrix(2, [(0, 1)]),
         matrix(4, [(0, 3), (1, 2)]), matrix(4, [(0, 3), (3, 1), (1, 2)])]
for _ in range(16):
    n = random.randint(2, 10)
    tests.append(matrix(n, [(random.randrange(n), random.randrange(n)) for _ in range(random.randint(0, n))]))
N = 200
order = list(range(N))
random.shuffle(order)
tests += [matrix(N, []), matrix(N, [(i, i + 1) for i in range(N - 1)]), matrix(N, list(zip(order, order[1:]))),
          matrix(N, [(i, j) for i in range(N) for j in range(i)]), matrix(N, [(i, i + 2) for i in range(N - 2)])]
for e in (60, 100, 150, 250):
    tests.append(matrix(N, [(random.randrange(N), random.randrange(N)) for _ in range(e)]))
for m in tests:
    print(json.dumps({"isConnected": m}))
