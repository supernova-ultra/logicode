import json, random, string

random.seed(163)
L = string.ascii_lowercase
WMAX = 3 * 10**4


def board(m, n, alpha):
    return [[random.choice(alpha) for _ in range(n)] for _ in range(m)]


def walk_word(b, length):
    """A word that really is on the board: a random self-avoiding walk."""
    m, n = len(b), len(b[0])
    for _ in range(50):
        i, j = random.randrange(m), random.randrange(n)
        path = [(i, j)]
        while len(path) < length:
            opts = [(x, y) for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1))
                    if 0 <= x < m and 0 <= y < n and (x, y) not in path]
            if not opts:
                break
            i, j = random.choice(opts)
            path.append((i, j))
        if len(path) == length:
            return "".join(b[x][y] for x, y in path)
    return b[0][0]


def word_set(b, k, alpha, real_share):
    s = set()
    while len(s) < k:
        if random.random() < real_share:
            s.add(walk_word(b, random.randint(1, 10)))
        else:
            s.add("".join(random.choice(alpha) for _ in range(random.randint(1, 10))))
    out = sorted(s)
    random.shuffle(out)
    return out


EX = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
tests = [(EX, ["oath", "pea", "eat", "rain"]), ([["a", "b"], ["c", "d"]], ["abcb"]), ([["a"]], ["a"]), ([["a"]], ["b"]),
         ([["a", "a"]], ["aaa", "aa", "a"]), ([["a", "b"], ["c", "d"]], ["abdc", "acdb", "abcd", "bdca", "ab", "dcba"]),
         (EX, ["oa", "oaa", "oaan", "oat", "eta", "etaa", "hkr", "z"]), ([["a", "b", "c"]], ["abc", "cba", "ac", "bca"])]
for m, n, alpha, k, share in [(3, 4, L[:4], 50, 0.5), (6, 6, L[:6], 500, 0.5), (12, 12, L, 5000, 0.5),
                              (12, 12, L[:3], WMAX, 0.3), (12, 12, L, WMAX, 0.5), (1, 12, L[:3], 1000, 0.5),
                              (12, 1, L[:2], 2000, 0.5)]:
    b = board(m, n, alpha)
    tests.append((b, word_set(b, k, alpha, share)))
# All "a": without pruning found branches the search walks every path again and again.
b = [["a"] * 12 for _ in range(12)]
ws = set(["a" * k for k in range(1, 11)] + ["a" * k + "b" for k in range(0, 10)])
while len(ws) < WMAX:
    k = random.randint(1, 9)
    ws.add("a" * k + random.choice(L[1:]) + "".join(random.choice(L) for _ in range(random.randint(0, 9 - k))))
ws = sorted(ws)
random.shuffle(ws)
tests.append((b, ws))
b = [["a"] * 12 for _ in range(12)]
b[11][11] = "b"
tests.append((b, ["a" * 9 + "b", "a" * 10, "b" + "a" * 9, "ab", "ba", "b"]))
for b, ws in tests:
    assert 1 <= len(b) <= 12 and 1 <= len(b[0]) <= 12 and all(len(r) == len(b[0]) for r in b)
    assert 1 <= len(ws) <= WMAX and len(set(ws)) == len(ws) and all(1 <= len(w) <= 10 and w.isalpha() for w in ws)
    print(json.dumps({"board": b, "words": ws}))
