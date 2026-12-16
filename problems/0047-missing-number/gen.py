import json, random

random.seed(47)
N = 10**5


def make(n, missing=None):
    if missing is None:
        missing = random.randint(0, n)
    out = [v for v in range(n + 1) if v != missing]
    random.shuffle(out)
    return out


tests = [[0], [1], [3, 0, 1], [0, 1], [1, 2], [9, 6, 4, 2, 3, 5, 7, 0, 1], [2, 0]]
for n in [10, 100, 1000]:
    tests.append(make(n))
tests.append(make(N))
tests.append(make(N, 0))
tests.append(make(N, N))
tests.append(list(range(1, N + 1)))                        # sorted, 0 missing
for t in tests:
    print(json.dumps({"nums": t}))
