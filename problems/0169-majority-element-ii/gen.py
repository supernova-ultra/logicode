import json, random

random.seed(169)
N, V = 5 * 10**4, 10**9
val = lambda: random.randint(-V, V)


def build(n, heavy):
    """heavy: list of (value, count); the rest are distinct fillers."""
    a = []
    for v, k in heavy:
        a += [v] * k
    used = {v for v, _ in heavy}
    while len(a) < n:
        x = val()
        if x not in used:
            used.add(x)
            a.append(x)
    random.shuffle(a)
    return a


tests = [[3, 2, 3], [1], [1, 2], [2, 2], [1, 2, 3], [0, 1, 0, 1, 0, 1], [1, 1, 2, 2, 3, 3],
         [0, 0, 0], [1, 0, 1, 0, 2], [1, 2, 3, 1], [1, 1, 1, 2, 2, 2, 3], [4, 4, 1, 2, 3, 4, 1, 1],
         [-1, 1, 1, 1, 2, 1], [0, 1], [1, 0], [5, 6, 5, 6, 7, 7, 7]]
# Exactly n/3 is not enough; n/3 + 1 is.
for n in [6, 9, 30, 300, N - 2, N - 1, N]:
    t = n // 3
    tests.append(build(n, [(7, t), (-7, t)]))            # neither is more than n/3
    tests.append(build(n, [(7, t + 1), (-7, t)]))
    tests.append(build(n, [(7, t + 1), (-7, t + 1)]))
for n in [10, 1000, N]:
    tests.append([random.randint(-2, 2) for _ in range(n)])
    tests.append(build(n, [(val(), n // 2 + 1)]))
    tests.append(build(n, []))
tests.append([V] * N)
tests.append([-V, V] * (N // 2))
tests.append([0] * (N // 3 + 1) + [i + 1 for i in range(N - N // 3 - 1)])   # heavy value at the start
tests.append([i + 1 for i in range(N - N // 3 - 1)] + [0] * (N // 3 + 1))   # heavy value at the end
# Candidate 0/1 pitfalls: values equal to the initial candidates.
tests.append(build(N, [(0, N // 3 + 1), (1, N // 3 + 1)]))
tests.append(build(30, [(1, 11)]))
for t in tests:
    assert 1 <= len(t) <= N and all(-V <= x <= V for x in t)
    print(json.dumps({"nums": t}))
