class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        first = {0: 0}
        r = 0
        for j, x in enumerate(nums, 1):
            r = (r + x) % k
            if r in first:
                if j - first[r] >= 2:
                    return True
            else:
                first[r] = j
        return False
