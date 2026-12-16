import json, random

random.seed(176)
N = 5 * 10**4
P = [chr(c) for c in range(33, 127)]


def relabel(s, alphabet=P):
    m = dict(zip(sorted(set(s)), random.sample(alphabet, len(set(s)))))
    return "".join(m[c] for c in s)


def rnd(n, k):
    return "".join(random.choice(P[:k]) for _ in range(n))


tests = [("egg", "add"), ("foo", "bar"), ("badc", "baba"), ("paper", "title"), ("ab", "cc"), ("cc", "ab"), ("a", "a"),
         ("a", "b"), ("ab", "ab"), ("ab", "ba"), ("aa", "ab"), ("abab", "baba"), ("abab", "babb"), ("13", "42"),
         ("!!@", "##$"), ("~}", "}~"), ("abcdefghijklmnopqrstuvwxyzva", "abcdefghijklmnopqrstuvwxyzck")]
for n in [10, 100, 1000, N]:
    for k in [2, 10, len(P)]:
        s = rnd(n, k)
        tests.append((s, relabel(s)))                            # isomorphic
        t = list(relabel(s))
        i = random.randrange(n)
        t[i] = random.choice([c for c in P if c != t[i]])
        tests.append((s, "".join(t)))                             # one character broken (usually false)
# One-directional traps: s has more distinct characters than t, and the other way.
s = "".join(P[i % len(P)] for i in range(N))
tests.append((s, "".join(P[i % 47] for i in range(N))))
tests.append(("".join(P[i % 47] for i in range(N)), s))
tests.append((s, relabel(s)))
tests.append(("a" * N, "b" * N))
tests.append(("a" * (N - 1) + "b", "b" * N))
tests.append(("b" * N, "a" * (N - 1) + "b"))
tests.append((s[:-1] + "a", s[:-1] + "b"))                     # last position breaks it
for a, b in tests:
    assert 1 <= len(a) <= N and len(a) == len(b) and all(33 <= ord(c) <= 126 for c in a + b)
    print(json.dumps({"s": a, "t": b}))
