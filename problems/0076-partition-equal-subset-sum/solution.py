class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2
        reach = 1                          # bit s is set when sum s can be made
        for x in nums:
            reach |= reach << x
        return (reach >> target) & 1 == 1
