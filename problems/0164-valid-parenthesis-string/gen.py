import json, random

random.seed(164)
N = 10**5


def valid_with_stars(n, star_share):
    """A balanced string, then some brackets turned into stars and some stars added."""
    out, depth = [], 0
    while len(out) < n:
        if depth == 0 or (random.random() < 0.5 and depth < n - len(out)):
            out.append("("); depth += 1
        else:
            out.append(")"); depth -= 1
    out += [")"] * depth
    out = out[:n] if depth == 0 else out
    return "".join("*" if random.random() < star_share else c for c in out)


def rnd(n, p_star):
    return "".join(random.choice("()") if random.random() > p_star else "*" for _ in range(n))


tests = ["()", "(*)", "(*))", "*(", "(", ")", "*", "**", "((*", "(((*)", "(*()", "*)", "))**", "(((((*(()((((*((**(((()()*)()()()*((((**)())*)*)))))))(())(()))())((*()()(((()((()*(())*(()**)()(())",
         "((((()(()()()*()(((((*)()*(**(())))))(())()())(((())())())))))))(((((())*)))()))(()((*()*(*)))(*)()",
         "(" * 10 + "*" * 10, "*" * 10 + "(" * 10, ")" + "*" * 5, "**((", "(*)(*)(*)", "(**)("]
for n in [10, 100, 1000, N]:
    tests.append(valid_with_stars(n, 0.2))
    tests.append(rnd(n, 0.3))
    tests.append(rnd(n, 0.6))
s = valid_with_stars(N, 0.1)
tests.append(s[:-1] + ("(" if s[-1] != "(" else ")"))
tests.append("(" * (N // 2) + "*" * (N // 2))
tests.append("(" * (N // 2) + "*" * (N // 2 - 1) + ")")
tests.append("*" * (N // 2) + ")" * (N // 2))
tests.append("*" * (N // 2 - 1) + ")" * (N // 2 + 1))
tests.append("(*" * (N // 2))
for s in tests:
    assert 1 <= len(s) <= N and all(c in "()*" for c in s)
    print(json.dumps({"s": s}))
