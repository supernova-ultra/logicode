import json, random

random.seed(8)
tests = [0, 1, 9, 11, 22, 100, 1001, 12321, 123321, 1234, -1, -2147483648, 2147483647, 2147447412,
         1000000001, 1000021, 7, 88888888]
for _ in range(6):
    half = str(random.randint(1, 9999))
    tests.append(int(half + half[::-1]))
tests += [random.randint(0, 2**31 - 1) for _ in range(5)]
for x in tests:
    print(json.dumps({"x": x}))
