import json, random

random.seed(130)
PAIRS = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
         (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def roman(n):
    out = []
    for v, s in PAIRS:
        while n >= v:
            out.append(s)
            n -= v
    return "".join(out)


nums = [3, 58, 1994, 1, 4, 9, 14, 40, 90, 400, 900, 3999, 3888, 2024, 444, 999, 1000, 49, 99, 494, 1444, 3494]
while len(nums) < 60:
    nums.append(random.randint(1, 3999))
for n in nums:
    print(json.dumps({"s": roman(n)}))
