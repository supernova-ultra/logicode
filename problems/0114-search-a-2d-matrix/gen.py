import json, random

random.seed(114)
V = 10**4


def mat(m, n):
    vals = sorted(random.sample(range(-V, V + 1), m * n))
    return [vals[i * n:(i + 1) * n] for i in range(m)]


E = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
tests = [(E, 3), (E, 13), (E, 1), (E, 60), (E, 0), (E, 61), (E, 7), (E, 10), (E, 8), ([[1]], 1), ([[1]], 2),
         ([[1]], 0), ([[1, 3]], 3), ([[1], [3]], 3), ([[1], [3]], 2), ([[-10000, 10000]], 10000)]
for m, n in [(3, 3), (10, 10), (1, 100), (100, 1), (50, 70), (100, 100)]:
    g = mat(m, n)
    flat = [x for r in g for x in r]
    present = set(flat)
    for t in [flat[0], flat[-1], random.choice(flat), random.choice(flat)]:
        tests.append((g, t))
    missing = [x for x in range(-V, V + 1) if x not in present]
    for t in random.sample(missing, 3):
        tests.append((g, t))
    for r in range(min(m, 3)):                       # values between two rows
        gap = [x for x in range(g[r][-1] + 1, g[r + 1][0]) if x not in present] if r + 1 < m else []
        if gap:
            tests.append((g, gap[0]))
for g, t in tests:
    flat = [x for r in g for x in r]
    assert all(flat[i] < flat[i + 1] for i in range(len(flat) - 1)) and -V <= t <= V
    print(json.dumps({"matrix": g, "target": t}))
