import json, random, string

random.seed(50)


def word(n, alphabet=string.ascii_lowercase):
    return "".join(random.choice(alphabet) for _ in range(n))


tests = [[""], ["a"], ["", "a"], ["a", ""], ["a", "a"], ["a", "b"], ["ab", "a"], ["a", "ab"],
         ["flower", "flow", "flight"], ["dog", "racecar", "car"], ["interview", "internet", "interval"],
         ["same", "same", "same"], ["prefix", "pre", "prefixes", "p"]]
for n, k in [(5, 3), (50, 10), (200, 50), (200, 199)]:
    base = word(k)
    tests.append([base + word(random.randint(0, 200 - k)) for _ in range(n)])
base = word(150)
t = [base + word(50) for _ in range(199)] + [base[:149] + ("a" if base[149] != "a" else "b")]
tests.append(t)                                           # the last string breaks it late
tests.append(["a" * 200] * 200)
tests.append([word(200, "ab") for _ in range(200)])
for t in tests:
    assert 1 <= len(t) <= 200 and all(len(s) <= 200 for s in t)
    print(json.dumps({"strs": t}))
