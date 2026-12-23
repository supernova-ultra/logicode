import json, random

random.seed(221)
tests = [2025, 7, 0, 9, 10, 99, 100, 999, 1000, 2**31 - 1, 10**9, 10**9 - 1, 1, 10000, 99999]
tests += [random.randint(10 ** (k - 1), 10**k - 1) for k in range(1, 10)]
for n in dict.fromkeys(tests):
    print(json.dumps({"n": n}))
