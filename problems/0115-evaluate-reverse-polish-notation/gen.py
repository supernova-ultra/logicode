import json, random, sys

random.seed(115)
sys.setrecursionlimit(100000)
LIM = 2**31


def div(a, b):
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def apply(op, a, b):
    return {"+": a + b, "-": a - b, "*": a * b, "/": div(a, b) if b else None}[op]


def build(n_ops, ops="+-*/"):
    """Random valid RPN with n_ops operators. Every intermediate value stays inside 32 bits, no /0."""
    while True:
        tokens, stack = [], []
        need = n_ops
        while need or len(stack) != 1:
            can_op = len(stack) >= 2
            # push a number if we still have operators to place and the stack is small, or we must
            if not can_op or (need > len(stack) - 1 and random.random() < 0.5):
                x = random.randint(-200, 200)
                tokens.append(str(x)); stack.append(x)
                continue
            op = random.choice(ops)
            b, a = stack[-1], stack[-2]
            r = apply(op, a, b)
            if r is None or not (-LIM <= r < LIM):
                op = "+" if -LIM <= a + b < LIM else "-"
                r = apply(op, a, b)
            stack.pop(); stack.pop(); stack.append(r)
            tokens.append(op)
            need = max(0, need - 1)
        if len(tokens) <= 10**4:
            return tokens


tests = [["2", "1", "+", "3", "*"], ["4", "13", "5", "/", "+"],
         ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"], ["7"], ["-200"],
         ["5", "3", "-"], ["3", "5", "-"], ["-7", "2", "/"], ["7", "-2", "/"], ["-7", "-2", "/"], ["1", "3", "/"],
         ["0", "5", "/"], ["200", "200", "*", "200", "*", "200", "*"], ["4", "-2", "/", "2", "-3", "-", "-"]]
for n in [3, 10, 50, 300, 2000, 4999]:
    tests.append(build(n))
tests.append(build(4999, "+-"))
tests.append(build(4999, "*/"))
deep = ["1"] + ["1", "+"] * 4999                         # a long chain
tests.append(deep)
nested = ["2"] * 5000 + ["+"] * 4999                    # stack depth 5000
tests.append(nested)


def value(tokens):
    st = []
    for t in tokens:
        if t in "+-*/" and len(t) == 1:
            b, a = st.pop(), st.pop()
            r = apply(t, a, b)
            assert r is not None and -LIM <= r < LIM
            st.append(r)
        else:
            assert -200 <= int(t) <= 200
            st.append(int(t))
    assert len(st) == 1
    return st[0]


for t in tests:
    assert 1 <= len(t) <= 10**4
    value(t)
    print(json.dumps({"tokens": t}))
