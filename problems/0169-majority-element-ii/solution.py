class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        c1, c2, k1, k2 = 0, 1, 0, 0
        for x in nums:
            if x == c1:
                k1 += 1
            elif x == c2:
                k2 += 1
            elif k1 == 0:
                c1, k1 = x, 1
            elif k2 == 0:
                c2, k2 = x, 1
            else:
                k1 -= 1
                k2 -= 1
        n = len(nums)
        return [c for c in (c1, c2) if nums.count(c) > n // 3]
