import json, random

random.seed(180)
M, V = 300, 10**9
EX = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]


def make(m, n, step, start):
    a = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            base = max(a[i - 1][j] if i else start - 1, a[i][j - 1] if j else start - 1)
            a[i][j] = base + random.randint(1, step)
    return a


def absent(a, lo, hi):
    vals = {x for r in a for x in r}
    while True:
        t = random.randint(lo, hi)
        if t not in vals:
            return t


tests = [(EX, 5), (EX, 20), (EX, 1), (EX, 30), (EX, 0), (EX, 31), (EX, 18), (EX, 15), (EX, 16), (EX, 25),
         ([[5]], 5), ([[5]], 4), ([[-V, V]], V), ([[-V], [V]], -V), ([[-V], [V]], 0), ([[1, 3, 5]], 4), ([[1], [3], [5]], 3),
         ([[1, 2, 3], [4, 5, 6]], 4)]
for m, n, step in [(3, 4, 3), (20, 30, 5), (100, 100, 100), (M, M, 3), (M, M, 10**4), (1, M, 7), (M, 1, 7), (M, 50, 1000)]:
    a = make(m, n, step, random.randint(-V, -V // 2))
    assert a[-1][-1] <= V
    flat = [x for r in a for x in r]
    tests.append((a, random.choice(flat)))
    tests.append((a, a[0][0]))
    tests.append((a, a[-1][-1]))
    tests.append((a, a[m - 1][0]))                    # bottom-left: the longest staircase walk
    tests.append((a, a[0][n - 1]))
    tests.append((a, absent(a, a[0][0], a[-1][-1])))
    tests.append((a, a[0][0] - 1))
    tests.append((a, a[-1][-1] + 1))
# Rows that do not continue each other (the trick that breaks "one sorted array" search).
a = [[i + j * M for j in range(M)] for i in range(M)]
tests.append((a, M * M - 1))
tests.append((a, M + 1))
tests.append((a, M * M))
for t in tests:
    a, target = t
    m, n = len(a), len(a[0])
    assert 1 <= m <= M and 1 <= n <= M and all(len(r) == n for r in a) and -V <= target <= V
    assert all(-V <= x <= V for r in a for x in r)
    assert all(a[i][j] < a[i][j + 1] for i in range(m) for j in range(n - 1))
    assert all(a[i][j] < a[i + 1][j] for i in range(m - 1) for j in range(n))
    print(json.dumps({"matrix": a, "target": target}))
