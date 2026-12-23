import json, random

random.seed(231)
def lakes(g):
    """True when some water is not connected to the outside."""
    m, n = len(g) + 2, len(g[0]) + 2
    b = [[0] * n] + [[0] + r + [0] for r in g] + [[0] * n]
    st, seen = [(0, 0)], {(0, 0)}
    while st:
        r, c = st.pop()
        for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= x < m and 0 <= y < n and not b[x][y] and (x, y) not in seen:
                seen.add((x, y)); st.append((x, y))
    return len(seen) != sum(v == 0 for r in b for v in r)
def grow(m, n, k):
    """A random connected island; lakes are filled in."""
    g = [[0] * n for _ in range(m)]
    cells = [(random.randrange(m), random.randrange(n))]
    g[cells[0][0]][cells[0][1]] = 1
    while len(cells) < k:
        r, c = random.choice(cells)
        x, y = random.choice(((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)))
        if 0 <= x < m and 0 <= y < n and not g[x][y]:
            g[x][y] = 1; cells.append((x, y))
    M, N = m + 2, n + 2
    b = [[0] * N] + [[0] + r + [0] for r in g] + [[0] * N]
    st, seen = [(0, 0)], {(0, 0)}
    while st:
        r, c = st.pop()
        for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= x < M and 0 <= y < N and not b[x][y] and (x, y) not in seen:
                seen.add((x, y)); st.append((x, y))
    return [[int((i + 1, j + 1) not in seen) for j in range(n)] for i in range(m)]
tests = [[[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]], [[1]], [[1, 1]], [[1], [1]], [[1, 0]], [[0, 0], [0, 1]], [[1, 1], [1, 1]],
         [[1, 0, 1], [1, 1, 1]], [[0, 1, 0], [1, 1, 1], [0, 1, 0]]]
for _ in range(10):
    m, n = random.randint(1, 5), random.randint(1, 5)
    tests.append(grow(m, n, random.randint(1, m * n)))
tests += [[[1] * 100 for _ in range(100)], grow(100, 100, 3000), grow(1, 100, 60), grow(100, 1, 100),
          [[1 if i == 0 or j % 2 == 0 else 0 for j in range(100)] for i in range(100)]]
for g in tests:
    assert not lakes(g)
    print(json.dumps({"grid": g}))
