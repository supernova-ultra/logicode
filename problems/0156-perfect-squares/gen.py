import json, random

random.seed(156)
tests = [12, 13, 1, 2, 3, 4, 7, 8, 9, 10, 15, 18, 28, 32, 43, 48, 60, 112, 9999, 10000, 9998, 9997, 9975, 7168, 6143,
         4096, 5000, 2023, 112 * 4 * 4, 8 * 1000 + 7]
tests = [t for t in tests if t <= 10**4]
while len(tests) < 45:
    tests.append(random.randint(1, 10**4))
for n in tests:
    assert 1 <= n <= 10**4
    print(json.dumps({"n": n}))
