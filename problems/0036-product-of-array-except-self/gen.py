import json, random

random.seed(36)
N, LIMIT = 10**5, 2**31 - 1


def build(n, big, zeros):
    """Mostly ±1, a few larger factors (product of non-zero elements stays < 2^31), some zeros."""
    out = [random.choice([1, -1]) for _ in range(n)]
    prod = 1
    for _ in range(big):
        f = random.choice([2, 3, 5, 7, 30, -2, -3, -30])
        if prod * abs(f) > LIMIT:
            break
        prod *= abs(f)
        out[random.randrange(n)] = f
    for _ in range(zeros):
        out[random.randrange(n)] = 0
    return out


tests = [[1, 2], [2, 1], [0, 0], [0, 5], [5, 0], [-1, 1, 0, -3, 3], [1, 2, 3, 4], [0, 1, 2, 3], [1, 2, 3, 0],
         [30, 30, 30, 30, 30, 30], [-30, 30, -30, 30, -30, 30], [2] * 30 + [1], [-1] * 7, [1, 0, 1, 0, 1]]
for n, big, zeros in [(10, 5, 0), (100, 10, 0), (1000, 20, 1), (N, 30, 0), (N, 30, 1), (N, 30, 2), (N, 0, 0)]:
    tests.append(build(n, big, zeros))
t = [1] * N
t[0], t[-1] = 0, 30
tests.append(t)
for t in tests:
    nz = 1
    for v in t:
        if v:
            nz *= abs(v)
    assert nz <= LIMIT, nz
    print(json.dumps({"nums": t}))
