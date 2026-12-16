import json, random

random.seed(40)
V, E = 2000, 5000


def dag(n, m):
    """Random acyclic prerequisites: [a, b] with b earlier than a in a hidden order."""
    order = list(range(n))
    random.shuffle(order)
    pairs = set()
    m = min(m, n * (n - 1) // 2)
    while len(pairs) < m:
        i, j = random.sample(range(n), 2)
        if i > j:
            i, j = j, i
        pairs.add((order[j], order[i]))
    return [list(p) for p in pairs], order


def with_cycle(n, m, length):
    pairs, order = dag(n, m - length)
    s = set(map(tuple, pairs))
    cyc = random.sample(range(n), length)
    for k in range(length):
        a, b = cyc[(k + 1) % length], cyc[k]
        if (a, b) not in s:
            pairs.append([a, b])
            s.add((a, b))
    random.shuffle(pairs)
    return pairs


tests = [(1, []), (2, []), (2, [[1, 0]]), (2, [[0, 1]]), (2, [[1, 0], [0, 1]]),
         (3, [[1, 0], [2, 1]]), (3, [[0, 1], [1, 2], [2, 0]]), (4, [[1, 0], [2, 1], [3, 2], [1, 3]]),
         (3, [[1, 0], [2, 0], [2, 1]]), (5, [[1, 0], [2, 1], [4, 3], [3, 4]])]
for n, m in [(10, 15), (100, 300), (1000, 3000), (V, E)]:
    tests.append((n, dag(n, m)[0]))
    tests.append((n, with_cycle(n, m, random.randint(2, min(n, 50)))))
order = list(range(V))
random.shuffle(order)
chain = [[order[i + 1], order[i]] for i in range(V - 1)]
tests.append((V, chain))                                   # one long path: true
tests.append((V, chain + [[order[0], order[-1]]]))         # closed into one big cycle: false
tests.append((V, with_cycle(V, E, V)))
tests.append((V, [[i, 0] for i in range(1, V)]))           # everything after course 0
tests.append((V, [[0, i] for i in range(1, V)] + [[1, 0]]))
for n, pre in tests:
    assert len(pre) <= E and all(a != b for a, b in pre) and len(set(map(tuple, pre))) == len(pre)
    print(json.dumps({"numCourses": n, "prerequisites": pre}))
