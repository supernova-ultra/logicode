import json, random, string

random.seed(225)
A = string.ascii_letters + string.digits
def w(k): return "".join(random.choice(A) for _ in range(k))
tests = ["men kitob oqidim", "  salom   dunyo ", "bitta", " a", "a ", "a b", "x  y", " a  b  c ", "bir ikki uch bir", "   q   "]
for _ in range(12):
    s = " " * random.randint(0, 3)
    for _ in range(random.randint(1, 6)):
        s += w(random.randint(1, 5)) + " " * random.randint(1, 3)
    tests.append(s if random.random() < 0.5 else s.rstrip())
tests += [w(10**4), ("a " * 5000), " " * 9999 + "z", "z" + " " * 9999, " ".join(w(9) for _ in range(1000))]
for s in tests:
    print(json.dumps({"s": s}))
