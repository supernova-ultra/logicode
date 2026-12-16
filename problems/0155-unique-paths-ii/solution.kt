class Solution {
    fun uniquePathsWithObstacles(obstacleGrid: Array<IntArray>): Int {
        val m = obstacleGrid.size
        val n = obstacleGrid[0].size
        val dp = Array(m) { LongArray(n) }
        for (i in 0 until m) for (j in 0 until n) {
            dp[i][j] = when {
                obstacleGrid[i][j] == 1 -> 0L
                i == 0 && j == 0 -> 1L
                else -> (if (i > 0) dp[i - 1][j] else 0L) + (if (j > 0) dp[i][j - 1] else 0L)
            }
        }
        return dp[m - 1][n - 1].toInt()
    }
}
