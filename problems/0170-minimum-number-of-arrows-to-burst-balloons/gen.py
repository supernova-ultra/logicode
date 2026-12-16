import json, random

random.seed(170)
N, LO, HI = 10**5, -2**31, 2**31 - 1


def rnd(n, lo, hi, maxlen):
    out = []
    for _ in range(n):
        s = random.randint(lo, hi)
        e = min(hi, s + random.randint(0, maxlen))
        out.append([s, e])
    return out


tests = [[[10, 16], [2, 8], [1, 6], [7, 12]], [[1, 2], [3, 4], [5, 6], [7, 8]], [[1, 2], [2, 3], [3, 4], [4, 5]],
         [[1, 1]], [[1, 2], [1, 2]], [[1, 10], [2, 3], [4, 5]], [[1, 10], [2, 3], [3, 5]], [[3, 9], [7, 12], [3, 8], [6, 8], [9, 10], [2, 9], [0, 9], [3, 9], [0, 6], [2, 8]],
         [[LO, HI]], [[LO, LO], [HI, HI]], [[LO, 0], [0, HI]], [[LO, -1], [1, HI]], [[HI, HI], [LO, LO], [0, 0]],
         [[-2147483646, -2147483645], [2147483646, 2147483647]],
         [[1, 5], [2, 3], [4, 6]], [[0, 9], [1, 2], [3, 4], [5, 6], [7, 8]]]
for n in [10, 100, 1000, N]:
    tests.append(rnd(n, -100, 100, 10))
    tests.append(rnd(n, -10**6, 10**6, 1000))
    tests.append(rnd(n, LO, HI, 2**30))
    tests.append(rnd(n, LO, HI, 2**20))
tests.append([[i, i] for i in range(N)])                                   # N arrows
tests.append([[LO + i, HI - i] for i in range(N)])                          # nested: 1 arrow
tests.append([[i, i + 1] for i in range(N)])                                # touching chain: N/2 arrows
tests.append([[LO if i % 2 else HI - 10, HI if i % 2 else HI] for i in range(N)])
# Overflow trap for the a[1] - b[1] comparator: huge ends of both signs.
tests.append([[LO, LO + i] if i % 2 else [HI - i, HI] for i in range(N)])
tests.append(random.sample([[x, x] for x in (LO, -1, 0, 1, HI)] * 20, 100))
for t in tests:
    assert 1 <= len(t) <= N and all(LO <= s <= e <= HI for s, e in t)
    print(json.dumps({"points": t}))
