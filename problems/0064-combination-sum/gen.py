import json, random

random.seed(64)


def count(cands, target):
    ways = [1] + [0] * target
    for c in cands:
        for s in range(c, target + 1):
            ways[s] += ways[s - c]
    return ways[target]


tests = [([2, 3, 6, 7], 7), ([2, 3, 5], 8), ([2], 1), ([2], 2), ([40], 40), ([39], 40), ([7, 3, 2], 18),
         ([8, 7, 4, 3], 11), ([5, 10, 8, 4, 3, 1 + 1], 15)]
while len(tests) < 30:
    n = random.randint(1, 30)
    cands = random.sample(range(2, 41), n)
    target = random.randint(1, 40)
    if count(cands, target) < 150:
        tests.append((cands, target))
best = max(((random.sample(range(2, 41), random.randint(5, 30)), random.randint(25, 40)) for _ in range(3000)),
           key=lambda t: count(*t) if count(*t) < 150 else -1)
tests.append(best)                                        # close to the 150 limit
for cands, target in tests:
    assert len(set(cands)) == len(cands) and count(cands, target) < 150
    print(json.dumps({"candidates": cands, "target": target}))
