class Solution {
    fun strStr(haystack: String, needle: String): Int {
        val m = needle.length
        val pi = IntArray(m)
        var k = 0
        for (j in 1 until m) {
            while (k > 0 && needle[j] != needle[k]) k = pi[k - 1]
            if (needle[j] == needle[k]) k++
            pi[j] = k
        }
        k = 0
        for (i in haystack.indices) {
            val c = haystack[i]
            while (k > 0 && c != needle[k]) k = pi[k - 1]
            if (c == needle[k]) k++
            if (k == m) return i - m + 1
        }
        return -1
    }
}
