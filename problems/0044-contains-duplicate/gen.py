import json, random

random.seed(44)
N, V = 10**5, 10**9
tests = [[1], [1, 1], [1, 2], [-V, V], [V, V], [-V, -V], [0, -0 + 1, 0], [1, 2, 3, 1], [1, 2, 3, 4],
         [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]]
for n in [10, 100, 1000]:
    tests.append(random.sample(range(-V, V + 1), n))
distinct = random.sample(range(-V, V + 1), N)
tests.append(distinct)                                  # no duplicate at all
t = distinct[:]
t[-1] = t[0]
tests.append(t)                                         # first and last are equal
t = distinct[:]
t[-1] = t[-2]
tests.append(t)                                         # the last two are equal
tests.append(sorted(distinct))
tests.append(list(range(N - 1)) + [N - 2])
for t in tests:
    print(json.dumps({"nums": t}))
