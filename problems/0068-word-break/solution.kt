class Solution {
    fun wordBreak(s: String, wordDict: Array<String>): Boolean {
        val words = wordDict.toHashSet()
        val longest = wordDict.maxOf { it.length }
        val n = s.length
        val ok = BooleanArray(n + 1)
        ok[0] = true
        for (i in 1..n) {
            for (j in maxOf(0, i - longest) until i) {
                if (ok[j] && s.substring(j, i) in words) {
                    ok[i] = true
                    break
                }
            }
        }
        return ok[n]
    }
}
