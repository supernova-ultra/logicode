import json, random, string

random.seed(16)


def word(k, alpha=string.ascii_lowercase):
    return "".join(random.choice(alpha) for _ in range(k))


def shuffled(w):
    l = list(w)
    random.shuffle(l)
    return "".join(l)


def make(n, base_count, max_len, alpha=string.ascii_lowercase):
    bases = [word(random.randint(0, max_len), alpha) for _ in range(base_count)]
    return [shuffled(random.choice(bases)) for _ in range(n)]


tests = [
    ["", ""],
    ["a", "b", "a"],
    ["ab", "ba", "abc", "cab", "bca", "abcd"],
    ["aab", "abb", "bab", "aba"],          # same letters, different counts
    ["abc", "def", "ghi"],
    ["", "a", "", "a"],
]
tests.append(make(100, 10, 6))
tests.append(make(1000, 300, 10, "abc"))
tests.append(make(10000, 2000, 20))
tests.append(make(10000, 10, 100))
tests.append([word(100) for _ in range(10000)])
tests.append(["z" * 100] * 10000)
for t in tests:
    print(json.dumps({"strs": t}))
