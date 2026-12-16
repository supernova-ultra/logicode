import json, random

random.seed(208)
B, S, V = 500, 10**5, 10**6


def rand_routes(nb, total, vals):
    lens = [1] * nb
    for _ in range(total - nb):
        lens[random.randrange(nb)] += 1
    return [random.sample(range(vals), min(l, vals)) for l in lens]


tests = [([[1, 2, 7], [3, 6, 7]], 1, 6), ([[7, 12], [4, 5, 15], [6], [15, 19], [9, 12, 13]], 15, 12), ([[1, 2, 3]], 4, 4),
         ([[1, 2, 3]], 1, 3), ([[1, 2, 3]], 1, 4), ([[1, 2, 3]], 4, 1), ([[1], [2]], 1, 2), ([[1, 7], [3, 5]], 5, 5),
         ([[0, 1, 6, 16, 22, 23], [14, 15, 24, 32], [4, 10, 12, 20, 24, 28, 33], [1, 10, 11, 19, 27, 33], [11, 23, 25, 28], [15, 20, 21, 23, 29], [29]], 4, 21),
         ([[2], [2, 8]], 8, 2), ([[1, 9, 12, 20, 23, 24, 35, 38], [10, 21, 24, 31, 32, 34, 37, 38, 43], [10, 19, 28, 37], [8], [14, 19], [11, 17, 23, 31, 41, 43, 44], [21, 26, 29, 33], [5, 11, 33, 41], [4, 5, 8, 9, 24, 44]], 37, 28)]
for _ in range(30):
    nb = random.randint(1, 6)
    r = rand_routes(nb, random.randint(nb, 15), 12)
    tests.append((r, random.randrange(12), random.randrange(12)))
for nb, total, vals in [(50, 1000, 2000), (B, S, V), (B, S, 5000), (B, S, 10**5), (10, S, V)]:
    r = rand_routes(nb, total, vals)
    stops = [s for rt in r for s in rt]
    tests.append((r, random.choice(stops), random.choice(stops)))
    tests.append((r, random.choice(stops), random.randrange(V)))
# A chain of 500 buses: bus i shares one stop with bus i+1. The answer is 500.
r = [[2 * i, 2 * i + 1, 2 * i + 2] for i in range(B)]
random.shuffle(r)
tests.append((r, 0, 2 * B))
# One giant route plus a chain: stop-to-stop graphs explode (10^10 edges).
big = random.sample(range(V), S - 2 * (B - 1))
r = [big] + [[big[-1] if i == 0 else V - i, V - i - 1] for i in range(B - 1)]
tests.append((r, big[0], V - B))
# Every bus passes one hub stop and has many other stops: re-reading the hub's bus list each time is slow.
hub = 777
r = [[hub] + list(range(1000 + i * 199, 1000 + (i + 1) * 199)) for i in range(B)]
tests.append((r, 1000, 1000 + B * 199 - 1))
tests.append((r, 5, 6))                          # source on no route at all
# All 500 buses share the same 200 stops and the target is unreachable: the BFS must visit everything.
r = []
for _ in range(B):
    x = list(range(S // B))
    random.shuffle(x)
    r.append(x)
tests.append((r, 0, V - 1))
r2 = [x[:] for x in r]
r2[-1][-1] = V - 1                                  # only the last bus reaches the target
tests.append((r2, 0, V - 1))
for r, s, t in tests:
    assert 1 <= len(r) <= B and sum(map(len, r)) <= S and all(len(set(x)) == len(x) and x for x in r)
    assert all(0 <= v < V for x in r for v in x) and 0 <= s < V and 0 <= t < V
    print(json.dumps({"routes": r, "source": s, "target": t}))
