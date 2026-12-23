import json, random

random.seed(211)
tests = [10, 15, 2, 1, 3, 4, 5, 6, 14, 16, 29, 30, 31, 100, 1000, 9999, 10**4]
tests += [random.randint(1, 10**4) for _ in range(12)]
for n in dict.fromkeys(tests):
    print(json.dumps({"n": n}))
