import json, random

random.seed(18)


def rand_grid(m, n, p):
    return [["1" if random.random() < p else "0" for _ in range(n)] for _ in range(m)]


def snake(m, n):
    """One long winding island: full rows joined alternately at the right and left ends."""
    g = [["0"] * n for _ in range(m)]
    for i in range(m):
        if i % 2 == 0:
            g[i] = ["1"] * n
        else:
            g[i][n - 1 if i % 4 == 1 else 0] = "1"
    return g


def checker(m, n):
    return [["1" if (i + j) % 2 == 0 else "0" for j in range(n)] for i in range(m)]


tests = [
    [["0"]], [["1"]], [["1", "0", "1"]], [["1"], ["1"], ["0"], ["1"]],
    [["1", "1", "1"], ["0", "1", "0"], ["1", "1", "1"]],
    [["1", "0", "1"], ["0", "1", "0"], ["1", "0", "1"]],
    [["1", "1", "1"], ["1", "0", "1"], ["1", "1", "1"]],
]
tests.append(rand_grid(10, 10, 0.5))
tests.append(rand_grid(50, 80, 0.4))
tests.append(rand_grid(300, 300, 0.3))
tests.append(rand_grid(300, 300, 0.6))
tests.append(rand_grid(1, 300, 0.5))
tests.append(rand_grid(300, 1, 0.5))
tests.append([["1"] * 300 for _ in range(300)])
tests.append([["0"] * 300 for _ in range(300)])
tests.append(snake(300, 300))
tests.append(checker(300, 300))
for t in tests:
    print(json.dumps({"grid": t}))
