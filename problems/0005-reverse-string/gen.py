import json, random

random.seed(5)
printable = [chr(c) for c in range(32, 127)]
tests = [["x"], ["a", "b"], list("racecar"), list("ab ba"), list('q"\\z')]
for n in [10, 101, 1000, 100000]:
    tests.append([random.choice(printable) for _ in range(n)])
tests.append(list("abcdefghijklmnopqrstuvwxyz"))
for t in tests:
    print(json.dumps({"s": t}))
