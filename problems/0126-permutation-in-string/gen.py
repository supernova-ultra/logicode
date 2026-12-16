import json, random, string

random.seed(126)
N = 10**4
L = string.ascii_lowercase


def rnd(n, letters):
    return "".join(random.choice(letters) for _ in range(n))


def shuffle(x):
    return "".join(random.sample(x, len(x)))


tests = [("ab", "eidbaooo"), ("ab", "eidboaoo"), ("a", "a"), ("a", "b"), ("abc", "ab"), ("adc", "dcda"),
         ("hello", "ooolleoooleh"), ("abc", "bbbca"), ("aab", "abab"), ("aab", "abba"), ("z", "abcz")]
for n, letters, m in [(50, "abc", 4), (1000, "abcd", 8), (1000, L, 5), (N, "ab", 40), (N, L, 300)]:
    s2 = rnd(n, letters)
    i = random.randrange(n - m)
    tests.append((shuffle(s2[i:i + m]), s2))
    # Almost: one letter of a real window swapped for another.
    w = list(s2[i:i + m])
    w[0] = random.choice([c for c in letters if c != w[0]])
    tests.append(("".join(w), s2))
    tests.append((rnd(m, letters), s2))
tests.append(("a" * 5000, "a" * 4999 + "b" * 5001))
tests.append(("a" * 5000, "b" * 5000 + "a" * 5000))
tests.append((shuffle("ab" * 2500), ("ab" * N)[:N]))
tests.append((rnd(N, L), rnd(N, L)))
s2 = rnd(N - 26, "abcdefghijklmnopqrstuvwxy") + shuffle(L)
tests.append((L, s2))                                        # only the very last window matches
for a, b in tests:
    assert 1 <= len(a) <= N and 1 <= len(b) <= N
    print(json.dumps({"s1": a, "s2": b}))
