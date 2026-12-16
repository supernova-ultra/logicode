import json, random

random.seed(202)
N, T = 200, 10**9


def connected(n, m, lo, hi):
    edges = {}
    perm = list(range(n))
    random.shuffle(perm)
    for i in range(1, n):
        a, b = perm[i], perm[random.randrange(i)]
        edges[(min(a, b), max(a, b))] = random.randint(lo, hi)
    m = min(m, n * (n - 1) // 2)
    while len(edges) < m:
        a, b = random.sample(range(n), 2)
        edges.setdefault((min(a, b), max(a, b)), random.randint(lo, hi))
    out = [[a, b, t] if random.random() < 0.5 else [b, a, t] for (a, b), t in edges.items()]
    random.shuffle(out)
    return out


tests = [(7, [[0, 6, 7], [0, 1, 2], [1, 2, 3], [1, 3, 3], [6, 3, 3], [3, 5, 1], [6, 5, 1], [2, 5, 1], [0, 4, 5], [4, 6, 2]]),
         (2, [[1, 0, 10]]), (1, []), (3, [[0, 1, 1], [1, 2, 1], [0, 2, 2]]), (3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]]),
         (4, [[0, 1, 1], [0, 2, 1], [1, 3, 1], [2, 3, 1], [1, 2, 1]]), (3, [[0, 1, T // 2], [1, 2, T - T // 2], [0, 2, T]]), (3, [[0, 1, T // 2], [1, 2, T - T // 2], [0, 2, T - 1]])]
for _ in range(25):
    n = random.randint(2, 8)
    tests.append((n, connected(n, random.randint(n - 1, n * (n - 1) // 2), 1, 3)))
for n, m, lo, hi in [(50, 300, 1, 5), (N, 1000, 1, 3), (N, N * (N - 1) // 2, 1, 2), (N, N * (N - 1) // 2, 1, T), (N, 3000, T - 5, T), (N, N - 1, 1, T)]:
    tests.append((n, connected(n, m, lo, hi)))
# A ladder of diamonds: 2^k equal shortest routes, far beyond 10^9 + 7. Long times force 64-bit sums.
e = []
k = (N - 1) // 3
for i in range(k):
    a, b, c, d = 3 * i, 3 * i + 1, 3 * i + 2, 3 * i + 3
    e += [[a, b, T], [a, c, T], [b, d, T], [c, d, T]]
n = 3 * k + 1
tests.append((n, e))
e2 = [x[:] for x in e]
e2[-1][2] = T - 1                   # last diamond becomes unique: halves the count
tests.append((n, e2))
# Same ladder with small times plus a shortcut that is exactly as fast.
e3 = [[a, b, 1] for a, b, _ in e] + [[0, n - 1, 2 * k]]
tests.append((n, e3))
e4 = [[a, b, 1] for a, b, _ in e] + [[0, n - 1, 2 * k - 1]]   # shortcut strictly better: answer 1
tests.append((n, e4))
# A complete graph where every edge has time 1 except a few: many equal ties into n-1.
e = [[a, b, 1] for a in range(N) for b in range(a + 1, N)]
for x in e:
    if x[1] == N - 1 and x[0] != 0:
        x[2] = 1
    if x[0] == 0 and x[1] == N - 1:
        x[2] = 2
tests.append((N, e))
for n, roads in tests:
    assert 1 <= n <= N and len(roads) >= n - 1 and len(roads) <= n * (n - 1) // 2
    assert len({(min(a, b), max(a, b)) for a, b, _ in roads}) == len(roads)
    assert all(0 <= a < n and 0 <= b < n and a != b and 1 <= t <= T for a, b, t in roads)
    print(json.dumps({"n": n, "roads": roads}))
