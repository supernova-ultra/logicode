import json, random

random.seed(91)
tests = [[3, 1, 5, 8], [1, 5], [7], [0], [0, 0], [100], [1, 1, 1], [9, 76, 64, 21], [2, 3, 7, 9, 1], [8, 2, 6, 8, 9, 8, 1, 4]]
for n in [10, 50, 100, 300, 300]:
    tests.append([random.randint(0, 100) for _ in range(n)])
tests.append([100] * 300)                                   # the largest answer
tests.append([0] * 150 + [100] * 150)
tests.append([random.choice([0, 1, 100]) for _ in range(300)])
for t in tests:
    print(json.dumps({"nums": t}))
