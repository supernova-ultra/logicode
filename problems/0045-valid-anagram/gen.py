import json, random, string

random.seed(45)
L = 5 * 10**4


def word(n, alphabet=string.ascii_lowercase):
    return "".join(random.choice(alphabet) for _ in range(n))


def shuffled(w):
    w = list(w)
    random.shuffle(w)
    return "".join(w)


tests = [("a", "a"), ("a", "b"), ("ab", "a"), ("a", "ab"), ("ab", "ba"), ("aa", "ab"), ("aab", "abb"),
         ("anagram", "nagaram"), ("rat", "car"), ("listen", "silent"), ("abc", "abcd")]
for n in [10, 100, 1000]:
    w = word(n)
    tests.append((w, shuffled(w)))
    v = list(shuffled(w))
    v[random.randrange(n)] = random.choice(string.ascii_lowercase)
    tests.append((w, "".join(v)))
w = word(L)
tests.append((w, shuffled(w)))
v = list(shuffled(w))
i = v.index("a") if "a" in v else 0
v[i] = "b" if v[i] != "b" else "c"                       # one letter changed: false
tests.append((w, "".join(v)))
tests.append(("a" * L, "a" * L))
tests.append(("a" * (L - 1) + "b", "b" + "a" * (L - 1)))
tests.append((word(L, "ab"), word(L, "ab")))
for s, t in tests:
    print(json.dumps({"s": s, "t": t}))
