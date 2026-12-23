class Solution:
    def secondLargest(self, nums: List[int]) -> int:
        first = second = -1
        for x in nums:
            if x > first:
                first, second = x, first
            elif second < x < first:
                second = x
        return second
