import json, random

random.seed(212)
tests = [[3, 1, 4, 2], [5, -2, -3, 6], [7], [0], [-1, -1, -1], [1] * 10, [10**4, -10**4, 10**4]]
for _ in range(12):
    tests.append([random.randint(-20, 20) for _ in range(random.randint(1, 25))])
tests += [[10**4] * 10**5, [-10**4] * 10**5, [random.randint(-10**4, 10**4) for _ in range(10**5)]]
for a in tests:
    print(json.dumps({"nums": a}))
