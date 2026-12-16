class Solution {
    fun maxCoins(nums: IntArray): Int {
        val n = nums.size + 2
        val a = IntArray(n) { if (it == 0 || it == n - 1) 1 else nums[it - 1] }
        val dp = Array(n) { IntArray(n) }
        for (len in 2 until n) {
            for (l in 0 until n - len) {
                val r = l + len
                var best = 0
                for (k in l + 1 until r) {
                    best = maxOf(best, dp[l][k] + a[l] * a[k] * a[r] + dp[k][r])
                }
                dp[l][r] = best
            }
        }
        return dp[0][n - 1]
    }
}
