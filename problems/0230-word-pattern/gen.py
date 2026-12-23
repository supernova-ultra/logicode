import json, random, string

random.seed(230)
W = ["olma", "nok", "uzum", "anor", "gilos"]
tests = [("abba", "olma nok nok olma"), ("abba", "olma nok nok uzum"), ("ab", "olma olma"), ("a", "a"), ("aa", "a b"), ("aaaa", "nok nok nok nok"),
         ("abc", "olma nok"), ("ab", "olma nok uzum"), ("abc", "b c a"), ("abba", "a b b a"), ("aba", "nok nok nok"), ("a", "olma nok"), ("aabb", "x x y y")]
for _ in range(14):
    n = random.randint(1, 6)
    p = "".join(random.choice("abc") for _ in range(n))
    m = dict(zip("abc", random.sample(W, 3)))
    ws = [m[c] for c in p]
    if random.random() < 0.5: ws[random.randrange(n)] = random.choice(W)
    tests.append((p, " ".join(ws)))
p = "".join(random.choice(string.ascii_lowercase) for _ in range(300))
m = {c: c + "".join(random.choice("xyz") for _ in range(8)) for c in string.ascii_lowercase}
full = [m[c] for c in p]
tests += [(p, " ".join(full)), (p, " ".join(full[:-1] + ["boshqa"])), (p, " ".join(["w"] * 300)), ("a" * 300, " ".join(["w"] * 300))]
for a, b in tests:
    print(json.dumps({"pattern": a, "s": b}))
