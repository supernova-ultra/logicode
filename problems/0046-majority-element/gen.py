import json, random
from collections import Counter

random.seed(46)
N, V = 5 * 10**4, 10**9


def make(n, major, others, order="random"):
    k = n // 2 + 1
    rest = [random.choice(others) for _ in range(n - k)]
    out = [major] * k + rest
    if order == "random":
        random.shuffle(out)
    elif order == "last":
        out = rest + [major] * k
    return out


tests = [[1], [-V], [3, 2, 3], [2, 2, 1, 1, 1, 2, 2], [1, 2, 1], [V, V, -V], [0, 0, 5, 5, 0]]
for n in [10, 101, 1000]:
    tests.append(make(n, random.randint(-V, V), [random.randint(-V, V) for _ in range(5)]))
tests.append(make(N, 7, [random.randint(-V, V) for _ in range(N)]))
tests.append(make(N, -V, [V]))                           # two values only
tests.append(make(N, 3, [1, 2], order="last"))            # the majority comes last
tests.append(make(N - 1, 42, list(range(100)), order="last"))
t = [5, 9] * (N // 2 - 1) + [5, 5]                      # alternating, barely a majority
tests.append(t)
for t in tests:
    c = Counter(t).most_common(1)[0]
    assert c[1] > len(t) // 2
    print(json.dumps({"nums": t}))
