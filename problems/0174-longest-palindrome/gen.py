import json, random, string

random.seed(174)
N = 2 * 10**5
L = string.ascii_letters
tests = ["abccccdd", "a", "Aa", "aa", "ab", "abc", "aaa", "AAAaaa", "bb", "ccc", "abcABC", "aabbccddeeffgg", "Zz" * 5,
         "civilwartestingwhetherthatnaptionoranynartionsoconceivedandsodedicatedcanlongendure"]
for n in [10, 100, 1000, N]:
    tests.append("".join(random.choice(L) for _ in range(n)))
    tests.append("".join(random.choice("abc") for _ in range(n)))
tests.append("".join(L[i % 52] for i in range(N)))
tests.append("".join(L[i % 52] for i in range(N - 7)))   # several odd counts: still only +1
tests.append(L * 3)                                     # every count is 3
tests.append("z" * N)
tests.append("z" * (N - 1))
tests.append(L)                                         # all counts 1 → 1
for t in tests:
    assert 1 <= len(t) <= N and all(c in L for c in t)
    print(json.dumps({"s": t}))
