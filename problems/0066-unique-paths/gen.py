import json, random
from math import comb

random.seed(66)
LIMIT = 2 * 10**9
ok = lambda m, n: comb(m + n - 2, m - 1) <= LIMIT
tests = [(3, 7), (3, 2), (1, 1), (1, 100), (100, 1), (2, 2), (7, 3), (10, 10), (2, 100), (100, 2), (3, 100),
         (17, 17), (18, 17), (16, 18)]
best = max(((m, n) for m in range(1, 101) for n in range(1, 101) if ok(m, n)), key=lambda t: comb(t[0] + t[1] - 2, t[0] - 1))
tests.append(best)                                   # the largest answer within the limit
while len(tests) < 35:
    m, n = random.randint(1, 100), random.randint(1, 100)
    if ok(m, n):
        tests.append((m, n))
for m, n in tests:
    assert ok(m, n)
    print(json.dumps({"m": m, "n": n}))
