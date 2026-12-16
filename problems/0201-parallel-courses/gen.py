import json, random

random.seed(201)
N, M = 5000, 5000


def dag(n, m, spread=None):
    order = list(range(1, n + 1))
    random.shuffle(order)
    pos = {v: i for i, v in enumerate(order)}
    edges = set()
    tries = 0
    while len(edges) < m and tries < 50 * m:
        tries += 1
        i = random.randrange(n)
        j = random.randrange(n) if spread is None else min(n - 1, i + random.randint(1, spread))
        if i == j:
            continue
        a, b = order[min(i, j)], order[max(i, j)]
        edges.add((a, b))
    e = [list(x) for x in edges]
    random.shuffle(e)
    return e


tests = [(3, [[1, 3], [2, 3]]), (3, [[1, 2], [2, 3], [3, 1]]), (4, [[2, 1], [3, 1], [1, 4]]), (1, []), (2, []), (2, [[1, 2]]),
         (2, [[2, 1]]), (2, [[1, 2], [2, 1]]), (5, [[1, 2], [3, 4], [4, 5]]), (5, [[1, 5], [2, 5], [3, 5], [4, 5]]),
         (4, [[1, 2], [2, 3], [3, 2]]), (6, [[1, 2], [2, 3], [4, 5], [5, 6], [6, 4]]), (5, [[1, 2], [1, 3], [2, 4], [3, 4], [4, 5]])]
for _ in range(20):
    n = random.randint(1, 9)
    m = random.randint(0, min(12, n * (n - 1) // 2))
    tests.append((n, dag(n, m)))
for n, m, sp in [(100, 200, None), (1000, 3000, 5), (N, M, None), (N, M, 3), (N, M, 50)]:
    tests.append((n, dag(n, m, sp)))
chain = list(range(1, N + 1))
random.shuffle(chain)
tests.append((N, [[chain[i], chain[i + 1]] for i in range(N - 1)]))                         # answer 5000
tests.append((N, [[chain[i], chain[i + 1]] for i in range(N - 1)] + [[chain[-1], chain[0]]]))  # big cycle
e = dag(N, M - 1, 4)
x, y = random.sample(range(1, N + 1), 2)
tests.append((N, e + [[x, x % N + 1]] if [x % N + 1, x] not in e and [x, x % N + 1] not in e else e))
# Two DAG parts plus a small cycle hidden far away.
e = [[chain[i], chain[i + 1]] for i in range(2000)] + [[chain[4997], chain[4998]], [chain[4998], chain[4999]], [chain[4999], chain[4997]]]
tests.append((N, e))
tests.append((N, []))
# A long chain with one back edge in the middle: a cycle of 2001 courses.
tests.append((N, [[chain[i], chain[i + 1]] for i in range(N - 1)] + [[chain[3000], chain[1000]]]))
# A random DAG plus the reverse of one of its edges.
e = dag(N, M - 1, 20)
a, b = random.choice(e)
tests.append((N, e + [[b, a]]))
# Diamond layers: many edges, the longest path matters, not the edge count.
e = []
for layer in range(49):
    for a in range(100 * layer + 1, 100 * layer + 101, 10):
        for b in range(100 * layer + 101, 100 * layer + 201, 10):
            e.append([a, b])
tests.append((N, e[:M]))
for n, rel in tests:
    assert 1 <= n <= N and len(rel) <= M and len({tuple(r) for r in rel}) == len(rel)
    assert all(1 <= a <= n and 1 <= b <= n and a != b for a, b in rel)
    print(json.dumps({"n": n, "relations": rel}))
