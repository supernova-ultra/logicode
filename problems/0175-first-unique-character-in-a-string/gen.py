import json, random, string

random.seed(175)
N = 10**5
A = string.ascii_lowercase
tests = ["leetcode", "loveleetcode", "aabb", "z", "zz", "ab", "aab", "abba", "abcabcd", "dabcabc", "cba", "aabbccz",
         "zyxwvutsrqponmlkjihgfedcbaabcdefghijklmnopqrstuvwxy"]
for n in [10, 100, 1000, N]:
    tests.append("".join(random.choice(A) for _ in range(n)))
    tests.append("".join(random.choice("ab") for _ in range(n)))
half = "".join(random.choice(A[:25]) for _ in range(N // 2 - 1))
tests.append(half + "z" + half)                       # the unique letter is in the middle
tests.append("".join(A[i % 26] for i in range(N)))    # every letter repeats: -1
tests.append("ab" * (N // 2 - 1) + "c")               # unique at the very end: O(n²) scans are slow
tests.append("z" + "a" * (N - 1))
tests.append(("abcdefghijklmnopqrstuvwxy" * (N // 25))[:N - 1] + "z")
# Alphabet-order trap: the unique letter that is first in the string is last in the alphabet.
tests.append("y" * 3 + "z" + "".join(random.choice(A[:24]) * 2 for _ in range(1000)) + "a")
for t in tests:
    assert 1 <= len(t) <= N and all(c in A for c in t)
    print(json.dumps({"s": t}))
