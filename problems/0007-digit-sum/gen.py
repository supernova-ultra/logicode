import json, random

random.seed(7)
tests = [1, 9, 10, 100, 101, 10**15, 10**15 - 1, 2147483647, 2147483648, 505050505050505]
tests += [random.randint(0, 10**15) for _ in range(8)]
tests += [random.randint(0, 1000) for _ in range(4)]
for n in tests:
    print(json.dumps({"n": n}))
