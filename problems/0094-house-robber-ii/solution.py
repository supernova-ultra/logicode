class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def line(lo, hi):
            take = skip = 0
            for i in range(lo, hi):
                take, skip = skip + nums[i], max(take, skip)
            return max(take, skip)

        return max(line(0, len(nums) - 1), line(1, len(nums)))
