import json, random

random.seed(37)
tests = [[0], [-10], [10], [1, 2], [2, 1], [-1, 1], [1, 2, 3], [3, 2, 1], [0, -10, 10]]
for n in range(4, 11):
    tests.append(random.sample(range(-10, 11), n))
tests.append(list(range(-10, 0)))
tests.append(list(range(10, 0, -1)))
for t in tests:
    print(json.dumps({"nums": t}))
