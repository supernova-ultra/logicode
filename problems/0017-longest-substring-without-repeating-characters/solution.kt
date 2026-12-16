class Solution {
    fun lengthOfLongestSubstring(s: String): Int {
        val last = HashMap<Char, Int>()
        var left = 0
        var best = 0
        for ((right, c) in s.withIndex()) {
            val prev = last[c]
            if (prev != null && prev >= left) left = prev + 1
            last[c] = right
            best = maxOf(best, right - left + 1)
        }
        return best
    }
}
