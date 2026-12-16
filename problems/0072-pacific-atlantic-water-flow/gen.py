import json, random

random.seed(72)
V = 10**5
EX = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
tests = [EX, [[1]], [[1, 2], [4, 3]], [[3, 3, 3], [3, 1, 3], [3, 3, 3]], [[1, 2, 3]], [[3], [2], [1]],
         [[10, 10, 10], [10, 1, 10], [10, 10, 10]], [[2, 1], [1, 2]]]
for m, n, hi in [(5, 5, 5), (10, 20, 10), (50, 50, 100), (200, 200, V), (200, 200, 3), (1, 200, 50), (200, 1, 50)]:
    tests.append([[random.randint(0, hi) for _ in range(n)] for _ in range(m)])
# A smooth mountain: everything drains both ways.
tests.append([[200 - abs(r - 100) - abs(c - 100) for c in range(200)] for r in range(200)])
# A snake-like ridge: one long increasing path from the Pacific corner, deep BFS.
snake = [[0] * 200 for _ in range(200)]
k = 1
for r in range(0, 200, 2):
    cols = range(200) if r % 4 == 0 else range(199, -1, -1)
    for c in cols:
        snake[r][c] = k
        k += 1
    if r + 1 < 200:
        snake[r + 1][199 if r % 4 == 0 else 0] = k
        k += 1
tests.append(snake)
# A stepped pyramid: every ring is one higher than the one outside it.
tests.append([[min(r, c, 199 - r, 199 - c) for c in range(200)] for r in range(200)])
for t in tests:
    assert all(0 <= x <= V for row in t for x in row)
    print(json.dumps({"heights": t}))
