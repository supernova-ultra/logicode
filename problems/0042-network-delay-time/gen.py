import json, random

random.seed(42)
N, E, W = 10**5, 2 * 10**5, 100


def graph(n, m, connected=True, wmax=W):
    edges = {}
    if connected:
        order = list(range(1, n + 1))
        random.shuffle(order)
        for i in range(1, n):  # a random spanning tree away from order[0]
            edges[(order[random.randrange(i)], order[i])] = random.randint(0, wmax)
    while len(edges) < m:
        u, v = random.sample(range(1, n + 1), 2)
        edges.setdefault((u, v), random.randint(0, wmax))
    times = [[u, v, w] for (u, v), w in edges.items()]
    random.shuffle(times)
    return times, (order[0] if connected else random.randint(1, n))


tests = [([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), ([[1, 2, 4], [1, 3, 1], [3, 2, 2], [2, 4, 1], [3, 4, 6]], 4, 1),
         ([[1, 2, 1]], 2, 2), ([[1, 2, 1]], 2, 1), ([[1, 2, 0]], 2, 1), ([[1, 2, 1]], 3, 1),
         ([[1, 2, 100], [1, 3, 1], [3, 2, 1]], 3, 1), ([[1, 2, 1], [2, 1, 3]], 2, 2)]
for n, m in [(10, 20), (100, 500), (1000, 5000)]:
    t, k = graph(n, m)
    tests.append((t, n, k))
t, k = graph(N, E)
tests.append((t, N, k))
t, k = graph(N, E, wmax=0)
tests.append((t, N, k))                                       # every time is zero
t, _ = graph(N, E, connected=False)
tests.append((t, N, 1))
# A long path 1 → 2 → … → n listed backwards. The other edges never make a path shorter
# (they go backwards, or jump ahead less far than they cost, so never tie), so the shortest path
# to n keeps n − 1 edges: Bellman-Ford needs about n rounds over all the edges.
path = [[i, i + 1, 1] for i in range(N - 1, 0, -1)]
seen = {(u, v) for u, v, _ in path}
extra = []
while len(extra) < E - len(path):
    u = random.randint(1, N)
    v = random.randint(1, u - 1) if random.random() < 0.5 and u > 1 else u + random.randint(2, 99)
    if v <= N and (u, v) not in seen:
        seen.add((u, v))
        extra.append([u, v, 100])
random.shuffle(extra)
tests.append((path + extra, N, 1))
for times, n, k in tests:
    assert len(times) <= E and len({(u, v) for u, v, _ in times}) == len(times)
    print(json.dumps({"times": times, "n": n, "k": k}))
