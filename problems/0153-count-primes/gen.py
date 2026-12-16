import json, random

random.seed(153)
MAX = 5 * 10**6
tests = [10, 0, 2, 1, 3, 4, 5, 11, 12, 100, 101, 1000, 9973, 9974, 10**5, 10**6, 999983, 999984, 4999999, 4999963,
         4999964, MAX, 2**22, 25, 49, 50]
while len(tests) < 40:
    tests.append(random.randint(0, MAX))
for n in tests:
    assert 0 <= n <= MAX
    print(json.dumps({"n": n}))
