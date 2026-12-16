import json, random

random.seed(14)
LIM = 10**9
tests = [([5], 5), ([5], -5), ([1, 3], 1), ([1, 3], 3), ([1, 3], 2), ([1, 3], 4), ([1, 3], 0)]
for n in [10, 1000, 100000, 100000]:
    nums = sorted(random.sample(range(-LIM, LIM), n))
    tests.append((nums, random.choice(nums)))
    tests.append((nums, nums[0]))
    tests.append((nums, nums[-1]))
    t = random.randint(-LIM, LIM)
    while t in set(nums):
        t += 1
    tests.append((nums, t))
tests.append((list(range(100000)), 99999))
tests.append((list(range(100000)), -1))
for nums, t in tests:
    print(json.dumps({"nums": nums, "target": t}))
