class Solution {
    fun longestPalindromeSubseq(s: String): Int {
        val n = s.length
        var nxt = IntArray(n)
        for (i in n - 1 downTo 0) {
            val cur = IntArray(n)
            cur[i] = 1
            for (j in i + 1 until n) {
                cur[j] = if (s[i] == s[j]) 2 + nxt[j - 1] else maxOf(nxt[j], cur[j - 1])
            }
            nxt = cur
        }
        return nxt[n - 1]
    }
}
