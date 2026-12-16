import json, random

random.seed(132)
LO, HI = -2**31, 2**31 - 1
tests = [123, -123, 120, 1534236469, 0, 1, -1, 10, -10, 100, 2**31 - 1, -2**31, 1463847412, -1463847412,
         1463847413, -1463847413, 1563847412, -1563847412, 2147483641, 1000000003, -2147483412, 2147447412,
         -2147447412, 1999999999, 901000, 7463847412 // 10, 1147483647]
while len(tests) < 60:
    tests.append(random.choice([random.randint(LO, HI), random.randint(-10**6, 10**6)]))
for x in tests:
    assert LO <= x <= HI
    print(json.dumps({"x": x}))
