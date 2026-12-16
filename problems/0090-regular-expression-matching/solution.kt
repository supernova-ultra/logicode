class Solution {
    fun isMatch(s: String, p: String): Boolean {
        val n = s.length
        val m = p.length
        val dp = Array(n + 1) { BooleanArray(m + 1) }
        dp[n][m] = true
        for (i in n downTo 0) {
            for (j in m - 1 downTo 0) {
                val first = i < n && (p[j] == s[i] || p[j] == '.')
                dp[i][j] = if (j + 1 < m && p[j + 1] == '*') {
                    dp[i][j + 2] || (first && dp[i + 1][j])
                } else {
                    first && dp[i + 1][j + 1]
                }
            }
        }
        return dp[0][0]
    }
}
