import json, random, string

random.seed(227)
N = 10**5
L = string.ascii_lowercase
def w(k, a=L): return "".join(random.choice(a) for _ in range(k))
def shuffled(s):
    s = list(s); random.shuffle(s); return "".join(s)
tests = [("salom", "olmazorsiz"), ("aa", "ab"), ("aa", "aab"), ("a", "b"), ("a", "a"), ("ab", "a"), ("abc", "cba"), ("zz", "zaz"), ("aab", "abb")]
for _ in range(12):
    tests.append((w(random.randint(1, 5), "abc"), w(random.randint(1, 9), "abc")))
big = w(N)
tests += [(shuffled(big), big), (big[:-1] + "z", big[:-1] + "y"), ("a" * N, "a" * (N - 1) + "b"), ("a" * N, "a" * N), (w(N // 2), big)]
for a, b in tests:
    print(json.dumps({"ransomNote": a, "magazine": b}))
