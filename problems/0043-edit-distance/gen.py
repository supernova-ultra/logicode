import json, random, string

random.seed(43)


def word(n, alphabet=string.ascii_lowercase):
    return "".join(random.choice(alphabet) for _ in range(n))


def mutate(w, k):
    w = list(w)
    for _ in range(k):
        op = random.randrange(3)
        if op == 0 and w:
            w.pop(random.randrange(len(w)))
        elif op == 1:
            w.insert(random.randrange(len(w) + 1), random.choice(string.ascii_lowercase))
        elif w:
            w[random.randrange(len(w))] = random.choice(string.ascii_lowercase)
    return "".join(w)


tests = [("", ""), ("", "abc"), ("abc", ""), ("a", "a"), ("a", "b"), ("ab", "ba"), ("horse", "ros"),
         ("intention", "execution"), ("kitten", "sitting"), ("abc", "abc"), ("sunday", "saturday"),
         ("aaaa", "aa"), ("abcdef", "azced")]
for n in [10, 50, 200]:
    tests.append((word(n), word(n)))
tests.append((word(500), word(500)))
tests.append((word(500, "ab"), word(500, "ab")))
w = word(500)
tests.append((w, mutate(w, 30)[:500]))
tests.append((w, w))
tests.append(("a" * 500, "b" * 500))
tests.append(("a" * 500, ""))
tests.append((word(500), word(1)))
for a, b in tests:
    assert len(a) <= 500 and len(b) <= 500
    print(json.dumps({"word1": a, "word2": b}))
