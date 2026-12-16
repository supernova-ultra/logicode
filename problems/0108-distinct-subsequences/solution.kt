class Solution {
    fun numDistinct(s: String, t: String): Int {
        val n = t.length
        val ways = LongArray(n + 1)
        ways[0] = 1
        for (c in s) {
            for (j in n downTo 1) {
                if (t[j - 1] == c) ways[j] += ways[j - 1]
            }
        }
        return ways[n].toInt()
    }
}
