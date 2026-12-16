import json, random

random.seed(149)
tests = [[1, 2, 2], [0], [1, 1], [2, 1, 2], [5, 5, 5, 5], [4, 4, 4, 1, 4], [-1, 1, 2], [3, 1, 2, 1, 3, 2],
         [10, -10, 0, 0]]
for n in [5, 8, 10, 12, 12, 12]:
    tests.append([random.randint(-3, 3) for _ in range(n)])
tests.append(random.sample(range(-10, 11), 12))                   # all distinct: 4096 subsets
tests.append([7] * 12)                                            # 13 subsets
tests.append([1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6])               # 3^6 = 729
tests.append([random.choice([-10, 10]) for _ in range(12)])
for t in tests:
    assert 1 <= len(t) <= 12 and all(-10 <= x <= 10 for x in t)
    print(json.dumps({"nums": t}))
