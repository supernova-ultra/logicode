import json, random

random.seed(229)
def title(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s
nums = [1, 28, 701, 26, 27, 52, 53, 702, 703, 2**31 - 1, 2**31 - 2, 18278, 18279, 475254, 475255, 12356630, 12356631, 321272406, 321272407]
nums += [random.randint(1, 26**k) for k in range(1, 7) for _ in range(2)] + [random.randint(1, 2**31 - 1) for _ in range(4)]
for n in dict.fromkeys(nums):
    print(json.dumps({"columnTitle": title(n)}))
