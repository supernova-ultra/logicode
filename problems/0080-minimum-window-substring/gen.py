import json, random, string
from collections import Counter

random.seed(80)
N = 10**5
LETTERS = string.ascii_letters


def min_len(s, t):
    need = Counter(t)
    missing, l, best = len(t), 0, None
    for r, c in enumerate(s):
        if need[c] > 0:
            missing -= 1
        need[c] -= 1
        while missing == 0:
            best = r - l + 1 if best is None else min(best, r - l + 1)
            need[s[l]] += 1
            if need[s[l]] > 0:
                missing += 1
            l += 1
    return best


def covering_windows(s, t, L):
    """How many windows of length L cover t."""
    need = Counter(t)
    have = Counter(s[:L])
    lacking = sum(max(0, k - have[c]) for c, k in need.items())
    count = 1 if lacking == 0 else 0
    for i in range(L, len(s)):
        a, b = s[i], s[i - L]
        if a in need and have[a] < need[a]:
            lacking -= 1
        have[a] += 1
        have[b] -= 1
        if b in need and have[b] < need[b]:
            lacking += 1
        count += lacking == 0
    return count


def unique(s, t):
    L = min_len(s, t)
    return L is None or covering_windows(s, t, L) == 1


def make(n, alpha, tlen):
    for _ in range(500):
        s = "".join(random.choice(alpha) for _ in range(n))
        t = "".join(random.choice(alpha) for _ in range(tlen))
        if min_len(s, t) is not None and unique(s, t):
            return s, t
    raise RuntimeError((n, alpha, tlen))


tests = [("ADOBECODEBANC", "ABC"), ("a", "a"), ("a", "aa"), ("a", "b"), ("ab", "b"), ("ab", "A"), ("bba", "ab"),
         ("aaflslflsldkalskaaa", "aaa"), ("cabwefgewcwaefgcf", "cae"), ("abc", "cba"), ("aAbB", "Ab"), ("xyz", "xyzx")]
for n, alpha, tlen in [(20, "abc", 3), (100, "abcde", 5), (1000, "abcdefghij", 20), (N, LETTERS, 3), (N, "abcdefgh", 30),
                       (N, LETTERS, 200)]:
    tests.append(make(n, alpha, tlen))
# t is the whole alphabet; the only full window is planted near the end.
body = "".join(random.choice("abcdefghijklmnopqrstuvwxy") for _ in range(N - 60))     # no upper case in it
tests.append((body + LETTERS, LETTERS))
tests.append(("a" * (N - 1) + "b", "ab"))                       # the window is at the very end
tests.append(("b" + "a" * (N - 1), "a" * (N - 1)))
tests.append(("a" * N, "a" * N))                                # t is as long as s
tests.append(("a" * (N - 1), "a" * N))                          # one character short: ""
for s, t in tests:
    assert 1 <= len(s) <= N and 1 <= len(t) <= N and unique(s, t), (s[:30], t[:30])
    print(json.dumps({"s": s, "t": t}))
