import json, random

random.seed(150)
tests = [([10, 1, 2, 7, 6, 1, 5], 8), ([2, 5, 2, 1, 2], 5), ([1], 1), ([2], 1), ([1, 1], 2), ([1, 1, 1], 2),
         ([3, 3, 3], 6), ([50], 30), ([1, 2, 3, 4, 5], 15), ([30], 30), ([1, 2], 4), ([4, 4, 2, 1, 4, 2, 2, 1, 3], 6)]
for n in [10, 30, 100]:
    for hi in [5, 15, 50]:
        tests.append(([random.randint(1, hi) for _ in range(n)], random.randint(1, 30)))
tests.append(([1] * 100, 30))                                  # one answer, many equal choices
tests.append((list(range(1, 31)) * 3 + [1] * 10, 30))           # many distinct partitions of 30
tests.append(([random.randint(1, 10) for _ in range(100)], 30))
tests.append(([2] * 50 + [3] * 50, 29))
for c, t in tests:
    assert 1 <= len(c) <= 100 and all(1 <= x <= 50 for x in c) and 1 <= t <= 30
    print(json.dumps({"candidates": c, "target": t}))
