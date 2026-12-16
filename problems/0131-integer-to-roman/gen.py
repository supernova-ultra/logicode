import json, random

random.seed(131)
nums = [3749, 58, 1994, 1, 3, 4, 5, 9, 10, 14, 40, 44, 49, 90, 99, 400, 444, 900, 999, 1000, 3999, 3888, 2024, 494,
        1444, 3494, 8, 39, 3000, 500]
while len(nums) < 60:
    nums.append(random.randint(1, 3999))
for n in nums:
    print(json.dumps({"num": n}))
