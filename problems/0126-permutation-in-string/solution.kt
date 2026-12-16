class Solution {
    private val need = IntArray(26)
    private val have = IntArray(26)
    private var matched = 0

    fun checkInclusion(s1: String, s2: String): Boolean {
        val m = s1.length
        for (c in s1) need[c - 'a']++
        matched = need.count { it == 0 }
        for (r in s2.indices) {
            change(s2[r] - 'a', 1)
            if (r >= m) change(s2[r - m] - 'a', -1)
            if (matched == 26) return true
        }
        return false
    }

    private fun change(k: Int, d: Int) {
        if (have[k] == need[k]) matched--
        have[k] += d
        if (have[k] == need[k]) matched++
    }
}
