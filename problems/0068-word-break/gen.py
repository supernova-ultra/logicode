import json, random, string

random.seed(68)


def rand_word(alpha, lo, hi):
    return "".join(random.choice(alpha) for _ in range(random.randint(lo, hi)))


tests = [("leetcode", ["leet", "code"]), ("applepenapple", ["apple", "pen"]),
         ("catsandog", ["cats", "dog", "sand", "and", "cat"]), ("a", ["a"]), ("a", ["b"]), ("ab", ["a", "b"]),
         ("aaaaaaa", ["aaaa", "aaa"]), ("cars", ["car", "ca", "rs"]), ("bb", ["a", "b", "bbb", "bbbb"]),
         ("goalspecial", ["go", "goal", "goals", "special"])]
for n, alpha, nd in [(30, "ab", 6), (100, "abc", 30), (300, "ab", 40), (300, string.ascii_lowercase, 1000)]:
    d = sorted({rand_word(alpha, 1, 6) for _ in range(nd)})
    s = ""
    while len(s) < n:
        s += random.choice(d)
    s = s[:n]
    tests.append((s, d))
    t = list(s)
    t[random.randrange(n)] = random.choice(alpha)
    tests.append(("".join(t), d))
a_words = ["a" * k for k in range(1, 21)]
tests.append(("a" * 299 + "b", a_words))                         # exponential for plain recursion
tests.append(("a" * 300, a_words))
tests.append(("b" + "a" * 299, a_words))
tests.append(("a" * 300, ["a" * 20, "a" * 19 + "b"]))
long_words = sorted({rand_word("ab", 18, 20) for _ in range(1000)})
s = "".join(random.choice(long_words) for _ in range(16))[:300]
tests.append((s, long_words))
for s, d in tests:
    assert 1 <= len(s) <= 300 and len(d) <= 1000 and len(set(d)) == len(d) and all(1 <= len(w) <= 20 for w in d)
    print(json.dumps({"s": s, "wordDict": d}))
