import json, random

random.seed(107)


def rnd(n, letters):
    return "".join(random.choice(letters) for _ in range(n))


def mix(a, b):
    out, i, j = [], 0, 0
    while i < len(a) or j < len(b):
        if j == len(b) or (i < len(a) and random.random() < 0.5):
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return "".join(out)


def spoil(s, letters):
    # Swap two different neighbouring letters, or change one letter.
    s = list(s)
    for _ in range(50):
        k = random.randrange(len(s) - 1)
        if s[k] != s[k + 1]:
            s[k], s[k + 1] = s[k + 1], s[k]
            return "".join(s)
    k = random.randrange(len(s))
    s[k] = random.choice([c for c in letters if c != s[k]])
    return "".join(s)


tests = [("aabcc", "dbbca", "aadbbcbcac"), ("aabcc", "dbbca", "aadbbbaccc"), ("", "", ""), ("", "", "a"),
         ("a", "", "a"), ("", "b", "b"), ("a", "b", "ab"), ("a", "b", "ba"), ("a", "b", "aa"), ("ab", "xy", "baxy"),
         ("ab", "xy", "axby"), ("abc", "def", "abcdef"), ("aa", "ab", "aaba"), ("aa", "ab", "abaa"),
         ("aab", "aac", "aaacab"), ("aab", "aac", "aacaab"), ("a", "b", "abc"), ("abc", "", "abd")]
for n in [5, 20, 60, 100]:
    for letters in ["a", "ab", "abc", "abcdefghijklmnopqrstuvwxyz"]:
        a, b = rnd(n, letters), rnd(random.randint(1, 100), letters)
        s = mix(a, b)
        tests.append((a, b, s))
        if len(set(s)) > 1:
            tests.append((a, b, spoil(s, letters)))
tests.append(("a" * 100, "a" * 100, "a" * 200))
tests.append(("a" * 100, "a" * 100, "a" * 199 + "b"))
tests.append(("a" * 99 + "b", "a" * 100, "a" * 200))             # many paths, all fail at the very end
tests.append(("ab" * 50, "ba" * 50, mix("ab" * 50, "ba" * 50)))
tests.append(("ab" * 50, "ab" * 50, "ab" * 99 + "ba"))
for a, b, c in tests:
    assert len(a) <= 100 and len(b) <= 100 and len(c) <= 200
    print(json.dumps({"s1": a, "s2": b, "s3": c}))
