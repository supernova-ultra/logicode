import json, random, string

random.seed(67)
tests = ["abc", "aaa", "a", "ab", "aa", "aba", "abba", "racecar", "abacdfgdcaba", "fdsklf", "aabbaa"]
for n, alpha in [(10, "ab"), (100, "abc"), (1000, string.ascii_lowercase), (1000, "ab"), (1000, "a" * 20 + "b")]:
    tests.append("".join(random.choice(alpha) for _ in range(n)))
tests.append("a" * 1000)                                      # the largest answer
tests.append("ab" * 500)
half = "".join(random.choice("abc") for _ in range(500))
tests.append(half + half[::-1])
for t in tests:
    print(json.dumps({"s": t}))
