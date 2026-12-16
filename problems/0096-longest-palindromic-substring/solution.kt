class Solution {
    fun longestPalindrome(s: String): String {
        val n = s.length
        var start = 0
        var length = 1
        for (c in 0 until 2 * n - 1) {
            var l = c / 2
            var r = (c + 1) / 2
            while (l >= 0 && r < n && s[l] == s[r]) {
                l--
                r++
            }
            if (r - l - 1 > length) {
                start = l + 1
                length = r - l - 1
            }
        }
        return s.substring(start, start + length)
    }
}
