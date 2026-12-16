import json, random

random.seed(92)
N = 10**5


def balanced(n):
    """A random well-formed string of length n (n even)."""
    out, open_ = [], 0
    for i in range(n):
        left = n - i
        if open_ == left or (open_ > 0 and random.random() < 0.5):
            out.append(")")
            open_ -= 1
        else:
            out.append("(")
            open_ += 1
    return "".join(out)


tests = ["(()", ")()())", "", "(", ")", "()", ")(", "()(())", "(()())", "())", "()(()", "(()(((()", ")()())()()(",
         "()(())(", "(()))())(", "((()))"]
for n in [10, 100, 1000, N]:
    tests.append("".join(random.choice("()") for _ in range(n)))
tests.append(balanced(N))                                       # the whole string
tests.append("(" * N)
tests.append(")" * N)
tests.append("()" * (N // 2))
tests.append("(" * (N // 2) + ")" * (N // 2))                    # deep nesting
tests.append(balanced(30000) + ")" + balanced(40000) + "(" + balanced(29998))
tests.append("(" + balanced(N - 2) + "(")
for t in tests:
    assert len(t) <= N
    print(json.dumps({"s": t}))
