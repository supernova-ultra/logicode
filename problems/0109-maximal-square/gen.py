import json, random

random.seed(109)


def grid(m, n, p):
    return [["1" if random.random() < p else "0" for _ in range(n)] for _ in range(m)]


def plant(g, size, holes=0):
    m, n = len(g), len(g[0])
    r, c = random.randint(0, m - size), random.randint(0, n - size)
    for i in range(r, r + size):
        for j in range(c, c + size):
            g[i][j] = "1"
    for _ in range(holes):
        g[random.randint(r, r + size - 1)][random.randint(c, c + size - 1)] = "0"
    return g


def S(rows):
    return [list(r) for r in rows]


tests = [S(["10100", "10111", "11111", "10010"]), S(["01", "10"]), S(["0"]), S(["1"]), S(["11", "11"]),
         S(["111", "111", "110"]), S(["1111"]), S(["1", "1", "1"]), S(["0000", "0000"]),
         S(["11110", "11110", "11110", "11110", "00001"]),
         S(["1101", "1101", "1111"]),                       # a 3-tall, 2-wide block is not a square
         S(["0111", "1111", "1111", "1111"])]               # missing corner: largest is 3 × 3
for m, n in [(5, 5), (20, 30), (100, 100), (300, 1), (1, 300)]:
    tests.append(grid(m, n, 0.7))
    tests.append(plant(grid(m, n, 0.5), min(m, n) // 2 or 1))
tests.append([["1"] * 300 for _ in range(300)])
tests.append([["0"] * 300 for _ in range(300)])
tests.append(plant(grid(300, 300, 0.6), 120))
tests.append(plant(grid(300, 300, 0.95), 150, 1))
tests.append(grid(300, 300, 0.97))
g = [["1"] * 300 for _ in range(300)]
g[150][150] = "0"
tests.append(g)
for g in tests:
    assert 1 <= len(g) <= 300 and all(len(r) == len(g[0]) and 1 <= len(r) <= 300 for r in g)
    print(json.dumps({"matrix": g}))
