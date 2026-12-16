import json, random, string

random.seed(125)
N = 3 * 10**4
L = string.ascii_lowercase


def rnd(n, letters):
    return "".join(random.choice(letters) for _ in range(n))


tests = [("cbaebabacd", "abc"), ("abab", "ab"), ("a", "a"), ("a", "b"), ("ab", "abc"), ("aaaa", "aa"), ("baa", "aa"),
         ("af", "be"), ("abacbabc", "abc"), ("zzzzz", "z"), ("abcdefg", "gfedcba"), ("aab", "ab")]
for n, letters, m in [(20, "ab", 3), (100, "abc", 4), (1000, "abc", 10), (1000, L, 3), (5000, "ab", 50)]:
    s = rnd(n, letters)
    i = random.randrange(n - m)
    tests.append((s, "".join(random.sample(s[i:i + m], m))))
    tests.append((s, rnd(m, letters)))
tests.append((rnd(N, "ab"), "ab"))
tests.append((rnd(N, "ab"), rnd(1000, "ab")))
tests.append(("a" * N, "a" * 1000))
tests.append(("a" * N, "a" * N))
tests.append(("a" * N, "a" * 15000 + "b"))
tests.append((rnd(N, L), rnd(N, L)))
tests.append((rnd(N, L), "".join(sorted(L))))
tests.append(((L * 1200)[:N], L))                    # every window of length 26 is an anagram
# Long mixed p with many windows: sorting or recounting every window is O(n · m).
big = rnd(N, L)
tests.append((big, "".join(random.sample(big[5000:20000], 15000))))
tests.append((rnd(N, "abc"), rnd(12000, "abc")))
for s, p in tests:
    assert 1 <= len(s) <= N and 1 <= len(p) <= N
    print(json.dumps({"s": s, "p": p}))
