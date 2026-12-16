import json, random
from collections import Counter

random.seed(55)
N, V = 10**5, 10**4


def unique_answer(nums, k):
    f = sorted(Counter(nums).values(), reverse=True)
    return k == len(f) or f[k - 1] != f[k]


def make(distinct, k, lo_max, hi_extra):
    """k values with frequencies above lo_max, the rest at most lo_max: the answer is unique."""
    vals = random.sample(range(-V, V + 1), distinct)
    nums = []
    for i, v in enumerate(vals):
        f = random.randint(lo_max + 1, lo_max + hi_extra) if i < k else random.randint(1, lo_max)
        nums += [v] * f
    random.shuffle(nums)
    return nums


tests = [([1], 1), ([1, 1, 1, 2, 2, 3], 2), ([1, 2], 2), ([5, 5, 4], 1), ([-1, -1], 1), ([4, 1, -1, 2, -1, 2, 3], 2),
         ([V, -V, V], 1), ([1, 2, 3, 4, 4], 4)]
for d, k, lo, hi in [(5, 2, 2, 3), (20, 5, 3, 5), (100, 10, 5, 10), (1000, 1, 50, 100), (5000, 50, 10, 30),
                     (20001, 300, 3, 5), (20001, 20000, 1, 3)]:
    tests.append((make(d, k, lo, hi), k))
t = list(range(-V, V + 1)) * 4 + [7] * 10                     # every value 4 times, one value more
random.shuffle(t)
tests.append((t, 1))
tests.append((list(range(-V, V + 1)), 2 * V + 1))             # k = every value
for nums, k in tests:
    assert len(nums) <= N and unique_answer(nums, k)
    print(json.dumps({"nums": nums, "k": k}))
