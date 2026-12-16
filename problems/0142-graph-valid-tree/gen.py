import json, random

random.seed(142)
NMAX, EMAX = 2000, 5000


def tree(n):
    return [[random.randrange(i), i] for i in range(1, n)]


def relabel(n, edges):
    p = random.sample(range(n), n)
    out = [[p[a], p[b]] if random.random() < 0.5 else [p[b], p[a]] for a, b in edges]
    random.shuffle(out)
    return out


def forest_plus_cycle(n):
    """n - 1 edges, but with a cycle: so the graph cannot be connected."""
    k = random.randint(3, max(3, n // 2))
    edges = [[i, i + 1] for i in range(k - 1)] + [[k - 1, 0]]          # cycle on 0..k-1
    rest = list(range(k, n))
    # the rest: a forest with two components hanging somewhere, total edges n - 1
    for v in rest[1:]:
        edges.append([random.choice([u for u in [random.randrange(k), random.choice(rest[:rest.index(v)])]]), v])
    return edges[:n - 1]


tests = [(5, [[0, 1], [0, 2], [0, 3], [1, 4]]), (5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]), (4, [[0, 1], [2, 3]]),
         (1, []), (2, []), (2, [[1, 0]]), (3, [[0, 1], [1, 2], [2, 0]]), (4, [[0, 1], [1, 2], [2, 0]]),
         (4, [[0, 1], [0, 2], [0, 3]]), (3, [[0, 1]]), (6, [[0, 1], [1, 2], [2, 0], [3, 4]])]
for n in [10, 100, 1000, NMAX]:
    t = tree(n)
    tests.append((n, relabel(n, t)))                                   # a tree
    tests.append((n, relabel(n, t[:-1])))                              # one edge short
    extra = t + [[a, b] for a, b in [random.sample(range(n), 2)] if [a, b] not in t and [b, a] not in t]
    tests.append((n, relabel(n, extra)))                               # one edge too many
    if n >= 10:
        tests.append((n, relabel(n, forest_plus_cycle(n))))            # right count, cycle + split
tests.append((NMAX, relabel(NMAX, [[i, i + 1] for i in range(NMAX - 1)])))           # a long path
tests.append((NMAX, relabel(NMAX, [[0, i] for i in range(1, NMAX)])))                 # a star
edges = set()
while len(edges) < EMAX:
    a, b = random.sample(range(101), 2)
    edges.add((min(a, b), max(a, b)))
tests.append((101, relabel(101, [list(e) for e in sorted(edges)])))
for n, e in tests:
    assert 1 <= n <= NMAX and len(e) <= EMAX
    assert all(0 <= a < n and 0 <= b < n and a != b for a, b in e)
    assert len({(min(a, b), max(a, b)) for a, b in e}) == len(e)
    print(json.dumps({"n": n, "edges": e}))
