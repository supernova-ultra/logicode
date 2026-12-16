import json, random

random.seed(29)


def rand_grid(m, n, p_empty, p_rot):
    g = []
    for _ in range(m):
        row = []
        for _ in range(n):
            r = random.random()
            row.append(0 if r < p_empty else (2 if r < p_empty + p_rot else 1))
        g.append(row)
    return g


def snake(m, n):
    """A single winding path of oranges, rotten at one end: the answer is its length − 1."""
    g = [[0] * n for _ in range(m)]
    for i in range(m):
        if i % 2 == 0:
            g[i] = [1] * n
        else:
            g[i][n - 1 if i % 4 == 1 else 0] = 1
    g[0][0] = 2
    return g


tests = [[[0]], [[1]], [[2]], [[2, 1]], [[1, 2, 1]], [[2, 0, 1]], [[2, 2], [1, 1], [0, 0], [2, 0]],
         [[1, 1, 1], [1, 2, 1], [1, 1, 1]], [[0, 0, 0], [0, 0, 0]]]
tests.append(rand_grid(10, 10, 0.2, 0.05))
tests.append(rand_grid(50, 80, 0.3, 0.01))
tests.append(rand_grid(300, 300, 0.1, 0.0005))
tests.append(rand_grid(300, 300, 0.4, 0.001))
full = [[1] * 300 for _ in range(300)]
full[0][0] = 2
tests.append(full)
tests.append(snake(300, 300))
s2 = snake(300, 300)
s2[150][150] = 0                                          # cut the path: -1
tests.append(s2)
for t in tests:
    print(json.dumps({"grid": t}))
