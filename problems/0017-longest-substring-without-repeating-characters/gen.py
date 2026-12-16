import json, random, string

random.seed(17)
PRINTABLE = "".join(chr(c) for c in range(32, 127))


def rnd(n, alpha):
    return "".join(random.choice(alpha) for _ in range(n))


tests = ["", " ", "a", "au", "abba", "dvdf", "tmmzuxt", "abcdefg", "aab", "  a  b", "!@#$%^&*()_+", "abcabcbbXYZ123"]
for n, alpha in [(50, "ab"), (100, "abcdef"), (1000, string.ascii_lowercase), (50000, string.ascii_lowercase),
                 (50000, PRINTABLE), (50000, "xy"), (50000, string.digits)]:
    tests.append(rnd(n, alpha))
tests.append(PRINTABLE * 526)
tests.append("a" * 50000)
tests.append(PRINTABLE[::-1] + "a" * 40000 + PRINTABLE)
for t in tests:
    print(json.dumps({"s": t}))
