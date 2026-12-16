import json, random, string

random.seed(4)
letters = string.ascii_letters + " "
tests = ["", " ", "a", "B", "aaaaa", "xyz", "Programming Is Fun", "UPPER lower MiXeD", "bcdfghjklmnpqrstvwxyz"]
for n in [20, 200, 5000]:
    tests.append("".join(random.choice(letters) for _ in range(n)))
tests.append("".join(random.choice(letters) for _ in range(100000)))
tests.append("aeiouAEIOU" * 10000)
for s in tests:
    print(json.dumps({"s": s}))
