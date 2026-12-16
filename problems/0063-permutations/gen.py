import json, random

random.seed(63)
tests = [[1], [0, 1], [1, 0], [1, 2, 3], [-10, 10], [3, 2, 1], [0, -1, 1, 5]]
for n in range(4, 8):
    tests.append(random.sample(range(-10, 11), n))
tests.append(list(range(7)))
for t in tests:
    print(json.dumps({"nums": t}))
