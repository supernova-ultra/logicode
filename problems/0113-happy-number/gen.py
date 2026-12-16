import json, random

random.seed(113)
tests = [19, 2, 1, 7, 4, 10, 13, 100, 1111111, 2147483647, 2147483646, 1000000000, 89, 145, 999999999,
         3, 23, 28, 31, 44, 49, 68, 70, 79, 82, 86, 91, 94, 97, 98, 1999999999, 7777777]
seen = set(tests)
while len(tests) < 60:
    x = random.choice([random.randint(1, 1000), random.randint(1, 2**31 - 1)])
    if x not in seen:
        seen.add(x)
        tests.append(x)
for n in tests:
    assert 1 <= n <= 2**31 - 1
    print(json.dumps({"n": n}))
