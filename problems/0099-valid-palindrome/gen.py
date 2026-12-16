import json, random, string

random.seed(99)
N = 2 * 10**5
SYM = " ,.:;!?-'()[]{}@#$%&*+=/<>_~`^|"
ALNUM = string.ascii_letters + string.digits


def noisy(core):
    # Random case and random symbols between the characters of core.
    out = []
    for c in core:
        while random.random() < 0.3:
            out.append(random.choice(SYM))
        out.append(c.upper() if random.random() < 0.5 else c)
    return "".join(out)


def pal(n):
    h = "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(n // 2))
    return h + (random.choice(string.digits) if n % 2 else "") + h[::-1]


tests = ["A man, a plan, a canal: Panama", "race a car", " ", "0P", "a", ".,", "ab_a", "aA", "Aa1",
         "No 'x' in Nixon", "Was it a car or a cat I saw?", "1b1", "1a2", "abcCBA", "a.b,.c", "!!!a!!!",
         "Madam, I'm Adam.", "12321", "123 21", "P0", "aa0"]
for n in [10, 100, 5000]:
    p = pal(n)
    tests.append(noisy(p))
    k = random.randrange(len(p) // 2)
    broken = p[:k] + ("x" if p[k] != "x" else "y") + p[k + 1:]
    tests.append(noisy(broken))
tests.append(noisy(pal(140000))[:N] if len(noisy(pal(140000))) <= N else noisy(pal(120000)))
p = pal(150000)
mid = len(p) // 2
tests.append(p[:mid] + "Q" + p[mid + 1:] if p[mid] != "q" else p[:mid] + "Z" + p[mid + 1:])  # differs in the middle
tests.append("a" * N)
tests.append("a" * (N - 1) + "b")
tests.append(" " * N)
tests.append("".join(random.choice(SYM) for _ in range(N)))
tests.append("0" + "." * (N - 2) + "O")                         # zero and the letter O differ
for s in tests:
    assert 1 <= len(s) <= N and all(32 <= ord(c) < 127 and c not in '"\\' for c in s)
    print(json.dumps({"s": s}))
