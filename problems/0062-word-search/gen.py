import json, random, string

random.seed(62)
EX = [list("ABCE"), list("SFCS"), list("ADEE")]


def rand_board(m, n, alphabet):
    return [[random.choice(alphabet) for _ in range(n)] for _ in range(m)]


def path_word(board, length):
    """Reads a real word along a random self-avoiding path (may be shorter if stuck)."""
    m, n = len(board), len(board[0])
    i, j = random.randrange(m), random.randrange(n)
    seen, out = {(i, j)}, [board[i][j]]
    while len(out) < length:
        nb = [(a, b) for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1))
              if 0 <= a < m and 0 <= b < n and (a, b) not in seen]
        if not nb:
            break
        i, j = random.choice(nb)
        seen.add((i, j))
        out.append(board[i][j])
    return "".join(out)


tests = [(EX, "ABCCED"), (EX, "SEE"), (EX, "ABCB"), ([["a"]], "a"), ([["a"]], "b"), ([["a", "b"]], "ba"),
         ([["a", "b"], ["c", "d"]], "abdc"), ([["a", "b"], ["c", "d"]], "abcd"), ([["A", "a"]], "aA"),
         ([["a", "a"]], "aaa"), (EX, "ABCESEEEFS"), (EX, "ABCESCFSADEE")]
for m, n, alphabet in [(3, 3, "ab"), (4, 4, "abc"), (5, 5, "ABab"), (6, 6, string.ascii_letters), (6, 6, "ab")]:
    for _ in range(3):
        b = rand_board(m, n, alphabet)
        tests.append((b, path_word(b, random.randint(5, 15))))
        tests.append((b, "".join(random.choice(alphabet) for _ in range(random.randint(5, 15)))))
A = [["A"] * 6 for _ in range(6)]
tests.append((A, "A" * 15))
tests.append((A, "A" * 14 + "B"))                       # B is not on the board at all
B = [row[:] for row in A]
B[5][5] = "B"
tests.append((B, "A" * 14 + "B"))                       # B in a corner: the reversed search is quick
tests.append((B, "B" + "A" * 14))
C = [row[:] for row in A]
C[0][0] = "B"
C[5][5] = "B"
tests.append((C, "B" + "A" * 13 + "B"))
for board, word in tests:
    assert 1 <= len(word) <= 15
    print(json.dumps({"board": board, "word": word}))
