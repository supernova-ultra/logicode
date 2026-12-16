class Solution:
    def findMax(self, nums: List[int]) -> int:
        best = nums[0]
        for x in nums:
            if x > best:
                best = x
        return best
