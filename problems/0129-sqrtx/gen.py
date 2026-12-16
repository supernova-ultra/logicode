import json, random

random.seed(129)
LIM = 2**31 - 1
tests = [4, 8, 0, 1, 2, 3, 9, 10, 15, 16, 17, 99, 100, 2147395599, 2147395600, 2147483647, 2147483646,
         46340 * 46340, 46340 * 46340 - 1, 2147395601, 1 << 30, (1 << 30) - 1, 999999999, 1000000000]
while len(tests) < 60:
    k = random.randint(1, 46340)
    tests += [k * k, k * k - 1, min(LIM, k * k + random.randint(1, 2 * k))]
for x in tests[:60]:
    assert 0 <= x <= LIM
    print(json.dumps({"x": x}))
