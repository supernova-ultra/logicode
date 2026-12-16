import json, random, string

random.seed(191)
A = string.ascii_lowercase
S = 10**6


def word(lo, hi, alpha=A):
    return "".join(random.choice(alpha) for _ in range(random.randint(lo, hi)))


def sentence(words, limit=S):
    out, total = [], -1
    for w in words:
        if total + 1 + len(w) > limit:
            break
        out.append(w)
        total += 1 + len(w)
    return " ".join(out)


tests = [(["cat", "bat", "rat"], "the cattle was rattled by the battery"), (["a", "b", "c"], "aadsfasf absbs bbab cadsfafs"),
         (["a", "aa", "aaa"], "aaaa aa a b"), (["aaa", "aa", "a"], "aaaa"), (["catt", "cat", "bat", "rat"], "the cattle was rattled by the battery"),
         (["ac", "ab"], "it is abnormal that this solution is accepted"), (["x"], "x"), (["xy"], "x"), (["abc"], "ab abc abcd"),
         (["e", "k", "c", "harqp", "h", "gsafc", "vn", "lqp", "soy", "mr", "x", "iitgm", "sb", "oo", "spj", "gwmly", "iu", "z", "f", "ha", "vds", "v", "vpx", "fir", "t", "xo", "ifit"],
          "zhzyruwuz vdsvhhayg dk ifithiaanhf toozfanm"),
         (["root", "roo", "ro"], "roots rooster ro r")]
# Random medium cases.
for nd, nw in [(10, 50), (100, 1000), (1000, 20000)]:
    roots = [word(1, 6, "abcde") for _ in range(nd)]
    tests.append((roots, sentence(word(1, 12, "abcde") for _ in range(nw))))
# Big: 1000 long roots, a sentence of 10^6 characters. A "check every root" loop does 10^8+ comparisons.
roots = [word(5, 100, "ab") for _ in range(1000)]
tests.append((roots, sentence(word(1, 30, "ab") for _ in range(10**6))))
roots = sorted({word(3, 8) for _ in range(1000)})
words = [random.choice(roots) + word(0, 10) if random.random() < 0.5 else word(1, 12) for _ in range(10**6)]
tests.append((roots, sentence(words)))
# Long words with a long shared prefix but no root: prefix-set checks building many substrings get slow.
roots = ["a" * 99 + c for c in A[1:]] + [word(100, 100) for _ in range(975)]
tests.append((roots, sentence(["a" * 1000] * 2000)))
tests.append((["a" * 100], sentence(["a" * random.randint(90, 110) for _ in range(10**5)])))
tests.append((["z"], "a" * S))
# Many one-letter words and 1000 roots that never match: "check every root" is 5·10^8 comparisons.
roots = sorted({random.choice("bcdefghijklmnopqrstuvwxyz") + word(1, 20) for _ in range(1200)})[:1000]
tests.append((roots, " ".join(["a"] * (S // 2))))
for d, s in tests:
    assert 1 <= len(d) <= 1000 and all(1 <= len(r) <= 100 and r.isalpha() and r.islower() for r in d)
    assert 1 <= len(s) <= S and s == " ".join(s.split(" ")) and "  " not in s and s[0] != " " and s[-1] != " "
    assert all(w and w.isalpha() and w.islower() for w in s.split(" "))
    print(json.dumps({"dictionary": d, "sentence": s}))
