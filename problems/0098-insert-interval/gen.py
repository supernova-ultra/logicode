import json, random

random.seed(98)
N, V = 10**5, 10**5


def sorted_disjoint(n, hi):
    # n intervals in [0, hi] with gaps of at least 1 between them (they never touch).
    cuts = sorted(random.sample(range(hi + 1), 2 * n))
    out = []
    for k in range(n):
        a, b = cuts[2 * k], cuts[2 * k + 1]
        if out and a <= out[-1][1] + 0:
            continue
        out.append([a, b])
    # make sure neighbours do not touch
    res = []
    for a, b in out:
        if res and a <= res[-1][1]:
            continue
        res.append([a, b])
    return res


def new(hi, maxlen):
    s = random.randint(0, hi)
    return [s, min(hi, s + random.randint(0, maxlen))]


tests = [([[1, 3], [6, 9]], [2, 5]), ([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]), ([], [5, 7]),
         ([[1, 5]], [2, 3]), ([[1, 5]], [6, 8]), ([[3, 5]], [0, 1]), ([[1, 5]], [0, 0]), ([[1, 5]], [5, 7]),
         ([[1, 2], [4, 5]], [2, 4]),              # touches both: everything merges
         ([[1, 2], [4, 5]], [3, 3]),              # fits in the gap
         ([[0, 0], [2, 2], [4, 4]], [0, 4]), ([[5, 10]], [1, 20]), ([[0, 3], [7, 9]], [10, 100000]),
         ([[10, 20]], [0, 9]), ([[10, 20]], [21, 21])]
for n in [5, 50, 1000]:
    for maxlen in [3, 100, 20000]:
        tests.append((sorted_disjoint(n, min(V, 40 * n)), new(min(V, 40 * n), maxlen)))
big = sorted_disjoint(N // 2, V)
tests.append((big, new(V, 5)))
tests.append((big, [0, V]))                                # swallows everything
tests.append((big, [V, V]))
tests.append(([[2 * i, 2 * i] for i in range(N // 2)], [0, 0]))
tests.append(([[2 * i + 1, 2 * i + 1] for i in range(N // 2 - 1)], [0, 0]))   # new one goes first
tests.append(([[3 * i, 3 * i + 1] for i in range(N // 3)], [V, V]))           # goes last
for iv, nw in tests:
    assert len(iv) <= N and 0 <= nw[0] <= nw[1] <= V
    assert all(0 <= a <= b <= V for a, b in iv) and all(iv[k][1] < iv[k + 1][0] for k in range(len(iv) - 1))
    print(json.dumps({"intervals": iv, "newInterval": nw}))
