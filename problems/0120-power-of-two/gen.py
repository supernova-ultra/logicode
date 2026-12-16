import json, random

random.seed(120)
tests = [1, 16, 3, 0, -1, -2, -16, -2**31, 2**30, 2**31 - 1, 2, 4, 5, 6, 64, 1023, 1024, 1025, 2**29 + 1,
         536870912, -536870912, 3 * 2**20, 2**30 - 1]
tests += [2**k for k in range(31)]
while len(tests) < 70:
    tests.append(random.randint(-2**31, 2**31 - 1))
for n in tests:
    print(json.dumps({"n": n}))
