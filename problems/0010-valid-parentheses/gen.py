import json, random

random.seed(10)
OPEN, CLOSE = "([{", ")]}"


def valid(n):
    """Random valid string of length n (n even)."""
    out, stack = [], []
    while len(out) < n:
        remaining = n - len(out)
        if stack and (remaining == len(stack) or random.random() < 0.5):
            out.append(CLOSE[OPEN.index(stack.pop())])
        else:
            c = random.choice(OPEN)
            stack.append(c)
            out.append(c)
    return "".join(out)


def corrupt(s):
    i = random.randrange(len(s))
    return s[:i] + random.choice(OPEN + CLOSE) + s[i + 1:]


tests = ["(", ")", "]", "((", "))", "(]", "{}", "([]{})", "(([]){})", "){", "[({})](", "{[]}{[]}"]
for n in [10, 100, 1000, 100000]:
    v = valid(n)
    tests.append(v)
    tests.append(corrupt(v))
tests.append("(" * 50000 + ")" * 50000)
tests.append("(" * 50000 + ")" * 49999 + "]")
for s in tests:
    print(json.dumps({"s": s}))
