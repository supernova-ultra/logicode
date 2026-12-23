import json, random, string

random.seed(228)
N = 10**5
def w(k): return "".join(random.choice(string.ascii_letters) for _ in range(k))
tests = ["Salom dunyo", "  oyga uchamiz   ", "a", " a", "a ", " a ", "ab c", "abc d ", "juda uzun gap bir", "   q"]
for _ in range(12):
    s = " " * random.randint(0, 2) + " ".join(w(random.randint(1, 7)) for _ in range(random.randint(1, 5))) + " " * random.randint(0, 3)
    tests.append(s)
tests += [w(N), "a" + " " * (N - 1), " " * (N - 1) + "b", "x " * (N // 2), w(3) + " " + w(N - 4)]
for s in tests:
    print(json.dumps({"s": s}))
