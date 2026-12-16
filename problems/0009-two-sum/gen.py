import json, random
from collections import Counter

random.seed(9)
LIM = 10**9


def pairs(nums, target):
    """Number of index pairs i<j with nums[i]+nums[j]==target."""
    cnt = Counter()
    total = 0
    for x in nums:
        total += cnt[target - x]
        cnt[x] += 1
    return total


def make(n, lo, hi):
    while True:
        nums = [random.randint(lo, hi) for _ in range(n)]
        i, j = random.sample(range(n), 2)
        target = nums[i] + nums[j]
        if -LIM <= target <= LIM and pairs(nums, target) == 1:
            return nums, target


tests = [([1, 2], 3), ([-1, -2, -3, -4, -5], -8), ([0, 4, 3, 0], 0), ([LIM, -LIM], 0), ([5, 75, 25], 100)]
for n, lo, hi in [(10, -20, 20), (100, -1000, 1000), (1000, -LIM // 2, LIM // 2), (10000, -LIM // 2, LIM // 2), (10000, 0, 10**6)]:
    tests.append(make(n, lo, hi))
for nums, target in tests:
    assert pairs(nums, target) == 1
    print(json.dumps({"nums": nums, "target": target}))
