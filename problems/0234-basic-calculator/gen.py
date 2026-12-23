import json, random

random.seed(234)
def expr(d):
    """A random valid expression with nesting depth up to d."""
    parts = []
    for i in range(random.randint(1, 4)):
        sp = " " * random.randint(0, 1)
        if i: parts.append(sp + random.choice("+-") + sp)
        elif random.random() < 0.25: parts.append("-")
        parts.append("(" + expr(d - 1) + ")" if d and random.random() < 0.45 else str(random.randint(0, 120)))
    return "".join(parts)
N = 3 * 10**5
tests = ["1 + 1", "7 - (2 - (3 + 1)) + 10", "-(4 - 6)", "0", "42", " 5 ", "-5", "2147483647", "-2147483647", "1-(-2)", "(1)", "((3))", "1-(2+3)-4",
         "10 - (5 - (4 - (3 - (2 - 1))))", "-(-(-7))", "(1+(4+5+2)-3)+(6+8)", "12-34+56"]
tests += [expr(random.randint(0, 4)) for _ in range(14)]
k = N // 2 - 1
tests += ["(" * k + "1" + ")" * k, "-(" * (N // 3 - 1) + "7" + ")" * (N // 3 - 1), "1+" * (N // 2 - 1) + "1", "9-(" * 60000 + "3" + ")" * 60000]
big = []
while sum(map(len, big)) < N - 2000: big.append("(" + expr(4) + ")")
s = big[0]
for b in big[1:]:
    if len(s) + len(b) + 1 > N: break
    s += random.choice("+-") + b
tests.append(s)
for t in tests:
    assert len(t) <= N
    print(json.dumps({"s": t}))
