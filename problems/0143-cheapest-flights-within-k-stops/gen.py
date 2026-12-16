import json, random

random.seed(143)
P = 10**4


def rnd(n, m, maxp=P):
    pairs = [(a, b) for a in range(n) for b in range(n) if a != b]
    chosen = random.sample(pairs, min(m, len(pairs), n * (n - 1) // 2))
    return [[a, b, random.randint(1, maxp)] for a, b in chosen]


EX = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
T3 = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
tests = [(4, EX, 0, 3, 1), (3, T3, 0, 2, 1), (3, T3, 0, 2, 0), (4, EX, 0, 3, 2), (4, EX, 0, 3, 0), (2, [], 0, 1, 1),
         (2, [[1, 0, 5]], 0, 1, 1), (2, [[0, 1, 5]], 0, 1, 0), (4, EX, 3, 0, 3)]
# In-place relaxation trap: flights listed along the chain, so one round would walk the whole chain.
chain = [[i, i + 1, 1] for i in range(9)] + [[0, 9, 1000]]
tests += [(10, chain, 0, 9, 0), (10, chain, 0, 9, 3), (10, chain, 0, 9, 8)]
# "Seen by city" Dijkstra trap: the cheap way to city 2 uses many stops and blocks the short way on.
trap = [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [0, 3, 100], [3, 4, 1], [4, 5, 1]]
trap = [list(t) for t in dict(((a, b), (a, b, c)) for a, b, c in trap).values()]
tests += [(6, trap, 0, 5, 2), (6, trap, 0, 5, 1), (6, trap, 0, 5, 4), (6, trap, 0, 5, 3)]
# The same trap, bigger: city 30 is reached cheaply after 30 flights (allowed), but then 10 more are needed.
big = [[i, i + 1, 1] for i in range(30)] + [[0, 30, 5000]] + [[30 + i, 31 + i, 1] for i in range(10)]
tests += [(50, big, 0, 40, 30), (50, big, 0, 40, 39), (50, big, 0, 40, 9)]
for n in [5, 20, 50, 100, 100, 100]:
    m = random.choice([n, 3 * n, n * (n - 1) // 2])
    fl = rnd(n, m)
    for _ in range(2):
        s, d = random.sample(range(n), 2)
        tests.append((n, fl, s, d, random.randrange(n)))
    tests.append((n, fl, s, d, 0))
# Dense, cheap long detours and expensive direct flights: the stop limit decides everything.
n = 100
fl = [[i, j, 1 if j == i + 1 else random.randint(500, P)] for i in range(n) for j in range(n) if i < j]
for k in [0, 1, 5, 50, 98, 99]:
    tests.append((n, fl, 0, 99, min(k, n - 1)))
fl = rnd(100, 4950, 3)
tests.append((100, fl, 7, 93, 99))
for n, fl, s, d, k in tests:
    assert 1 <= n <= 100 and len(fl) <= n * (n - 1) // 2 and 0 <= s < n and 0 <= d < n and s != d and 0 <= k < n
    assert len({(a, b) for a, b, _ in fl}) == len(fl) and all(a != b and 1 <= c <= P for a, b, c in fl)
    print(json.dumps({"n": n, "flights": fl, "src": s, "dst": d, "k": k}))
