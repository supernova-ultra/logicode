import json, random, string

random.seed(108)
LIM = 2**31 - 1
LETTERS = string.ascii_letters


def counts(s, t):
    w = [1] + [0] * len(t)
    for c in s:
        for j in range(len(t), 0, -1):
            if t[j - 1] == c:
                w[j] += w[j - 1]
    return w


def ok(s, t):
    return max(counts(s, t)) <= LIM


def rnd(n, letters):
    return "".join(random.choice(letters) for _ in range(n))


def sub(s, k):
    idx = sorted(random.sample(range(len(s)), k))
    return "".join(s[i] for i in idx)


tests = [("rabbbit", "rabbit"), ("babgbag", "bag"), ("abc", "abcd"), ("a", "a"), ("a", "b"), ("aa", "a"),
         ("aaa", "aa"), ("abc", "cba"), ("ABab", "Ab"), ("aAaA", "aA"), ("b", "bb"), ("ddd", "ddd"),
         ("xyzxyz", "xz"), ("abcabcabc", "abc")]
def padded(t, d, letters):
    # t with d extra letters inserted at random places: t occurs at least once, usually many times.
    s = list(t)
    for _ in range(d):
        s.insert(random.randint(0, len(s)), random.choice(letters))
    return "".join(s)


def find(make, what):
    for _ in range(500):
        s, t = make()
        if len(s) <= 1000 and ok(s, t):
            tests.append((s, t))
            return
    raise SystemExit("no case for " + what)


# Short t taken from a random s.
for n, letters, k in [(20, "ab", 5), (100, "abc", 5), (300, "ab", 3), (1000, "abcdefghij", 4), (1000, LETTERS, 30),
                      (1000, "ab", 3), (800, "abcdefghijklmnop", 6)]:
    find(lambda: (lambda s: (s, sub(s, k)))(rnd(n, letters)), f"{n} {letters} {k}")
# Long t, s is t with a few letters added.
for L, d, letters in [(100, 10, "abcdefghij"), (500, 30, LETTERS), (300, 20, "abcdefghijklmnopqrst"), (900, 100, LETTERS),
                      (990, 10, LETTERS), (700, 300, LETTERS), (60, 6, "abc")]:
    find(lambda: (lambda t: (padded(t, d, letters), t))(rnd(L, letters)), f"padded {L} {d}")
tests.append(("a" * 1000, "a"))                        # 1000 ways
tests.append(("a" * 1000, "aaa"))                      # C(1000, 3) = 166 167 000
tests.append(("a" * 999 + "b", "a" * 3 + "b"))
tests.append(("ab" * 500, "bab"))
tests.append((rnd(1000, "xyz"), "q"))
tests.append(("a" * 1000, "b" * 1000))
tests.append((rnd(1000, LETTERS), rnd(1000, LETTERS)))
for s, t in tests:
    assert 1 <= len(s) <= 1000 and 1 <= len(t) <= 1000 and ok(s, t)
    assert all(c in LETTERS for c in s + t)
    print(json.dumps({"s": s, "t": t}))
