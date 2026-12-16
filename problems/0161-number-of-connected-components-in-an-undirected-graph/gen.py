import json, random

random.seed(161)
NMAX, EMAX = 10**5, 2 * 10**5


def relabel(n, edges):
    p = random.sample(range(n), n)
    out = [[p[a], p[b]] if random.random() < 0.5 else [p[b], p[a]] for a, b in edges]
    random.shuffle(out)
    return out


def rnd(n, m):
    s = set()
    m = min(m, n * (n - 1) // 2)
    while len(s) < m:
        a, b = random.sample(range(n), 2)
        s.add((min(a, b), max(a, b)))
    return [list(e) for e in sorted(s)]


def clusters(n, k, extra):
    """k separate trees plus extra edges inside them."""
    cut = sorted(random.sample(range(1, n), k - 1))
    bounds = [0] + cut + [n]
    edges = set()
    for lo, hi in zip(bounds, bounds[1:]):
        for v in range(lo + 1, hi):
            edges.add((random.randrange(lo, v), v))
        for _ in range(extra):
            if hi - lo >= 2:
                a, b = random.sample(range(lo, hi), 2)
                edges.add((min(a, b), max(a, b)))
    return [list(e) for e in sorted(edges)]


tests = [(5, [[0, 1], [1, 2], [3, 4]]), (5, [[0, 1], [1, 2], [2, 3], [3, 4]]), (3, []), (1, []), (2, [[0, 1]]),
         (4, [[0, 1], [1, 2], [2, 0]]), (6, [[0, 1], [2, 3], [4, 5]]), (6, [[5, 0], [4, 0], [3, 0]])]
for n, m in [(10, 5), (100, 80), (1000, 500), (1000, 2000), (NMAX, NMAX // 2), (NMAX, EMAX), (NMAX, 90000)]:
    tests.append((n, relabel(n, rnd(n, m))))
for n, k, extra in [(1000, 7, 3), (NMAX, 1, 50000), (NMAX, 50, 1000), (NMAX, 40000, 0)]:
    tests.append((n, relabel(n, clusters(n, k, extra))))
tests.append((NMAX, [[i, i + 1] for i in range(NMAX - 1)]))            # a chain, in order
tests.append((NMAX, [[i + 1, i] for i in range(NMAX - 2, -1, -1)]))    # a chain, worst order without ranks
tests.append((NMAX, []))
for n, e in tests:
    assert 1 <= n <= NMAX and len(e) <= EMAX
    assert all(0 <= a < n and 0 <= b < n and a != b for a, b in e)
    assert len({(min(a, b), max(a, b)) for a, b in e}) == len(e)
    print(json.dumps({"n": n, "edges": e}))
