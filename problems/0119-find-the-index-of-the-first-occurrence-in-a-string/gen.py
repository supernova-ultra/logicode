import json, random, string

random.seed(119)
N = 10**4


def rnd(n, letters):
    return "".join(random.choice(letters) for _ in range(n))


tests = [("sadbutsad", "sad"), ("leetcode", "leeto"), ("hello", "ll"), ("a", "a"), ("a", "b"), ("abc", "c"),
         ("abc", "abcd"), ("mississippi", "issip"), ("mississippi", "issipi"), ("aaaaa", "bba"),
         ("abababc", "ababc"), ("aabaaabaaac", "aabaaac"), ("abc", "abc"), ("ababab", "abab")]
for n in [20, 200, 2000]:
    h = rnd(n, "ab")
    i = random.randrange(n - 5)
    tests.append((h, h[i:i + random.randint(1, 5)]))
    tests.append((h, rnd(6, "ab")))
    h = rnd(n, string.ascii_lowercase)
    tests.append((h, h[n // 2:n // 2 + 7]))
    tests.append((h, rnd(4, string.ascii_lowercase)))
# Brute force spends m steps at every start here.
tests.append(("a" * N, "a" * 4999 + "b"))
tests.append(("a" * (N - 1) + "b", "a" * 4999 + "b"))
tests.append(("a" * N, "a" * N))
tests.append(("a" * N, "a" * 5000))
tests.append((("ab" * N)[:N], "ab" * 2000 + "b"))
tests.append((rnd(N - 50, "ab") + "z" * 50, "z" * 50))
tests.append((rnd(N, string.ascii_lowercase), rnd(N, string.ascii_lowercase)))
for h, nd in tests:
    assert 1 <= len(h) <= N and 1 <= len(nd) <= N
    print(json.dumps({"haystack": h, "needle": nd}))
