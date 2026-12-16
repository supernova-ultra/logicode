import json, random

random.seed(188)
N, E = 10**4, 4 * 10**4


def rnd(n, e, dag=False):
    edges = set()
    tries = 0
    while len(edges) < e and tries < 20 * e:
        tries += 1
        a, b = random.randrange(n), random.randrange(n)
        if dag and a >= b:
            continue
        edges.add((a, b))
    g = [[] for _ in range(n)]
    for a, b in sorted(edges):
        g[a].append(b)
    for row in g:
        random.shuffle(row)
    return g


tests = [[[1, 2], [2, 3], [5], [0], [5], [], []], [[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []], [[]], [[0]], [[1], []],
         [[1], [0]], [[], [0, 2], [2]], [[1], [2], [3], []], [[1], [2], [3], [1]], [[0], [0]], [[1, 2], [], [2]]]
for n, e in [(10, 15), (100, 150), (1000, 1200), (1000, 3000), (N, E), (N, 12000)]:
    tests.append(rnd(n, e))
    tests.append(rnd(n, e, dag=True))
# Long chain into a far cycle: everything before it is unsafe.
g = [[i + 1] for i in range(N - 1)] + [[N - 2]]
tests.append(g)
g = [[i + 1] for i in range(N - 1)] + [[]]
tests.append(g)                                   # one long safe chain (deep recursion)
# A safe DAG part and an unsafe part hanging off a self-loop.
g = [[] for _ in range(N)]
for i in range(N // 2 - 1):
    g[i] = [i + 1]
for i in range(N // 2, N - 1):
    g[i] = [i + 1, N // 2 - 1]
g[N - 1] = [N - 1]
tests.append(g)
for t in tests:
    n = len(t)
    assert 1 <= n <= N and sum(map(len, t)) <= E
    assert all(len(set(r)) == len(r) and all(0 <= x < n for x in r) for r in t)
    print(json.dumps({"graph": t}))
