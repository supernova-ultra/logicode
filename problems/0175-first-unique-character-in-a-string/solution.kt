class Solution {
    fun firstUniqChar(s: String): Int {
        // First and last position of every letter: unique when they are equal.
        val first = IntArray(26) { -1 }
        val last = IntArray(26) { -1 }
        for (i in s.indices) {
            val c = s[i] - 'a'
            if (first[c] == -1) first[c] = i
            last[c] = i
        }
        var best = Int.MAX_VALUE
        for (c in 0 until 26) {
            if (first[c] != -1 && first[c] == last[c]) best = minOf(best, first[c])
        }
        return if (best == Int.MAX_VALUE) -1 else best
    }
}
