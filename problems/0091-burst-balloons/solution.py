class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        a = [1] + nums + [1]
        n = len(a)
        dp = [[0] * n for _ in range(n)]
        for length in range(2, n):
            for l in range(n - length):
                r = l + length
                al, ar = a[l], a[r]
                row_l, best = dp[l], 0
                for k in range(l + 1, r):
                    v = row_l[k] + al * a[k] * ar + dp[k][r]
                    if v > best:
                        best = v
                row_l[r] = best
        return dp[0][n - 1]
