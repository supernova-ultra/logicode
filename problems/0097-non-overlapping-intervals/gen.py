import json, random

random.seed(97)
N, V = 10**5, 5 * 10**4


def rnd(n, lo, hi, maxlen):
    out = []
    for _ in range(n):
        s = random.randint(lo, hi - 1)
        out.append([s, min(hi, s + random.randint(1, maxlen))])
    return out


tests = [[[1, 2], [2, 3], [3, 4], [1, 3]], [[1, 2], [1, 2], [1, 2]], [[1, 2], [2, 3]], [[0, 1]],
         [[1, 100], [11, 22], [1, 11], [2, 12]],             # sorting by start and keeping the first fails
         [[1, 10], [2, 3], [4, 5], [6, 7]],                   # one long interval covers three short ones
         [[-5, 5], [-3, -1], [1, 3]], [[0, 2], [1, 3], [2, 4], [3, 5], [4, 6]],
         [[-50000, 50000], [0, 1]], [[1, 3], [2, 4], [3, 5]], [[5, 6], [1, 2], [3, 4]]]
for n in [10, 100, 1000]:
    tests.append(rnd(n, -100, 100, 20))
    tests.append(rnd(n, -V, V, 5000))
tests.append(rnd(N, -V, V, 10))
tests.append(rnd(N, -V, V, 2000))
tests.append(rnd(N, -100, 100, 200))
tests.append([[-V, V]] * N)                                   # all equal
tests.append([[i, i + 1] for i in range(-V, V)][:N])          # all touching, nothing removed
tests.append([[-V, V - i] for i in range(N)])                 # nested
tests.append([[i - V, i - V + 3] for i in range(N - 3)])              # each overlaps the next two
for t in tests:
    assert 1 <= len(t) <= N and all(-V <= s < e <= V for s, e in t)
    print(json.dumps({"intervals": t}))
