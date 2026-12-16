class Solution {
    fun characterReplacement(s: String, k: Int): Int {
        val count = IntArray(26)
        var l = 0
        var top = 0
        var best = 0
        for (r in s.indices) {
            val c = s[r] - 'A'
            count[c]++
            top = maxOf(top, count[c])
            if (r - l + 1 - top > k) {
                count[s[l] - 'A']--
                l++
            }
            best = maxOf(best, r - l + 1)
        }
        return best
    }
}
