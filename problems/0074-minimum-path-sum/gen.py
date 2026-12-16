import json, random

random.seed(74)
tests = [[[1, 3, 1], [1, 5, 1], [4, 2, 1]], [[1, 2, 3], [4, 5, 6]], [[0]], [[200]], [[1, 2], [1, 1]],
         [[5, 1, 1, 1], [1, 9, 9, 1], [1, 1, 1, 1]], [[1], [2], [3]], [[1, 2, 3, 4]]]
for m, n, hi in [(5, 5, 9), (20, 30, 200), (100, 100, 200), (200, 200, 200), (200, 200, 1), (1, 200, 200), (200, 1, 200)]:
    tests.append([[random.randint(0, hi) for _ in range(n)] for _ in range(m)])
t = [[200] * 200 for _ in range(200)]                 # greedy trap: a cheap start leads into a wall
for j in range(200):
    t[0][j] = 1
for i in range(200):
    t[i][199] = 0 if i > 0 else 1
t[0][1] = 0
t[1][0] = 0
for i in range(1, 200):
    t[i][0] = 0
for j in range(200):
    t[199][j] = 0
tests.append(t)
tests.append([[200] * 200 for _ in range(200)])       # the largest answer: 399 · 200
for t in tests:
    print(json.dumps({"grid": t}))
