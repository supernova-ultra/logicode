import json, random

random.seed(194)
M, V = 100, 10**6


def rnd(r, c, lo, hi):
    return [[random.randint(lo, hi) for _ in range(c)] for _ in range(r)]


tests = [[[1, 2, 2], [3, 8, 2], [5, 3, 5]], [[1, 2, 3], [3, 8, 4], [5, 3, 5]],
         [[1, 2, 1, 1, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1], [1, 1, 1, 2, 1]], [[7]], [[1, V]], [[1], [V]],
         [[1, 10, 6, 7, 9, 10, 4, 9]], [[3], [3], [7], [2], [9], [9], [3], [7], [10]]]
for r, c in [(5, 5), (10, 30), (50, 50), (M, M), (1, M), (M, 1), (M, 37)]:
    tests.append(rnd(r, c, 1, V))
    tests.append(rnd(r, c, 1, 10))
# A snake corridor of equal heights through a wall of huge differences: the answer is 0,
# and a right/down-only DP gives a big number.
g = [[V if (r % 4 == 1 and c != M - 1) or (r % 4 == 3 and c != 0) else 1 for c in range(M)] for r in range(M)]
tests.append(g)
g2 = [row[:] for row in g]
for r in range(M):
    for c in range(M):
        if g2[r][c] == 1:
            g2[r][c] = 1 + (r * 7 + c * 3) % 5            # corridor heights vary a little: answer 4ish
tests.append(g2)
# Gradient: the smallest steps go along a long detour.
tests.append([[(r + c) * 100 + 1 for c in range(M)] for r in range(M)])
tests.append([[1 + (r * M + c) * 99 for c in range(M)] for r in range(M)])
for t in tests:
    R, C = len(t), len(t[0])
    assert 1 <= R <= M and 1 <= C <= M and all(len(row) == C for row in t) and all(1 <= x <= V for row in t for x in row)
    print(json.dumps({"heights": t}))
