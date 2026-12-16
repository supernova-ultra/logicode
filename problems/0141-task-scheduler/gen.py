import json, random, string

random.seed(141)
L = string.ascii_uppercase
tests = [(list("AAABBB"), 2), (list("ACABDB"), 1), (list("AAABBB"), 3), (["A"], 0), (["A"], 100), (list("AAAA"), 0),
         (list("AAAA"), 3), (list("AAAAAABCDEFG"), 2), (list("ABCDE"), 4), (list("AABBCC"), 5),
         (list("AAABBBCCCDDE"), 2), (list(L), 100), (list(L * 2), 25), (list(L * 2), 26)]
for size in [10, 100, 1000, 10**4]:
    for n in [0, 1, 7, 100]:
        letters = random.choice([L, L[:3], L[:10]])
        tests.append(([random.choice(letters) for _ in range(size)], n))
tests.append((["Z"] * 10**4, 100))
tests.append(([L[i % 26] for i in range(10**4)], 25))
tests.append(([L[i % 26] for i in range(10**4)], 26))
tests.append((["A"] * 5000 + [random.choice(L[1:]) for _ in range(5000)], 1))
for t, n in tests:
    random.shuffle(t)
    assert 1 <= len(t) <= 10**4 and 0 <= n <= 100 and all(c in L for c in t)
    print(json.dumps({"tasks": t, "n": n}))
