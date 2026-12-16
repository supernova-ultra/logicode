import json, random, string, sys

random.seed(147)
L = string.ascii_lowercase
OUT = 10**5


def decode(s):
    stack, cur, num = [], "", 0
    for ch in s:
        if ch.isdigit():
            num = num * 10 + int(ch)
        elif ch == "[":
            stack.append((cur, num)); cur, num = "", 0
        elif ch == "]":
            p, k = stack.pop(); cur = p + cur * k
        else:
            cur += ch
    return cur


def gen(depth, budget):
    """A random valid encoding with at most `budget` decoded characters."""
    parts, used = [], 0
    for _ in range(random.randint(1, 4)):
        if depth > 0 and random.random() < 0.6 and budget - used >= 2:
            inner, ilen = gen(depth - 1, max(1, (budget - used) // 2))
            k = random.randint(1, max(1, min(300, (budget - used) // max(1, ilen))))
            parts.append(f"{k}[{inner}]"); used += k * ilen
        else:
            w = "".join(random.choice(L[:4]) for _ in range(random.randint(1, 3)))
            if used + len(w) > budget:
                break
            parts.append(w); used += len(w)
    if not parts:
        parts, used = ["a"], 1
    return "".join(parts), used


tests = ["3[a]2[bc]", "3[a2[c]]", "2[abc]3[cd]ef", "a", "abc", "1[a]", "10[a]", "300[z]", "12[ab]c",
         "3[z]2[2[y]pq4[2[jk]e1[f]]]ef", "2[a2[b2[c2[d]]]]", "leet3[code]", "100[leetcode]", "a2[b]c"]
for depth, budget in [(1, 50), (2, 500), (3, 5000), (4, 50000), (6, OUT), (8, OUT), (3, OUT)]:
    for _ in range(2):
        tests.append(gen(depth, budget)[0])
tests.append("300[" * 1 + "300[a]" + "]")                # 90 000 characters from 10
tests.append("2[" * 16 + "a" + "]" * 16)                 # depth 16: 65 536
tests.append("".join(f"{random.randint(1, 300)}[{random.choice(L)}]" for _ in range(150)))
tests.append("a" * 1000)
deep = "1[" * 330 + "x" + "]" * 330
tests.append(deep[:1000] if len(deep) <= 1000 else "1[" * 249 + "xy" + "]" * 249)
for s in tests:
    assert 1 <= len(s) <= 1000, len(s)
    d = decode(s)
    assert len(d) <= OUT, (s[:40], len(d))
    import re
    assert all(1 <= int(k) <= 300 for k in re.findall(r"\d+", s))
    print(json.dumps({"s": s}))
