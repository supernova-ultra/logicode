import json, random, string

random.seed(75)
rs = lambda n, alpha: "".join(random.choice(alpha) for _ in range(n))
tests = [("abcde", "ace"), ("abc", "abc"), ("abc", "def"), ("a", "a"), ("a", "b"), ("ab", "ba"),
         ("bsbininm", "jmjkbkjkv"), ("oxcpqrsvwf", "shmtulqrypy"), ("abcba", "abcbcba"), ("ezupkr", "ubmrapg")]
for n, m, alpha in [(10, 12, "abc"), (100, 80, "abcd"), (1000, 1000, string.ascii_lowercase), (1000, 1000, "ab"),
                    (1000, 1, "ab"), (1, 1000, "ab"), (1000, 700, "abcdefgh")]:
    tests.append((rs(n, alpha), rs(m, alpha)))
s = rs(1000, string.ascii_lowercase)
tests.append((s, s))                                         # equal strings
tests.append((s, s[::-1]))
tests.append(("a" * 1000, "b" * 1000))
t = list(s)
for k in random.sample(range(1000), 50):
    t[k] = "z"
tests.append((s, "".join(t)))
for a, b in tests:
    print(json.dumps({"text1": a, "text2": b}))
