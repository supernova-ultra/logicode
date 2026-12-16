class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = best = nums[0]
        for v in nums[1:]:
            cur = max(v, cur + v)
            best = max(best, cur)
        return best
