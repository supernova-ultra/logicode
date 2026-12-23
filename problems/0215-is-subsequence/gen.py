import json, random

random.seed(215)
tests = [("kin", "kotlin"), ("nik", "kotlin"), ("aab", "ab"), ("", ""), ("", "abc"), ("a", ""), ("a", "a"), ("ab", "ba"),
         ("abc", "ahbgdc"), ("axc", "ahbgdc"), ("aaa", "aa"), ("aaa", "bababa"), ("b", "abc")]
for _ in range(20):
    t = "".join(random.choice("abc") for _ in range(random.randint(1, 12)))
    s = "".join(random.choice("abc") for _ in range(random.randint(1, 5)))
    tests.append((s, t))
N, K = 10**5, 10**4
t = "".join(random.choice("abcdefgh") for _ in range(N))
idx = sorted(random.sample(range(N), K))
sub = "".join(t[i] for i in idx)
tests += [(sub, t), (sub[:-1] + "z", t), ("a" * K, "ab" * (N // 2)), ("a" * K, "b" * (N - K + 1) + "a" * (K - 1)),
          ("a" * K, "b" * (N - K) + "a" * K), ("ba" * (K // 2), "a" * (N // 2) + "b" * (N // 2))]
for s, t in tests:
    print(json.dumps({"s": s, "t": t}))
