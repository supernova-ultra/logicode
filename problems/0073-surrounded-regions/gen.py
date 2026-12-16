import json, random

random.seed(73)
EX = [list("XXXX"), list("XOOX"), list("XXOX"), list("XOXX")]
tests = [EX, [["X"]], [["O"]], [list("OO"), list("OO")], [list("XXX"), list("XOX"), list("XXX")],
         [list("OOO"), list("OXO"), list("OOO")], [list("XOX"), list("OXO"), list("XOX")],
         [list("XXXXX"), list("XOOOX"), list("XOXOX"), list("XOOOX"), list("XXXXX")]]
for m, n, p in [(5, 5, 0.5), (10, 10, 0.6), (50, 80, 0.5), (200, 200, 0.55), (200, 200, 0.3), (1, 200, 0.5),
                (200, 1, 0.5)]:
    tests.append([["O" if random.random() < p else "X" for _ in range(n)] for _ in range(m)])
tests.append([["O"] * 200 for _ in range(200)])                      # all O: nothing changes


def snake(open_border):
    """A one-cell-wide winding corridor of O through the whole grid."""
    g = [["X"] * 200 for _ in range(200)]
    for r in range(1, 199, 2):
        for c in range(1, 199):
            g[r][c] = "O"
        if r + 1 < 199:
            g[r + 1][197 if r % 4 == 1 else 1] = "O"
    if open_border:
        g[1][0] = "O"
    return g


tests.append(snake(False))                                          # one huge surrounded region
tests.append(snake(True))                                           # the same region touches the border: deep BFS
for t in tests:
    print(json.dumps({"board": t}))
