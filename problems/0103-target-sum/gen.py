import json, random

random.seed(103)


def rnd(n, total):
    # n numbers, each 0..1000, with sum at most total.
    cuts = sorted(random.randint(0, total) for _ in range(n - 1))
    parts = [b - a for a, b in zip([0] + cuts, cuts + [total])]
    random.shuffle(parts)
    return [min(1000, p) for p in parts]


tests = [([1, 1, 1, 1, 1], 3), ([1], 1), ([0, 1], 1), ([1], -1), ([1], 2), ([0], 0), ([0] * 20, 0),
         ([1] * 20, 0), ([1] * 20, 20), ([1] * 20, -20), ([1] * 20, 1), ([1000], -1000), ([1000], 1000),
         ([1000], 999), ([2, 3, 5], 0), ([7, 9, 3, 8, 0, 2, 4, 8, 3, 9], 0), ([1, 2, 1], 0),
         ([0, 0, 0, 0, 0, 0, 0, 0, 1], 1), ([5, 5, 5, 5], 1000), ([5, 5, 5, 5], -1000)]
for n in [5, 10, 20]:
    for total in [10, 100, 1000]:
        a = rnd(n, total)
        s = sum(a)
        tests.append((a, random.choice([t for t in range(-s, s + 1) if (t + s) % 2 == 0])))
        tests.append((a, random.randint(-1000, 1000)))
tests.append(([50] * 20, 0))                          # C(20, 10) = 184756 ways
tests.append(([random.randint(0, 2) for _ in range(20)], 2))
tests.append(([0] * 10 + [1] * 10, 0))                # zeros double the count
for nums, t in tests:
    assert 1 <= len(nums) <= 20 and all(0 <= x <= 1000 for x in nums) and sum(nums) <= 1000 and -1000 <= t <= 1000
    print(json.dumps({"nums": nums, "target": t}))
