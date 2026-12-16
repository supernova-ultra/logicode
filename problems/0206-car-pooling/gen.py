import json, random

random.seed(206)
N, P, X, C = 10**5, 100, 10**9, 10**7


def trips(n, span, maxlen, pmax=P):
    out = []
    for _ in range(n):
        a = random.randint(0, span - 1)
        b = min(span, a + random.randint(1, maxlen))
        out.append([random.randint(1, pmax), a, b])
    return out


def peak(tr):
    ev = sorted([(a, p) for p, a, b in tr] + [(b, -p) for p, a, b in tr])
    m = cur = 0
    for _, d in ev:
        cur += d
        m = max(m, cur)
    return m


tests = [([[2, 1, 5], [3, 3, 7]], 4), ([[2, 1, 5], [3, 3, 7]], 5), ([[2, 1, 5], [3, 5, 7]], 3), ([[1, 0, 1]], 1), ([[2, 0, 1]], 1),
         ([[3, 2, 7], [3, 7, 9], [8, 3, 9]], 11), ([[3, 2, 8], [4, 4, 6], [10, 8, 9]], 11), ([[9, 0, 1], [3, 3, 7]], 4),
         ([[5, 4, 7], [7, 4, 8], [4, 1, 8]], 17), ([[5, 4, 7], [7, 4, 8], [4, 1, 8]], 15), ([[100, 0, X]], 100), ([[100, 0, X]], 99)]
for _ in range(30):
    tr = trips(random.randint(1, 6), 12, 6, 6)
    pk = peak(tr)
    tests.append((tr, max(1, pk - random.randint(0, 1))))
for n, span, ml in [(1000, 1000, 50), (N, X, 10**6), (20000, 1000, 10), (20000, 10**5, 100)]:
    tr = trips(n, span, ml)
    pk = peak(tr)
    tests.append((tr, min(C, pk)))
    tests.append((tr, max(1, pk - 1)))
# Back-to-back chain: each trip ends where the next starts. Pick-up-before-drop-off doubles the load.
tr = [[100, i, i + 1] for i in range(N)]
tests.append((tr, 100))
tr = [[random.randint(1, 100), 2 * i * 1000, 2 * i * 1000 + 2000] for i in range(N // 2)]
tests.append((tr, peak(tr) - 1))
# Everyone rides the whole way: load 10^7.
tests.append(([[100, 0, X]] * N, C - 1))
for tr, cap in tests:
    assert 1 <= len(tr) <= N and 1 <= cap <= C
    assert all(1 <= p <= P and 0 <= a < b <= X for p, a, b in tr)
    print(json.dumps({"trips": tr, "capacity": cap}))
