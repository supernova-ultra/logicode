import json, random

random.seed(78)
N = 10**5


def make(n, copies):
    """1..n once each, except one value d that appears `copies` times (replacing others)."""
    d = random.randint(1, n)
    vals = list(range(1, n + 1))
    others = [v for v in vals if v != d]
    random.shuffle(others)
    keep = others[:n + 1 - copies]
    t = keep + [d] * copies
    random.shuffle(t)
    return t


tests = [[1, 3, 4, 2, 2], [3, 1, 3, 4, 2], [3, 3, 3, 3, 3], [1, 1], [2, 2, 2], [1, 1, 2], [2, 1, 2],
         [1, 4, 4, 2, 4], [2, 5, 9, 6, 9, 3, 8, 9, 7, 1]]
for n in [5, 10, 100, 1000, N]:
    tests.append(make(n, 2))
    tests.append(make(n, max(2, n // 2)))
tests.append([N] * (N + 1))
t = list(range(1, N + 1)) + [N]                  # a long tail: 0 → 1 → 2 → … → N → N
tests.append(t)
t = list(range(2, N + 1)) + [1, 1]               # a huge cycle: 0 → 2 → 3 → … → N → 1 → 2
tests.append(t)
for t in tests:
    n = len(t) - 1
    assert all(1 <= x <= n for x in t)
    assert sum(1 for v, c in __import__("collections").Counter(t).items() if c > 1) == 1
    print(json.dumps({"nums": t}))
