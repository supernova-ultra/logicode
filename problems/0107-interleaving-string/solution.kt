class Solution {
    fun isInterleave(s1: String, s2: String, s3: String): Boolean {
        val m = s1.length
        val n = s2.length
        if (m + n != s3.length) return false
        val ok = BooleanArray(n + 1)
        for (i in 0..m) {
            for (j in 0..n) {
                if (i == 0 && j == 0) {
                    ok[j] = true
                    continue
                }
                val c = s3[i + j - 1]
                val fromS1 = i > 0 && ok[j] && s1[i - 1] == c
                val fromS2 = j > 0 && ok[j - 1] && s2[j - 1] == c
                ok[j] = fromS1 || fromS2
            }
        }
        return ok[n]
    }
}
