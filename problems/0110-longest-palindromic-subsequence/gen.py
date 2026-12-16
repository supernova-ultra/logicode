import json, random, string

random.seed(110)
L = string.ascii_lowercase


def rnd(n, letters):
    return "".join(random.choice(letters) for _ in range(n))


def hidden(n, k):
    # A palindrome of length k hidden among random letters it does not use.
    h = rnd(k // 2, "xyz")
    p = h + ("x" if k % 2 else "") + h[::-1]
    s = list(rnd(n - k, "abcdefghijklmnopqrstuvw"))
    for c in p:
        s.insert(random.randint(0, len(s)), "#")
    it = iter(p)
    return "".join(next(it) if c == "#" else c for c in s)


tests = ["bbbab", "cbbd", "character", "a", "ab", "aa", "aba", "abcd", "abcba", "agbdba", "euazbipzncptldueeuechubrcourfpftcebikrxhybkymimgvldiwqvkszfycvqyvtiwfckexmowcxztkfyzqovbtmzpxojfofbvwnncajvrvdbvjhcrameamcfmcoxryjukhpljwszknhiypvyskmsujkuggpztltpgoczafmfelahqwjbhxtjmebnymdyxoeodqmvkxittxjnlltmoobsgzdfhismogqfpfhvqnxeuosjqqalvwhsidgiavcatjjgeztrjuoixxxoznklcxolgpuktirmduxdywwlbikaqkqajzbsjvdgjcnbtfksqhquiwnwflkldgdrqrnwmshdpykicozfowmumzeuznolmgjlltypyufpzjpuvucmesnnrwppheizkapovoloneaxpfinaontwtdqsdvzmqlgkdxlbeguackbdkftzbnynmcejtwudocemcfnuzbttcoew"]
for n in [10, 50, 200]:
    tests.append(rnd(n, "ab"))
    tests.append(rnd(n, L))
tests.append(rnd(1000, "ab"))
tests.append(rnd(1000, L))
tests.append(rnd(1000, "abcd"))
tests.append("a" * 1000)
tests.append(L * 38 + L[:12])
tests.append(hidden(1000, 301))
tests.append(hidden(1000, 600))
tests.append("ab" * 500)
tests.append((L * 20)[:500] + (L * 20)[:500][::-1])
for s in tests:
    assert 1 <= len(s) <= 1000 and all(c in L for c in s)
    print(json.dumps({"s": s}))
