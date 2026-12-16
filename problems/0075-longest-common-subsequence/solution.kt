class Solution {
    fun longestCommonSubsequence(text1: String, text2: String): Int {
        val m = text2.length
        var prev = IntArray(m + 1)
        var cur = IntArray(m + 1)
        for (a in text1) {
            for (j in 1..m) {
                cur[j] = if (a == text2[j - 1]) prev[j - 1] + 1 else maxOf(prev[j], cur[j - 1])
            }
            val t = prev
            prev = cur
            cur = t
        }
        return prev[m]
    }
}
