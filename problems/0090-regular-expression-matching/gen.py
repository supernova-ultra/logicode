import json, random

random.seed(90)


def rand_pattern(length, alpha):
    out = []
    while len(out) < length:
        out.append(random.choice(alpha + "."))
        if len(out) < length and random.random() < 0.4:
            out.append("*")
    return "".join(out)


def sample(pattern, alpha, limit):
    """A string matched by the pattern (cut to the limit)."""
    out, i = [], 0
    while i < len(pattern):
        ch = pattern[i]
        star = i + 1 < len(pattern) and pattern[i + 1] == "*"
        reps = random.randint(0, 4) if star else 1
        for _ in range(reps):
            out.append(random.choice(alpha) if ch == "." else ch)
        i += 2 if star else 1
    return "".join(out)[:limit]


def ok(s, p):
    return 1 <= len(s) <= 1000 and 1 <= len(p) <= 1000 and not p.startswith("*") and "**" not in p


tests = [("aa", "a"), ("aa", "a*"), ("ab", ".*"), ("aab", "c*a*b"), ("mississippi", "mis*is*p*."), ("ab", ".*c"),
         ("aaa", "a*a"), ("aaa", "ab*a*c*a"), ("a", "ab*"), ("bbbba", ".*a*a"), ("a", ".*..a*"), ("ab", ".*.."),
         ("aasdfasdfasdfasdfas", "aasdf.*asdf.*asdf.*asdf.*s"), ("a", "a*a*a*a*"), ("abc", "a.c"), ("abcd", "d*")]
for length, alpha in [(5, "ab"), (20, "abc"), (100, "ab"), (400, "abcd"), (998, "ab")]:
    for _ in range(3):
        p = rand_pattern(length, alpha)
        s = sample(p, alpha, 1000) or alpha[0]
        tests.append((s, p))                                       # often true
        t = list(s)
        t[random.randrange(len(t))] = random.choice(alpha)
        tests.append(("".join(t), p))                              # often false
for length in [10, 60, 300, 900]:
    p = rand_pattern(length, "ab").replace(".", "a")
    t = list(sample(p, "ab", 1000) or "a")
    t[random.randrange(len(t))] = "z"                              # z is not in the pattern: surely false
    tests.append(("".join(t), p))
tests.append(("a" * 1000, "a*" * 499 + "b"))                       # exponential for plain backtracking
tests.append(("a" * 1000, "a*" * 500))
tests.append(("a" * 999 + "b", ".*" * 499 + "c"))
tests.append(("ab" * 500, ".*b" * 300))
for s, p in tests:
    assert ok(s, p), (s[:20], p[:20])
    assert set(s) <= set("abcdefghijklmnopqrstuvwxyz")
    print(json.dumps({"s": s, "p": p}))
