import json, random

random.seed(127)


def solved():
    # A full valid grid from the standard pattern, shuffled by digits, rows within bands, bands, etc.
    base = [[(3 * (r % 3) + r // 3 + c) % 9 + 1 for c in range(9)] for r in range(9)]
    perm = random.sample(range(1, 10), 9)
    g = [[perm[x - 1] for x in row] for row in base]
    bands = random.sample(range(3), 3)
    rows = [b * 3 + r for b in bands for r in random.sample(range(3), 3)]
    stacks = random.sample(range(3), 3)
    cols = [s * 3 + c for s in stacks for c in random.sample(range(3), 3)]
    return [[g[r][c] for c in cols] for r in rows]


def puzzle(keep):
    g = solved()
    return [[str(g[i][j]) if random.random() < keep else "." for j in range(9)] for i in range(9)]


def valid(b):
    for i in range(9):
        for j in range(9):
            d = b[i][j]
            if d == ".":
                continue
            for k in range(9):
                if (k != j and b[i][k] == d) or (k != i and b[k][j] == d):
                    return False
            bi, bj = i // 3 * 3, j // 3 * 3
            for x in range(bi, bi + 3):
                for y in range(bj, bj + 3):
                    if (x, y) != (i, j) and b[x][y] == d:
                        return False
    return True


def broken(kind):
    """A valid puzzle with exactly one kind of repeat added."""
    while True:
        b = puzzle(0.35)
        i, j = random.randrange(9), random.randrange(9)
        if b[i][j] == ".":
            continue
        d = b[i][j]
        if kind == "row":
            k = random.choice([k for k in range(9) if k // 3 != j // 3])
            spot = (i, k)
        elif kind == "col":
            k = random.choice([k for k in range(9) if k // 3 != i // 3])
            spot = (k, j)
        else:
            cells = [(x, y) for x in range(i // 3 * 3, i // 3 * 3 + 3) for y in range(j // 3 * 3, j // 3 * 3 + 3)
                     if x != i and y != j]
            spot = random.choice(cells)
        b[spot[0]][spot[1]] = d
        return b


EX1 = ["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1", "7...2...6", ".6....28.", "...419..5",
       "....8..79"]
tests = [[list(r) for r in EX1], [list("83..7....")] + [list(r) for r in EX1[1:]], [["."] * 9 for _ in range(9)],
         [[str(x) for x in row] for row in solved()]]
for keep in [0.2, 0.4, 0.6, 0.9]:
    tests.append(puzzle(keep))
for kind in ["row", "col", "box"] * 4:
    tests.append(broken(kind))
b = [["."] * 9 for _ in range(9)]
b[0][0] = b[8][8] = "5"                                    # same digit, different row, column and box: fine
tests.append(b)
b = [["."] * 9 for _ in range(9)]
b[0][0] = b[1][1] = "9"                                    # only the box catches this
tests.append(b)
# Valid rows and columns, but every box breaks: a Latin square that is not a Sudoku.
tests.append([[str((i + j) % 9 + 1) for j in range(9)] for i in range(9)])
out = []
for t in tests:
    assert len(t) == 9 and all(len(r) == 9 and all(c in ".123456789" for c in r) for r in t)
    out.append(valid(t))
    print(json.dumps({"board": t}))
