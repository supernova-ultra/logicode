class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = nums[:]                 # dp[r] = diff(l, r) for the current l
        for l in range(n - 2, -1, -1):
            for r in range(l + 1, n):
                a = nums[l] - dp[r]
                b = nums[r] - dp[r - 1]
                dp[r] = a if a > b else b
        return dp[n - 1] >= 0
