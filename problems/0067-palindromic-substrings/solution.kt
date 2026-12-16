class Solution {
    fun countSubstrings(s: String): Int {
        val n = s.length
        var count = 0
        for (centre in 0 until 2 * n - 1) {
            var l = centre / 2
            var r = l + centre % 2
            while (l >= 0 && r < n && s[l] == s[r]) {
                count++
                l--
                r++
            }
        }
        return count
    }
}
