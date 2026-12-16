import json, random, string

random.seed(96)
ALPHA = string.ascii_letters + string.digits


def rnd(n, letters):
    return "".join(random.choice(letters) for _ in range(n))


def pal(n, letters):
    h = rnd(n // 2, letters)
    return h + (rnd(1, letters) if n % 2 else "") + h[::-1]


tests = ["babad", "cbbd", "a", "ac", "aa", "abc", "racecar", "abba", "forgeeksskeegfor", "aacabdkacaa",
         "abacdfgdcaba", "Aa", "1221", "abcba1abcba", "xyzzyx" + "abcba", "abcba" + "xyzzyx",
         "aba" + "cdc",                                  # two of length 3: the left one wins
         "ab" * 3, "zz" + "q" + "yy"]
for n in [10, 50, 200]:
    tests.append(rnd(n, "ab"))
    tests.append(rnd(n, ALPHA))
tests.append(rnd(1000, "ab"))
tests.append(rnd(1000, "abc"))
tests.append(rnd(1000, ALPHA))
tests.append("a" * 1000)
tests.append("a" * 999 + "b")
tests.append(rnd(300, ALPHA) + pal(401, "xy") + rnd(299, ALPHA))
tests.append(pal(100, "kq") + rnd(800, "abcdefgh") + pal(100, "kq"))      # equal lengths far apart
tests.append(pal(500, "Z9") + pal(500, "Z9"))
tests.append("ab" * 500)
tests.append("".join(ALPHA[i % len(ALPHA)] for i in range(1000)))         # no palindrome longer than 1
for s in tests:
    assert 1 <= len(s) <= 1000 and all(c in ALPHA for c in s)
    print(json.dumps({"s": s}))
